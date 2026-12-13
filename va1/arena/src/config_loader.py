"""Carregador validado de config.yaml e prompts/*.md da Arena Dialética Multi-Empresa."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

ARENA_ROOT = Path(__file__).resolve().parent.parent


@dataclass(frozen=True)
class ReasoningSpec:
    ativado: bool
    modo: str
    budget_tokens: int
    separar_trace_publico: bool


@dataclass(frozen=True)
class ProviderSpec:
    nome: str
    empresa: str
    endpoint: str
    api_key_env: str
    anthropic_version: str = ""


@dataclass(frozen=True)
class AgentSpec:
    key: str
    id: str
    nome: str
    papel: str
    provedor: str
    empresa: str
    modelo: str
    modelo_exibicao: str
    temperatura: float
    top_p: float
    contexto_tokens: int
    max_tokens_resposta: int
    ferramentas_ativadas: tuple[str, ...]
    raciocinio: ReasoningSpec
    prompt_file: str
    system_prompt: str


@dataclass(frozen=True)
class ArenaConfig:
    nome: str
    tema_central: str
    idioma: str
    rodadas: int
    seed: int
    arquitetura: str
    llm_provedor: str
    llm_timeout_s: int
    provedores: dict[str, ProviderSpec]
    busca_ativada: bool
    busca_max_resultados: int
    busca_timeout_s: int
    busca_fontes: tuple[str, ...]
    busca_consultas_iniciais: tuple[str, ...]
    agentes: dict[str, AgentSpec] = field(default_factory=dict)


def load_arena_config(config_path: Path | str | None = None) -> ArenaConfig:
    """Lê config.yaml, valida intervalos, unicidade de empresas e carrega prompts/*.md."""
    cfg_file = Path(config_path) if config_path else ARENA_ROOT / "config.yaml"
    base_dir = cfg_file.parent
    raw: dict[str, Any] = yaml.safe_load(cfg_file.read_text(encoding="utf-8"))

    exp = raw["experimento"]
    llm = raw["backend_llm"]
    busca = raw["busca_web"]

    provedores: dict[str, ProviderSpec] = {}
    for pkey, pspec in llm.get("provedores", {}).items():
        provedores[pkey] = ProviderSpec(
            nome=pkey,
            empresa=str(pspec.get("empresa", pkey)),
            endpoint=str(pspec.get("endpoint", "")),
            api_key_env=str(pspec.get("api_key_env", "")),
            anthropic_version=str(pspec.get("anthropic_version", "")),
        )

    agentes: dict[str, AgentSpec] = {}
    empresas_usadas: dict[str, str] = {}
    for key, spec in raw["agentes"].items():
        temp = float(spec["temperatura"])
        if not (0.0 <= temp <= 2.0):
            raise ValueError(f"Temperatura inválida para agente '{key}': {temp}")
        ctx = int(spec["contexto_tokens"])
        if ctx < 512:
            raise ValueError(f"Janela de contexto muito pequena para agente '{key}': {ctx}")

        provedor = str(spec["provedor"])
        if provedores and provedor not in provedores:
            raise ValueError(f"Provedor desconhecido '{provedor}' para agente '{key}'")

        empresa = str(spec.get("empresa", provedores[provedor].empresa if provedor in provedores else provedor))
        empresa_norm = empresa.strip().lower()
        if empresa_norm in empresas_usadas:
            raise ValueError(
                f"Empresa repetida '{empresa}' entre agentes '{empresas_usadas[empresa_norm]}' e '{key}'. "
                "A arena exige diversidade de empresas entre agentes."
            )
        empresas_usadas[empresa_norm] = key

        prompt_rel = str(spec["prompt_file"])
        prompt_abs = base_dir / prompt_rel
        if not prompt_abs.is_file():
            raise FileNotFoundError(f"Arquivo de prompt não encontrado: {prompt_abs}")
        prompt_text = prompt_abs.read_text(encoding="utf-8").strip()

        rac_raw = spec.get("raciocinio", {})
        raciocinio = ReasoningSpec(
            ativado=bool(rac_raw.get("ativado", False)),
            modo=str(rac_raw.get("modo", "direct")),
            budget_tokens=int(rac_raw.get("budget_tokens", 0)),
            separar_trace_publico=bool(rac_raw.get("separar_trace_publico", False)),
        )

        modelo = str(spec["modelo"])
        agentes[key] = AgentSpec(
            key=key,
            id=str(spec["id"]),
            nome=str(spec["nome"]),
            papel=str(spec["papel"]),
            provedor=provedor,
            empresa=empresa,
            modelo=modelo,
            modelo_exibicao=str(spec.get("modelo_exibicao", modelo)),
            temperatura=temp,
            top_p=float(spec.get("top_p", 0.9)),
            contexto_tokens=ctx,
            max_tokens_resposta=int(spec.get("max_tokens_resposta", 512)),
            ferramentas_ativadas=tuple(spec.get("ferramentas_ativadas", [])),
            raciocinio=raciocinio,
            prompt_file=prompt_rel,
            system_prompt=prompt_text,
        )

    return ArenaConfig(
        nome=str(exp["nome"]),
        tema_central=str(exp["tema_central"]),
        idioma=str(exp.get("idioma", "pt-BR")),
        rodadas=int(exp.get("rodadas", 2)),
        seed=int(exp.get("seed", 42)),
        arquitetura=str(exp.get("arquitetura", "multi_provider_dialectic")),
        llm_provedor=str(llm.get("provedor", "multi_provider")),
        llm_timeout_s=int(llm.get("timeout_s", 120)),
        provedores=provedores,
        busca_ativada=bool(busca.get("ativada", True)),
        busca_max_resultados=int(busca.get("max_resultados_por_consulta", 3)),
        busca_timeout_s=int(busca.get("timeout_s", 12)),
        busca_fontes=tuple(busca.get("fontes_habilitadas", [])),
        busca_consultas_iniciais=tuple(busca.get("consultas_iniciais", [])),
        agentes=agentes,
    )
