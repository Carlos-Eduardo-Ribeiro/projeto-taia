"""Suíte de testes automatizados da Arena Dialética Multiagente Multi-Empresa (va1/arena)."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ARENA_ROOT = Path(__file__).resolve().parent.parent
if str(ARENA_ROOT) not in sys.path:
    sys.path.insert(0, str(ARENA_ROOT))

from src.arena_runner import run_arena
from src.config_loader import load_arena_config
from src.reasoning_engine import MultiProviderReasoningClient, extract_thinking_and_answer
from src.web_search import LiveWebSearchTool, parse_duckduckgo_html


class FakeHTTPResponse:
    def __init__(self, payload=None, text="", status_code=200):
        self._payload = payload
        self.text = text
        self.status_code = status_code

    def raise_for_status(self):
        return None

    def json(self):
        return self._payload


class FakeSearchSession:
    def get(self, url, **kwargs):
        if "api.worldbank.org" in url and "SI.POV.GINI" in url:
            return FakeHTTPResponse([{}, [{"date": "2024", "value": 50.3}, {"date": "2023", "value": 51.5}]])
        if "api.worldbank.org" in url and "IT.NET.USER.ZS" in url:
            return FakeHTTPResponse([{}, [{"date": "2024", "value": 84.46}]])
        if "wikipedia.org" in url:
            return FakeHTTPResponse(
                {
                    "query": {
                        "search": [
                            {
                                "title": "Desigualdade econômica",
                                "snippet": "A <span>desigualdade</span> de renda mede a distribuição entre grupos.",
                            }
                        ]
                    }
                }
            )
        raise AssertionError(f"URL inesperada: {url}")

    def post(self, url, **kwargs):
        html = (
            '<div class="result">'
            '<a class="result__a" href="https://duckduckgo.com/l/?uddg=https%3A%2F%2Fexemplo.org%2Fia-desigualdade">Relatório IA e Desigualdade</a>'
            '<a class="result__snippet">Análise sobre automação e concentração de renda.</a>'
            "</div>"
        )
        return FakeHTTPResponse(text=html)


class FakeMultiProviderSession:
    """Simula chamadas reais para Google Gemini API, Anthropic Messages API e OpenRouter."""

    def __init__(self):
        self.calls: list[tuple[str, dict]] = []

    def post(self, url, json=None, headers=None, params=None, **kwargs):
        self.calls.append((url, json or {}))
        if "generativelanguage.googleapis.com" in url:
            return FakeHTTPResponse(
                {
                    "candidates": [
                        {
                            "content": {
                                "parts": [
                                    {
                                        "text": (
                                            "Proposta utópica baseada em modelos abertos locais, educação pública e "
                                            "políticas redistributivas considerando [E1] e [E2]."
                                        )
                                    }
                                ]
                            }
                        }
                    ]
                }
            )
        if "api.anthropic.com" in url:
            return FakeHTTPResponse(
                {
                    "content": [
                        {
                            "type": "thinking",
                            "thinking": (
                                "1. Premissas: Aurora pressupõe difusão institucional.\n"
                                "2. Checagem contra [E1] (Gini 50.3) e [E2].\n"
                                "3. Risco de concentração de capital e exclusão algorítmica.\n"
                                "4. Síntese dos 2 argumentos centrais."
                            ),
                        },
                        {
                            "type": "text",
                            "text": (
                                "<resposta>Refutação sistêmica fundamentada em [E1] e [E2]: "
                                "os ganhos de produtividade concentram-se nos detentores de capital.</resposta>"
                            ),
                        },
                    ]
                }
            )
        if "openrouter.ai" in url:
            return FakeHTTPResponse(
                {
                    "choices": [
                        {
                            "message": {
                                "reasoning": "Passo analítico interno via OpenRouter.",
                                "content": "Resposta pública via OpenRouter citando [E1].",
                            }
                        }
                    ]
                }
            )
        raise AssertionError(f"Endpoint externo inesperado no mock: {url}")


class ArenaTests(unittest.TestCase):
    def test_config_and_prompts_load_multi_company(self):
        cfg = load_arena_config()
        self.assertEqual(set(cfg.agentes.keys()), {"moderador", "utopico", "distopico"})
        self.assertEqual(cfg.llm_provedor, "multi_provider")

        # Verifica empresas distintas (nenhuma empresa repetida entre agentes)
        empresas = [ag.empresa for ag in cfg.agentes.values()]
        self.assertEqual(len(empresas), len(set(empresas)))
        self.assertEqual(cfg.agentes["utopico"].provedor, "google")
        self.assertEqual(cfg.agentes["distopico"].provedor, "anthropic")
        self.assertEqual(cfg.agentes["moderador"].provedor, "deterministic_grounding")

        # Parâmetros de temperatura, busca e raciocínio
        self.assertIn("web_search", cfg.agentes["moderador"].ferramentas_ativadas)
        self.assertIn("web_search", cfg.agentes["distopico"].ferramentas_ativadas)
        self.assertTrue(cfg.agentes["distopico"].raciocinio.ativado)
        self.assertFalse(cfg.agentes["utopico"].raciocinio.ativado)
        self.assertGreater(cfg.agentes["utopico"].temperatura, cfg.agentes["distopico"].temperatura)

        for ag in cfg.agentes.values():
            self.assertGreater(len(ag.system_prompt), 100)

    def test_no_ollama_or_qwen_in_arena_repository(self):
        forbidden = ("ollama", "qwen")
        files_to_check = [
            ARENA_ROOT / "config.yaml",
            ARENA_ROOT / "CONTEXT.md",
            ARENA_ROOT / "README.md",
            ARENA_ROOT / "EVIDENCIAS_ARENA.md",
            *sorted((ARENA_ROOT / "prompts").glob("*.md")),
            *sorted((ARENA_ROOT / "src").glob("*.py")),
            *sorted((ARENA_ROOT / "resultados").glob("*")),
        ]
        for fpath in files_to_check:
            if not fpath.is_file():
                continue
            text = fpath.read_text(encoding="utf-8").lower()
            for term in forbidden:
                self.assertNotIn(term, text, f"Referência proibida '{term}' encontrada em {fpath}")

    def test_duckduckgo_parser_unwraps_redirect(self):
        html = (
            '<div class="result">'
            '<a class="result__a" href="/l/?uddg=https%3A%2F%2Fdata.worldbank.org%2Findicator%2FSI.POV.GINI">Gini</a>'
            '<div class="result__snippet">Índice oficial.</div>'
            "</div>"
        )
        items = parse_duckduckgo_html(html, limit=2)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0].url, "https://data.worldbank.org/indicator/SI.POV.GINI")

    def test_extract_thinking_and_answer_xml_and_markdown(self):
        raw_xml = "<thinking>Passo 1. Checar Gini.</thinking>\n<resposta>Texto público limpo.</resposta>"
        trace, pub = extract_thinking_and_answer(raw_xml)
        self.assertIn("Checar Gini", trace)
        self.assertEqual(pub, "Texto público limpo.")
        self.assertNotIn("<thinking>", pub)

        raw_md = (
            "### Cadeia de Raciocínio (Thinking)\n"
            "1. Premissas de Aurora.\n2. Checagem contra [E1].\n\n"
            "### Argumento Público\n"
            "Crítica pública fundamentada em [E1]."
        )
        trace_md, pub_md = extract_thinking_and_answer(raw_md)
        self.assertIn("Premissas de Aurora", trace_md)
        self.assertEqual(pub_md, "Crítica pública fundamentada em [E1].")

    def test_end_to_end_multi_provider_arena_with_mocks(self):
        cfg = load_arena_config()
        search_tool = LiveWebSearchTool(session=FakeSearchSession())
        mock_http = FakeMultiProviderSession()
        llm_client = MultiProviderReasoningClient(provedores=cfg.provedores, session=mock_http)

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            metrics = run_arena(cfg, search_tool, llm_client, out)
            self.assertEqual(metrics["total_turns"], 6)
            self.assertGreaterEqual(metrics["search_queries_executed"], 4)
            self.assertEqual(metrics["thinking_turns_with_trace"], 4)
            self.assertEqual(len(metrics["empresas_distintas"]), 3)

            # Confirma chamadas separadas para Google (2 turnos) e Anthropic (2 turnos com thinking)
            google_calls = [p for u, p in mock_http.calls if "generativelanguage.googleapis.com" in u]
            anthropic_calls = [p for u, p in mock_http.calls if "api.anthropic.com" in u]
            self.assertEqual(len(google_calls), 2)
            self.assertEqual(len(anthropic_calls), 2)
            self.assertIn("thinking", anthropic_calls[0])

            for fname in ("search_trace.json", "reasoning_traces.json", "debate_metrics.json", "debate_log.md"):
                self.assertTrue((out / fname).is_file(), f"Arquivo ausente: {fname}")

            traces = json.loads((out / "reasoning_traces.json").read_text(encoding="utf-8"))
            self.assertEqual(traces["thinking_turns_count"], 4)

    def test_persisted_real_results_integrity(self):
        res_dir = ARENA_ROOT / "resultados"
        for fname in ("search_trace.json", "reasoning_traces.json", "debate_metrics.json", "debate_log.md"):
            self.assertTrue((res_dir / fname).is_file(), f"Artefato real ausente: {fname}")

        search_data = json.loads((res_dir / "search_trace.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(search_data["total_queries"], 4)
        self.assertGreaterEqual(search_data["total_results"], 8)

        traces_data = json.loads((res_dir / "reasoning_traces.json").read_text(encoding="utf-8"))
        self.assertEqual(traces_data["thinking_turns_count"], 4)
        anthropic_traces = [t for t in traces_data["traces"] if t["provider"] == "anthropic"]
        self.assertEqual(len(anthropic_traces), 2)
        for tr in anthropic_traces:
            self.assertGreater(tr["thinking_word_count"], 50)

        metrics_data = json.loads((res_dir / "debate_metrics.json").read_text(encoding="utf-8"))
        self.assertEqual(metrics_data["total_turns"], 6)
        self.assertIn("Google", metrics_data["empresas_distintas"])
        self.assertIn("Anthropic", metrics_data["empresas_distintas"])

        log_text = (res_dir / "debate_log.md").read_text(encoding="utf-8")
        self.assertIn("<details>", log_text)
        self.assertIn("https://data.worldbank.org/indicator/SI.POV.GINI?locations=BR", log_text)
        self.assertIn("Diretrizes Concretas de Governança", log_text)
        self.assertTrue((ARENA_ROOT / "figs" / "diagrama_arena.png").is_file())


if __name__ == "__main__":
    unittest.main()
