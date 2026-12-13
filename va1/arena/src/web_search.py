"""Ferramenta funcional de busca na web em tempo de execução (Item 4 — Grounding).

Integra três fontes abertas e auditáveis (sem necessidade de chave paga):
  1. World Bank Open Data API (indicadores oficiais: Índice de Gini e acesso à internet)
  2. Wikipedia PT API (definições e contexto estruturado com URL canônica)
  3. DuckDuckGo HTML (busca web aberta via BeautifulSoup)
"""

from __future__ import annotations

import re
import time
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Any
from urllib.parse import parse_qs, unquote, urlparse

import requests
from bs4 import BeautifulSoup

USER_AGENT = "ArenaDialetica-UFRPE-TAIA/1.0 (https://github.com/Carlos-Eduardo-Ribeiro/projeto-taia)"


@dataclass(frozen=True)
class SearchResult:
    source: str
    title: str
    url: str
    snippet: str
    retrieved_at_utc: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class SearchExecutionLog:
    query: str
    agent_id: str
    timestamp_utc: str
    latency_s: float
    providers_used: list[str]
    results: list[SearchResult]
    errors: list[str]

    def to_dict(self) -> dict[str, Any]:
        return {
            "query": self.query,
            "agent_id": self.agent_id,
            "timestamp_utc": self.timestamp_utc,
            "latency_s": self.latency_s,
            "providers_used": self.providers_used,
            "results": [r.to_dict() for r in self.results],
            "errors": self.errors,
        }


def _now_utc() -> str:
    return datetime.now(timezone.utc).isoformat()


def _clean_html(text: str) -> str:
    stripped = re.sub(r"<[^>]+>", " ", text or "")
    return re.sub(r"\s+", " ", stripped).strip()


def fetch_world_bank_indicators(timeout_s: int = 12, session: Any | None = None) -> list[SearchResult]:
    """Consulta indicadores oficiais do Banco Mundial (Gini e acesso à internet — Brasil)."""
    http = session or requests
    indicators = [
        ("SI.POV.GINI", "Índice de Gini (Desigualdade de Renda — Brasil, Banco Mundial)"),
        ("IT.NET.USER.ZS", "Indivíduos usando a Internet (% da população — Brasil, Banco Mundial)"),
    ]
    found: list[SearchResult] = []
    for code, label in indicators:
        api_url = f"https://api.worldbank.org/v2/country/BRA/indicator/{code}?format=json&per_page=10"
        resp = http.get(api_url, timeout=timeout_s, headers={"User-Agent": USER_AGENT})
        resp.raise_for_status()
        payload = resp.json()
        if not isinstance(payload, list) or len(payload) < 2 or not isinstance(payload[1], list):
            continue
        valid_points = [row for row in payload[1] if row.get("value") is not None]
        if not valid_points:
            continue
        latest = valid_points[0]
        prev = valid_points[1] if len(valid_points) > 1 else None
        val = round(float(latest["value"]), 2)
        year = latest.get("date", "?")
        extra = f" (ano anterior {prev['date']}: {round(float(prev['value']), 2)})" if prev else ""
        found.append(
            SearchResult(
                source="world_bank_api",
                title=label,
                url=f"https://data.worldbank.org/indicator/{code}?locations=BR",
                snippet=f"Brasil ({year}): {val}{extra}. Fonte oficial: World Bank Open Data ({code}).",
                retrieved_at_utc=_now_utc(),
            )
        )
    return found


def search_wikipedia_pt(query: str, limit: int = 2, timeout_s: int = 12, session: Any | None = None) -> list[SearchResult]:
    """Consulta a API pública da Wikipédia em Português em tempo real."""
    http = session or requests
    resp = http.get(
        "https://pt.wikipedia.org/w/api.php",
        params={
            "action": "query",
            "list": "search",
            "srsearch": query,
            "srlimit": limit,
            "format": "json",
            "utf8": 1,
        },
        timeout=timeout_s,
        headers={"User-Agent": USER_AGENT},
    )
    resp.raise_for_status()
    data = resp.json()
    items = data.get("query", {}).get("search", [])
    results: list[SearchResult] = []
    for item in items[:limit]:
        title = str(item.get("title", "")).strip()
        snippet = _clean_html(str(item.get("snippet", "")))
        slug = title.replace(" ", "_")
        results.append(
            SearchResult(
                source="wikipedia_pt",
                title=title,
                url=f"https://pt.wikipedia.org/wiki/{slug}",
                snippet=snippet,
                retrieved_at_utc=_now_utc(),
            )
        )
    return results


