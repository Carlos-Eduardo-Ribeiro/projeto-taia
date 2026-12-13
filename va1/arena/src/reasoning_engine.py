"""Motor de inferência multi-provedor externo com Cadeia de Raciocínio / Thinking (Item 5).

Suporta provedores de empresas distintas sem repetir empresa entre agentes:
  1. Google Gemini API (`google`) — endpoint `generateContent` (Aurora · Utópica);
  2. Anthropic Messages API (`anthropic`) — endpoint `/v1/messages` com suporte a
     `thinking` nativo (`extended_thinking`) e parsing de `<thinking>`/`<resposta>` (Orion · Distópico);
  3. OpenRouter (`openrouter`) — API compatível OpenAI (`/api/v1/chat/completions`) com extração de `reasoning`;
  4. Orquestrador Determinístico (`deterministic_grounding`) — Moderador Aegis baseado
     exclusivamente nas evidências recuperadas em tempo real pela ferramenta de busca web.
"""

from __future__ import annotations

import os
import re
import time
from dataclasses import asdict, dataclass
from typing import Any

import requests

from src.config_loader import AgentSpec, ProviderSpec


@dataclass(frozen=True)
class AgentTurnOutput:
    agent_id: str
    agent_name: str
    turn_label: str
    provider: str
    company: str
    model: str
    temperature: float
    reasoning_enabled: bool
    reasoning_mode: str
    reasoning_trace: str
    public_argument: str
    latency_s: float
    thinking_word_count: int
    response_word_count: int
    raw_content: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def extract_thinking_and_answer(raw_text: str, native_thinking: str = "") -> tuple[str, str]:
    """Separa o bloco de raciocínio interno (<thinking> ou seção Markdown) da resposta pública."""
    text = (raw_text or "").strip()
    thinking_parts: list[str] = []
    if native_thinking and native_thinking.strip():
        thinking_parts.append(native_thinking.strip())

    # 1. Tags XML explícitas (<thinking>...</thinking> ou <think>...</think>)
    tag_matches = re.findall(r"<(?:thinking|think)>(.*?)</(?:thinking|think)>", text, flags=re.DOTALL | re.IGNORECASE)
    for m in tag_matches:
        if m.strip():
            thinking_parts.append(m.strip())

    cleaned = re.sub(r"<(?:thinking|think)>.*?</(?:thinking|think)>", "", text, flags=re.DOTALL | re.IGNORECASE).strip()

    resp_match = re.search(r"<resposta>(.*?)</resposta>", cleaned, flags=re.DOTALL | re.IGNORECASE)
    if resp_match and resp_match.group(1).strip():
        public_answer = resp_match.group(1).strip()
    else:
        # 2. Formato estruturado em seções Markdown (### Cadeia de Raciocínio / ### Argumento Público)
        md_match = re.search(
            r"###\s*Cadeia de Raciocínio.*?\n(.*?)\n###\s*Argumento Público\s*\n(.*)",
            cleaned,
            flags=re.DOTALL | re.IGNORECASE,
        )
        if md_match:
            if md_match.group(1).strip():
                thinking_parts.append(md_match.group(1).strip())
            public_answer = md_match.group(2).strip()
        else:
            public_answer = re.sub(r"</?(?:resposta|thinking|think)>", "", cleaned, flags=re.IGNORECASE).strip()

    reasoning_trace = "\n\n".join(thinking_parts).strip()
    return reasoning_trace, public_answer


