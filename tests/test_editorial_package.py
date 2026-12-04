"""Offline tests for enriched evidence dossiers and editorial packages."""
import unittest
from scripts.build_editorial_package import render_package, selected_records
from scripts.prepare_synthesis import render as render_dossier

RECORD = {
    "doi": "10.1234/example", "pmid": "12345", "pmcid": "PMC9876",
    "openalex_id": "https://openalex.org/W123",
    "title": "Twice-exceptionality and learning",
    "authors": ["Ana Silva", "Bruno Souza"],
    "publication_date": "2026-01-15", "venue": "Journal of Example Research",
    "type": ["article"], "landing_page_url": "https://pubmed.ncbi.nlm.nih.gov/12345/",
    "source_databases": ["Europe PMC", "OpenAlex", "PubMed"],
    "topic_ids": ["dupla-excepcionalidade-2e"],
    "editorial_status": "selected-for-synthesis",
    "provenance": [{"source": "PubMed", "query": "twice exceptional",
        "source_url": "https://pubmed.ncbi.nlm.nih.gov/12345/",
        "retrieved_at": "2026-12-04T00:00:00Z"}],
    "access": {"is_open_access": True, "license": "CC BY 4.0",
        "license_url": "https://creativecommons.org/licenses/by/4.0/",
        "license_verified": True},
}

class EditorialPackageTests(unittest.TestCase):
    def test_selected_records_require_human_status_or_explicit_doi(self):
        record = dict(RECORD, editorial_status="discovered")
        self.assertEqual(selected_records([record], set()), [])
        self.assertEqual(len(selected_records([record], {"10.1234/example"})), 1)

    def test_missing_requested_doi_fails_instead_of_partial_package(self):
        with self.assertRaisesRegex(ValueError, "ausente"):
            selected_records([RECORD], {"10.1234/missing"})

    def test_package_contains_both_formats_and_source_traceability(self):
        package = render_package([RECORD], {
            "title": "2e e aprendizagem", "question": "O que a pesquisa permite afirmar?",
            "audience": "Pessoas interessadas em 2e", "pillar": "Dupla excepcionalidade",
            "promise": "Explicar evidências e limites sem extrapolar", "formats": "artigo e vídeo",
        }, "2e-aprendizagem")
        for expected in ("Entregável artigo", "Entregável vídeo", "10.1234/example",
                         "PMID: 12345", "PMCID: PMC9876", "CC BY 4.0",
                         "https://pubmed.ncbi.nlm.nih.gov/12345/",
                         "SEO/GEO para YouTube", "Thumbnail e embalagem visual",
                         "Pacote NotebookLM", "D-013",
                         "Autorização de publicação:** Não concedida"):
            self.assertIn(expected, package)

    def test_package_does_not_copy_abstract_or_full_text(self):
        raw = dict(RECORD, abstract="PRIVATE ABSTRACT MUST NOT APPEAR")
        package = render_package([raw], {}, "safe-package")
        self.assertNotIn("PRIVATE ABSTRACT MUST NOT APPEAR", package)
        self.assertNotIn("PRIVATE FULL TEXT MUST NOT APPEAR", package)

    def test_verified_license_is_required_and_oa_does_not_imply_license(self):
        record = dict(RECORD, access={"is_open_access": True, "license": "CC BY 4.0", "license_verified": False})
        package = render_package([record], {}, "license-check")
        self.assertIn("Não verificada", package)
        self.assertNotIn("CC BY 4.0", package)

    def test_package_is_deterministic_for_same_inputs(self):
        brief = {"title": "T", "question": "Q", "audience": "A", "pillar": "P", "promise": "L"}
        self.assertEqual(render_package([RECORD], brief, "slug"), render_package([RECORD], brief, "slug"))

    def test_dossier_exposes_provenance_identifiers_and_license_state(self):
        dossier = render_dossier(RECORD)
        for expected in ("**PMID:** 12345", "**PMCID:** PMC9876",
                         "Proveniência dos metadados", "CC BY 4.0",
                         "publicação original foi aberta e lida"):
            self.assertIn(expected, dossier)
        self.assertNotIn("PRIVATE ABSTRACT", dossier)

if __name__ == "__main__":
    unittest.main()
