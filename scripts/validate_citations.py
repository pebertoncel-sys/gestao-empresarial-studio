#!/usr/bin/env python3
"""Valida pares Markdown [ID](URL) contra references/fontes.md, sem rede.

Uso na raiz do repositório:
    python scripts/validate_citations.py resposta.md
    python scripts/validate_citations.py resposta.md --catalog caminho/fontes.md
    python -m unittest discover -s tests -p "test_*.py"

O script valida somente a correspondência exata ID↔URL. Não verifica se a URL
abre nem se o conteúdo da página sustenta semanticamente uma afirmação.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Optional
from urllib.parse import urlsplit


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CATALOG = (
    REPOSITORY_ROOT / "skills" / "apoio-gestao" / "references" / "fontes.md"
)
SOURCE_ID = r"[A-Z][0-9]+"
HEADING_RE = re.compile(r"^### \[(?P<id>" + SOURCE_ID + r")\]\s+.+$")
LINK_FIELD_RE = re.compile(r"^\s*-\s+\*\*Link:\*\*\s*<(?P<url>[^>]+)>")
TABLE_LINK_RE = re.compile(
    r"^\|\s*\[(?P<id>" + SOURCE_ID + r")\]\((?P<url>[^)]+)\)\s*\|"
)
CITATION_RE = re.compile(
    r"\[(?P<id>[A-Z][A-Z0-9]*)\]\((?P<url>[^)\r\n]*)\)"
)


class CatalogFormatError(ValueError):
    """O catálogo está incompleto, ambíguo ou fora do formato esperado."""


@dataclass(frozen=True)
class Citation:
    source_id: str
    url: str
    line: int


@dataclass(frozen=True)
class ValidationIssue:
    line: int
    message: str


def _validated_url(source_id: str, url: str, line_number: int) -> str:
    normalized = url.strip()
    try:
        parsed = urlsplit(normalized)
        parsed.port  # Acessar a porta também valida seu formato e faixa.
    except ValueError as error:
        raise CatalogFormatError(
            "linha {}: URL inválida para {}: {}".format(
                line_number, source_id, error
            )
        ) from error
    if parsed.scheme != "https" or not parsed.hostname:
        raise CatalogFormatError(
            "linha {}: URL de {} deve ser HTTPS absoluta e ter um host".format(
                line_number, source_id
            )
        )
    return normalized


def parse_catalog(markdown: str) -> Dict[str, str]:
    """Lê entradas detalhadas e linhas de tabela do catálogo Markdown.

    Entradas duplicadas com a mesma URL são permitidas porque o catálogo lista
    alguns cursos no índice e novamente em suas fichas. URLs conflitantes para
    o mesmo ID causam erro, em vez de escolher uma delas silenciosamente.
    """
    catalog: Dict[str, str] = {}
    current_id: Optional[str] = None
    current_url: Optional[str] = None
    current_line = 0

    def add_entry(source_id: str, url: str, line_number: int) -> None:
        canonical_url = _validated_url(source_id, url, line_number)
        previous = catalog.get(source_id)
        if previous is not None and previous != canonical_url:
            raise CatalogFormatError(
                "linha {}: ID {} tem URLs conflitantes: {!r} e {!r}".format(
                    line_number, source_id, previous, canonical_url
                )
            )
        catalog[source_id] = canonical_url

    def finish_heading() -> None:
        if current_id is not None and current_url is None:
            raise CatalogFormatError(
                "linha {}: entrada {} não tem campo **Link** válido".format(
                    current_line, current_id
                )
            )

    for line_number, line in enumerate(markdown.splitlines(), start=1):
        heading_match = HEADING_RE.match(line)
        if line.startswith("### [") and heading_match is None:
            raise CatalogFormatError(
                "linha {}: cabeçalho de fonte fora do formato ### [ID] Título".format(
                    line_number
                )
            )
        if heading_match:
            finish_heading()
            current_id = heading_match.group("id")
            current_url = None
            current_line = line_number
            continue

        table_match = TABLE_LINK_RE.match(line)
        if line.lstrip().startswith("| [") and table_match is None:
            raise CatalogFormatError(
                "linha {}: linha de tabela de fonte não tem ID e URL no formato esperado".format(
                    line_number
                )
            )
        if table_match:
            add_entry(
                table_match.group("id"), table_match.group("url"), line_number
            )
            continue

        link_match = LINK_FIELD_RE.match(line)
        if link_match and current_id is not None:
            url = _validated_url(current_id, link_match.group("url"), line_number)
            if current_url is not None and current_url != url:
                raise CatalogFormatError(
                    "linha {}: entrada {} tem mais de uma URL canônica".format(
                        line_number, current_id
                    )
                )
            current_url = url
            add_entry(current_id, url, line_number)

    finish_heading()
    if not catalog:
        raise CatalogFormatError("nenhuma fonte reconhecida no catálogo")
    return catalog


def extract_citations(markdown: str) -> List[Citation]:
    """Extrai links de citação no formato [ID](URL), preservando a linha."""
    citations: List[Citation] = []
    for line_number, line in enumerate(markdown.splitlines(), start=1):
        for match in CITATION_RE.finditer(line):
            url = match.group("url").strip()
            if url.startswith("<") and url.endswith(">"):  # forma Markdown opcional
                url = url[1:-1].strip()
            citations.append(
                Citation(
                    source_id=match.group("id"),
                    url=url,
                    line=line_number,
                )
            )
    return citations


def validate_citations(
    citations: Iterable[Citation], catalog: Dict[str, str]
) -> List[ValidationIssue]:
    """Retorna problemas de ID/URL; não acessa nem interpreta páginas web."""
    citation_list = list(citations)
    if not citation_list:
        return [
            ValidationIssue(
                line=0,
                message="nenhuma citação no formato [ID](URL) foi encontrada",
            )
        ]

    issues: List[ValidationIssue] = []
    for citation in citation_list:
        canonical_url = catalog.get(citation.source_id)
        if canonical_url is None:
            issues.append(
                ValidationIssue(
                    citation.line,
                    "ID desconhecido no catálogo: {}".format(citation.source_id),
                )
            )
        elif not citation.url:
            issues.append(
                ValidationIssue(
                    citation.line,
                    "URL ausente para o ID {}".format(citation.source_id),
                )
            )
        elif citation.url != canonical_url:
            issues.append(
                ValidationIssue(
                    citation.line,
                    "URL divergente para {}: esperada {!r}, recebida {!r}".format(
                        citation.source_id, canonical_url, citation.url
                    ),
                )
            )
    return issues


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Confere se links [ID](URL) de uma resposta correspondem ao "
            "catálogo local; não verifica acesso nem conteúdo das páginas."
        )
    )
    parser.add_argument("draft", type=Path, help="arquivo Markdown da resposta a conferir")
    parser.add_argument(
        "--catalog",
        type=Path,
        default=DEFAULT_CATALOG,
        help="caminho do fontes.md (padrão: catálogo deste repositório)",
    )
    args = parser.parse_args(argv)

    try:
        catalog_text = args.catalog.read_text(encoding="utf-8")
        draft_text = args.draft.read_text(encoding="utf-8")
        catalog = parse_catalog(catalog_text)
    except (OSError, UnicodeError, CatalogFormatError) as error:
        print("ERRO: {}".format(error), file=sys.stderr)
        return 2

    citations = extract_citations(draft_text)
    issues = validate_citations(citations, catalog)
    if issues:
        for issue in issues:
            prefix = "linha {}: ".format(issue.line) if issue.line else ""
            print("ERRO: {}{}".format(prefix, issue.message), file=sys.stderr)
        return 1

    print(
        "OK: {} citação(ões) correspondem ao ID e à URL do catálogo. "
        "Acesso e conteúdo da fonte ainda exigem conferência humana.".format(
            len(citations)
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