def parse_duckduckgo_html(html: str, limit: int = 2) -> list[SearchResult]:
    """Extrai resultados estruturados (título, URL real e trecho) do HTML do DuckDuckGo."""
    soup = BeautifulSoup(html, "html.parser")
    results: list[SearchResult] = []
    for block in soup.select(".result"):
        link = block.select_one("a.result__a")
        if not link:
            continue
        title = link.get_text(" ", strip=True)
        href = str(link.get("href", "")).strip()
        if "uddg=" in href:
            parsed = parse_qs(urlparse(href).query)
            if "uddg" in parsed and parsed["uddg"]:
                href = unquote(parsed["uddg"][0])
        snip_el = block.select_one(".result__snippet")
        snippet = snip_el.get_text(" ", strip=True) if snip_el else ""
        if title and href.startswith("http"):
            results.append(
                SearchResult(
                    source="duckduckgo_html",
                    title=title,
                    url=href,
                    snippet=snippet,
                    retrieved_at_utc=_now_utc(),
                )
            )
        if len(results) >= limit:
            break
    return results


def search_duckduckgo(query: str, limit: int = 2, timeout_s: int = 12, session: Any | None = None) -> list[SearchResult]:
    """Realiza busca aberta via endpoint HTML do DuckDuckGo."""
    http = session or requests
    resp = http.post(
        "https://html.duckduckgo.com/html/",
        data={"q": query, "kl": "br-pt"},
        timeout=timeout_s,
        headers={"User-Agent": USER_AGENT},
    )
    resp.raise_for_status()
    return parse_duckduckgo_html(resp.text, limit=limit)


class LiveWebSearchTool:
    """Ferramenta de busca web acoplável aos agentes da arena com log auditável."""

    def __init__(
        self,
        enabled_sources: tuple[str, ...] = ("world_bank_api", "wikipedia_pt", "duckduckgo_html"),
        max_results: int = 3,
        timeout_s: int = 12,
        session: Any | None = None,
    ) -> None:
        self.enabled_sources = enabled_sources
        self.max_results = max_results
        self.timeout_s = timeout_s
        self.session = session
        self.history: list[SearchExecutionLog] = []
        self._wb_fetched = False

    def search(self, query: str, agent_id: str = "aegis") -> SearchExecutionLog:
        t0 = time.perf_counter()
        results: list[SearchResult] = []
        providers_used: list[str] = []
        errors: list[str] = []

        # 1. Indicadores oficiais do Banco Mundial (quando consulta menciona Gini/renda/internet/Brasil)
        if "world_bank_api" in self.enabled_sources and not self._wb_fetched:
            try:
                wb_items = fetch_world_bank_indicators(timeout_s=self.timeout_s, session=self.session)
                if wb_items:
                    results.extend(wb_items)
                    providers_used.append("world_bank_api")
                    self._wb_fetched = True
            except Exception as exc:
                errors.append(f"world_bank_api: {exc}")

        # 2. Wikipédia PT (alta estabilidade e URL canônica)
        if "wikipedia_pt" in self.enabled_sources:
            try:
                wiki_items = search_wikipedia_pt(
                    query=query,
                    limit=max(1, min(2, self.max_results)),
                    timeout_s=self.timeout_s,
                    session=self.session,
                )
                if wiki_items:
                    results.extend(wiki_items)
                    providers_used.append("wikipedia_pt")
            except Exception as exc:
                errors.append(f"wikipedia_pt: {exc}")

        # 3. DuckDuckGo HTML (busca web aberta)
        if "duckduckgo_html" in self.enabled_sources and len(results) < self.max_results:
            try:
                ddg_items = search_duckduckgo(
                    query=query,
                    limit=max(1, self.max_results - len(results)),
                    timeout_s=self.timeout_s,
                    session=self.session,
                )
                if ddg_items:
                    results.extend(ddg_items)
                    providers_used.append("duckduckgo_html")
            except Exception as exc:
                errors.append(f"duckduckgo_html: {exc}")

        log = SearchExecutionLog(
            query=query,
            agent_id=agent_id,
            timestamp_utc=_now_utc(),
            latency_s=round(time.perf_counter() - t0, 3),
            providers_used=providers_used,
            results=results[: self.max_results + 2],
            errors=errors,
        )
        self.history.append(log)
        return log

    def format_evidence_block(self) -> str:
        """Formata todas as evidências coletadas num bloco estruturado para injeção nos prompts."""
        lines = ["[EVIDÊNCIAS WEB EM TEMPO REAL]"]
        idx = 1
        seen_urls: set[str] = set()
        for entry in self.history:
            for item in entry.results:
                if item.url in seen_urls:
                    continue
                seen_urls.add(item.url)
                lines.append(
                    f"[E{idx}] ({item.source}) {item.title}: {item.snippet} | URL: {item.url}"
                )
                idx += 1
        if idx == 1:
            lines.append("(Nenhuma evidência externa recuperada nesta execução.)")
        return "\n".join(lines)