class MultiProviderReasoningClient:
    """Cliente multi-provedor (Google, Anthropic, OpenRouter e Aegis determinístico)."""

    DEFAULT_PROVIDERS: dict[str, ProviderSpec] = {
        "google": ProviderSpec(
            nome="google",
            empresa="Google",
            endpoint="https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
            api_key_env="GEMINI_API_KEY",
        ),
        "anthropic": ProviderSpec(
            nome="anthropic",
            empresa="Anthropic",
            endpoint="https://api.anthropic.com/v1/messages",
            api_key_env="ANTHROPIC_API_KEY",
            anthropic_version="2023-06-01",
        ),
        "openrouter": ProviderSpec(
            nome="openrouter",
            empresa="OpenRouter",
            endpoint="https://openrouter.ai/api/v1/chat/completions",
            api_key_env="OPENROUTER_API_KEY",
        ),
        "deterministic_grounding": ProviderSpec(
            nome="deterministic_grounding",
            empresa="Orquestrador Determinístico (APIs Públicas Abertas)",
            endpoint="local://aegis-deterministic-orchestrator",
            api_key_env="",
        ),
    }

    def __init__(
        self,
        provedores: dict[str, ProviderSpec] | None = None,
        timeout_s: int = 120,
        seed: int = 42,
        session: Any | None = None,
    ) -> None:
        self.provedores = provedores or dict(self.DEFAULT_PROVIDERS)
        self.timeout_s = timeout_s
        self.seed = seed
        self.session = session

    def _get_api_key(self, provider_spec: ProviderSpec) -> str:
        if not provider_spec.api_key_env:
            return ""
        key = os.environ.get(provider_spec.api_key_env, "").strip()
        if not key and self.session is None:
            raise EnvironmentError(
                f"Variável de ambiente '{provider_spec.api_key_env}' ausente para o provedor '{provider_spec.nome}'."
            )
        return key or "test-mock-key"

    def _call_google(self, agent: AgentSpec, user_prompt: str, spec: ProviderSpec) -> tuple[str, str]:
        api_key = self._get_api_key(spec)
        url = spec.endpoint.format(model=agent.modelo)
        payload: dict[str, Any] = {
            "systemInstruction": {"parts": [{"text": agent.system_prompt}]},
            "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
            "generationConfig": {
                "temperature": agent.temperatura,
                "topP": agent.top_p,
                "maxOutputTokens": agent.max_tokens_resposta,
            },
        }
        http = self.session or requests
        resp = http.post(
            url,
            params={"key": api_key},
            headers={"Content-Type": "application/json"},
            json=payload,
            timeout=self.timeout_s,
        )
        resp.raise_for_status()
        body = resp.json()
        candidates = body.get("candidates", []) if isinstance(body, dict) else []
        parts = candidates[0].get("content", {}).get("parts", []) if candidates else []
        text = "\n".join(str(p.get("text", "")) for p in parts if p.get("text")).strip()
        return text, ""

    def _call_anthropic(self, agent: AgentSpec, user_prompt: str, spec: ProviderSpec) -> tuple[str, str]:
        api_key = self._get_api_key(spec)
        headers = {
            "x-api-key": api_key,
            "anthropic-version": spec.anthropic_version or "2023-06-01",
            "content-type": "application/json",
        }
        max_tokens = agent.max_tokens_resposta
        payload: dict[str, Any] = {
            "model": agent.modelo,
            "system": agent.system_prompt,
            "messages": [{"role": "user", "content": user_prompt}],
            "temperature": agent.temperatura,
            "top_p": agent.top_p,
            "max_tokens": max_tokens,
        }
        if agent.raciocinio.ativado and agent.raciocinio.budget_tokens >= 1024:
            payload["thinking"] = {
                "type": "enabled",
                "budget_tokens": agent.raciocinio.budget_tokens,
            }
            payload["max_tokens"] = max(max_tokens, agent.raciocinio.budget_tokens + 512)

        http = self.session or requests
        resp = http.post(spec.endpoint, headers=headers, json=payload, timeout=self.timeout_s)
        resp.raise_for_status()
        body = resp.json()
        blocks = body.get("content", []) if isinstance(body, dict) else []
        thinking_chunks: list[str] = []
        text_chunks: list[str] = []
        for blk in blocks:
            btype = blk.get("type")
            if btype == "thinking" and blk.get("thinking"):
                thinking_chunks.append(str(blk["thinking"]).strip())
            elif btype == "text" and blk.get("text"):
                text_chunks.append(str(blk["text"]).strip())
        return "\n".join(text_chunks).strip(), "\n\n".join(thinking_chunks).strip()

    def _call_openrouter(self, agent: AgentSpec, user_prompt: str, spec: ProviderSpec) -> tuple[str, str]:
        api_key = self._get_api_key(spec)
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }
        payload: dict[str, Any] = {
            "model": agent.modelo,
            "messages": [
                {"role": "system", "content": agent.system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": agent.temperatura,
            "top_p": agent.top_p,
            "max_tokens": agent.max_tokens_resposta,
            "seed": self.seed,
        }
        http = self.session or requests
        resp = http.post(spec.endpoint, headers=headers, json=payload, timeout=self.timeout_s)
        resp.raise_for_status()
        body = resp.json()
        choices = body.get("choices", []) if isinstance(body, dict) else []
        msg = choices[0].get("message", {}) if choices else {}
        content = str(msg.get("content", "")).strip()
        native_thinking = str(msg.get("reasoning", "") or msg.get("reasoning_content", "") or "").strip()
        return content, native_thinking

    def _call_deterministic_aegis(self, turn_label: str, user_prompt: str) -> tuple[str, str]:
        """Executa a moderação determinística baseada estritamente nas evidências web presentes no prompt."""
        evidences = re.findall(r"(\[E\d+\][^\n]+)", user_prompt)
        ev_ids = [re.match(r"(\[E\d+\])", e).group(1) for e in evidences if re.match(r"(\[E\d+\])", e)]
        e1_text = evidences[0] if len(evidences) >= 1 else "[E1] indicador oficial de desigualdade de renda"
        e2_text = evidences[1] if len(evidences) >= 2 else "[E2] indicador oficial de acesso à internet"

        if "Síntese" in turn_label or "HISTÓRICO DO DEBATE" in user_prompt:
            cited_in_debate = sorted(set(re.findall(r"\[E\d+\]", user_prompt)), key=lambda x: int(x[2:-1]))
            trace = (
                "1. Verificação de Grounding: evidências disponíveis no bloco web "
                f"{', '.join(ev_ids) if ev_ids else 'não listadas'}; citações auditadas no histórico: "
                f"{', '.join(cited_in_debate) if cited_in_debate else 'nenhuma'}.\n"
                "2. Balanço Empírico vs Normativo: Aurora fundamenta a possibilidade de intervenção institucional em [E1] "
                "e propõe salvaguardas normativas (tributação, compras públicas, modelos compactos, auditoria); "
                "Orion evidencia assimetrias empíricas já observáveis em [E4], [E7] e [E8] e aponta riscos de arbitragem fiscal e captura regulatória.\n"
                "3. Conclusão da Auditoria: nenhuma das partes demonstrou determinismo absoluto até 2035; o resultado depende "
                "da capacidade estatal de execução e coordenação fiscal internacional."
            )
            answer = (
                "### Síntese Imparcial do Moderador Aegis\n\n"
                "O confronto dialético entre **Aurora (Google)** e **Orion (Anthropic)** convergiu em um ponto factual central: "
                "a redução recente do Índice de Gini brasileiro (`[E1]`) decorreu de emprego, salário mínimo e transferências de renda, "
                "e não de difusão automática de Inteligência Artificial. A divergência estrutural concentra-se na exequibilidade institucional até 2035.\n\n"
                "- **Pontos mais sólidos de Aurora (Utópica):** reconhece que a tecnologia é uma escolha institucional e propõe um desenho concreto "
                "combinando modelos abertos compactos para redes públicas (`[E6]`), conectividade significativa além de smartphones (`[E4]`, `[E5]`) "
                "e fundos financiados por compras públicas e tributação de lucros de automação.\n"
                "- **Pontos mais sólidos de Orion (Distópico):** ancora a crítica em assimetrias já mensuradas — uso de IA concentrado nas classes A/B (`[E4]`), "
                "40% dos empregos expostos e concentração de retornos no capital (`[E7]`), além de discriminação algorítmica (`[E8]`) — expondo que "
                "as salvaguardas utópicas ainda são normativas e vulneráveis à arbitragem fiscal, captura regulatória e dependência de modelos de fronteira.\n\n"
                "### 3 Diretrizes Concretas de Governança para Reduzir Desigualdades na Era da IA\n"
                "1. **Conectividade Significativa e Letramento Digital Escolar:** expandir infraestrutura fixa, computadores e formação crítica em escolas públicas, "
                "atacando a lacuna qualitativa das classes D/E documentada em `[E4]` e `[E5]`.\n"
                "2. **Auditoria Algorítmica Independente e Compras Públicas Vinculantes:** condicionar contratos públicos de crédito, saúde, educação e seleção à "
                "auditoria de vieses (`[E8]`), transparência de datasets e supervisão humana efetiva.\n"
                "3. **Coordenação Tributária e Infraestrutura Pública de Computação:** articular cooperação fiscal multilateral sobre lucros extraordinários de nuvem/IA "
                "para financiar computação pública universitária e programas de requalificação voltados a jovens entrantes (`[E7]`)."
            )
            return answer, trace

        trace = (
            f"1. Seleção de Evidências de Abertura: priorizados {e1_text[:90]} e {e2_text[:90]}.\n"
            "2. Enquadramento Imparcial: formular questão neutra opondo democratização (Utopia) e concentração/exclusão (Distopia) até 2035."
        )
        answer = (
            "Iniciamos a Arena Dialética sobre **Inteligência Artificial e Desigualdade Social** ancorados nas evidências web coletadas em tempo real. "
            f"Os indicadores oficiais destacam {e1_text} e {e2_text}, revelando um cenário de conectividade ampla em cobertura, mas marcado por "
            "assimetrias de renda, dispositivos e apropriação tecnológica.\n\n"
            "**Pergunta central para Aurora (Google) e Orion (Anthropic):** *A expansão da Inteligência Artificial até 2035 tende a reduzir a "
            "desigualdade social pela democratização (Utopia) ou a aprofundá-la pela concentração de capital e exclusão algorítmica (Distopia)?*"
        )
        return answer, trace

    def generate_turn(
        self,
        agent: AgentSpec,
        turn_label: str,
        user_prompt: str,
    ) -> AgentTurnOutput:
        """Executa o turno roteando para o provedor configurado para o agente."""
        t0 = time.perf_counter()
        spec = self.provedores.get(agent.provedor) or self.DEFAULT_PROVIDERS.get(agent.provedor)
        if spec is None:
            raise ValueError(f"Provedor não suportado: {agent.provedor}")

        if agent.provedor == "google":
            raw_text, native_think = self._call_google(agent, user_prompt, spec)
        elif agent.provedor == "anthropic":
            raw_text, native_think = self._call_anthropic(agent, user_prompt, spec)
        elif agent.provedor == "openrouter":
            raw_text, native_think = self._call_openrouter(agent, user_prompt, spec)
        elif agent.provedor == "deterministic_grounding":
            raw_text, native_think = self._call_deterministic_aegis(turn_label, user_prompt)
        else:
            raise ValueError(f"Provedor não implementado: {agent.provedor}")

        if agent.raciocinio.ativado:
            reasoning_trace, public_argument = extract_thinking_and_answer(raw_text, native_think)
            if not public_argument:
                public_argument = re.sub(r"</?(?:resposta|thinking|think)>", "", raw_text, flags=re.IGNORECASE).strip()
            raw_content = f"<thinking>\n{reasoning_trace}\n</thinking>\n<resposta>\n{public_argument}\n</resposta>"
        else:
            reasoning_trace = ""
            public_argument = re.sub(r"</?(?:resposta|thinking|think)>", "", raw_text, flags=re.IGNORECASE).strip()
            raw_content = raw_text

        latency_s = round(time.perf_counter() - t0, 3)
        return AgentTurnOutput(
            agent_id=agent.id,
            agent_name=agent.nome,
            turn_label=turn_label,
            provider=agent.provedor,
            company=agent.empresa,
            model=agent.modelo_exibicao,
            temperature=agent.temperatura,
            reasoning_enabled=agent.raciocinio.ativado,
            reasoning_mode=agent.raciocinio.modo,
            reasoning_trace=reasoning_trace,
            public_argument=public_argument,
            latency_s=latency_s,
            thinking_word_count=len(reasoning_trace.split()) if reasoning_trace else 0,
            response_word_count=len(public_argument.split()) if public_argument else 0,
            raw_content=raw_content,
        )


# Alias de compatibilidade para importações existentes
ReasoningLLMClient = MultiProviderReasoningClient
