"""Testes de regressão locais para scripts/validate_citations.py."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from scripts.validate_citations import (
    CatalogFormatError,
    DEFAULT_CATALOG,
    extract_citations,
    main,
    parse_catalog,
    validate_citations,
)


SAMPLE_CATALOG = """# Catálogo de teste

| ID | Curso | Link |
|---|---|---|
| [C18](https://example.test/curso) | Curso de exemplo | gratuito |

## Referências

### [C1] Lei de exemplo

- **Link:** <https://example.test/lei> (abriu)
- **Tipo:** lei
"""


class ParseCatalogTests(unittest.TestCase):
    def test_real_catalog_is_readable_and_has_expected_ids(self):
        catalog = parse_catalog(DEFAULT_CATALOG.read_text(encoding="utf-8"))
        self.assertIn("C1", catalog)
        self.assertIn("C18", catalog)
        self.assertIn("R26", catalog)
        self.assertTrue(catalog["C1"].startswith("https://"))

    def test_reads_table_links_and_detailed_entries(self):
        catalog = parse_catalog(SAMPLE_CATALOG)
        self.assertEqual(catalog["C18"], "https://example.test/curso")
        self.assertEqual(catalog["C1"], "https://example.test/lei")

    def test_accepts_same_id_repeated_with_same_canonical_url(self):
        markdown = SAMPLE_CATALOG + (
            "\n### [C18] Curso detalhado\n\n"
            "- **Link:** <https://example.test/curso>\n"
        )
        catalog = parse_catalog(markdown)
        self.assertEqual(catalog["C18"], "https://example.test/curso")

    def test_rejects_entry_without_link(self):
        with self.assertRaisesRegex(CatalogFormatError, "não tem campo"):
            parse_catalog("### [C1] Fonte sem link\n")

    def test_rejects_non_https_catalog_url(self):
        markdown = SAMPLE_CATALOG.replace(
            "https://example.test/lei", "http://example.test/lei"
        )
        with self.assertRaisesRegex(CatalogFormatError, "HTTPS"):
            parse_catalog(markdown)

    def test_rejects_https_url_without_host(self):
        markdown = SAMPLE_CATALOG.replace(
            "https://example.test/lei", "https:///missing-host"
        )
        with self.assertRaisesRegex(CatalogFormatError, "host"):
            parse_catalog(markdown)

    def test_rejects_conflicting_urls_for_same_id(self):
        markdown = SAMPLE_CATALOG + "\n| [C1](https://example.test/outra) | duplicada | — |\n"
        with self.assertRaisesRegex(CatalogFormatError, "URLs conflitantes"):
            parse_catalog(markdown)


class CitationValidationTests(unittest.TestCase):
    def setUp(self):
        self.catalog = parse_catalog(SAMPLE_CATALOG)

    def test_accepts_canonical_id_and_url(self):
        citations = extract_citations("Fonte: [C1](https://example.test/lei).")
        self.assertEqual(validate_citations(citations, self.catalog), [])

    def test_rejects_wrong_url_for_known_id(self):
        citations = extract_citations("Fonte: [C1](https://example.test/outra).")
        issues = validate_citations(citations, self.catalog)
        self.assertEqual(len(issues), 1)
        self.assertIn("URL divergente", issues[0].message)
        self.assertEqual(issues[0].line, 1)

    def test_rejects_unknown_id(self):
        citations = extract_citations("Fonte: [C99](https://example.test/lei).")
        issues = validate_citations(citations, self.catalog)
        self.assertEqual(len(issues), 1)
        self.assertIn("ID desconhecido", issues[0].message)

    def test_rejects_empty_url(self):
        citations = extract_citations("Fonte: [C1]().")
        issues = validate_citations(citations, self.catalog)
        self.assertEqual(len(issues), 1)
        self.assertIn("URL ausente", issues[0].message)

    def test_rejects_document_without_markdown_citations(self):
        issues = validate_citations(extract_citations("Sem referências."), self.catalog)
        self.assertEqual(len(issues), 1)
        self.assertIn("nenhuma citação", issues[0].message)

    def test_command_line_returns_zero_for_valid_draft(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            catalog_path = root / "fontes.md"
            draft_path = root / "resposta.md"
            catalog_path.write_text(SAMPLE_CATALOG, encoding="utf-8")
            draft_path.write_text(
                "Regra da fonte [C1](https://example.test/lei).\n",
                encoding="utf-8",
            )
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                result = main([str(draft_path), "--catalog", str(catalog_path)])
        self.assertEqual(result, 0)
        self.assertIn("conferência humana", output.getvalue())

    def test_command_line_uses_real_catalog_by_default(self):
        with tempfile.TemporaryDirectory() as directory:
            draft_path = Path(directory) / "resposta.md"
            draft_path.write_text(
                "Fonte: [C18](https://loja.sebrae.com.br/como-definir-o-preco-de-venda-1-371440103446).\n",
                encoding="utf-8",
            )
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                result = main([str(draft_path)])
        self.assertEqual(result, 0)
        self.assertIn("1 citação(ões)", output.getvalue())

    def test_command_line_returns_one_for_mismatch(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            catalog_path = root / "fontes.md"
            draft_path = root / "resposta.md"
            catalog_path.write_text(SAMPLE_CATALOG, encoding="utf-8")
            draft_path.write_text("[C1](https://example.test/outro)\n", encoding="utf-8")
            errors = io.StringIO()
            with contextlib.redirect_stderr(errors):
                result = main([str(draft_path), "--catalog", str(catalog_path)])
        self.assertEqual(result, 1)
        self.assertIn("URL divergente", errors.getvalue())

    def test_command_line_returns_two_for_catalog_error(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            catalog_path = root / "fontes.md"
            draft_path = root / "resposta.md"
            catalog_path.write_text("### [C1] Fonte sem link\n", encoding="utf-8")
            draft_path.write_text("[C1](https://example.test/lei)\n", encoding="utf-8")
            errors = io.StringIO()
            with contextlib.redirect_stderr(errors):
                result = main([str(draft_path), "--catalog", str(catalog_path)])
        self.assertEqual(result, 2)
        self.assertIn("não tem campo", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
