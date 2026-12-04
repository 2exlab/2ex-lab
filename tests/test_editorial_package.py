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

    def test_real_lesecq_metadata_runs_through_package_generator(self):
        """Exercise the real generator entry point with the selected Lesecq source metadata."""
        import json
        import os
        import tempfile
        from pathlib import Path
        from unittest.mock import patch
        from scripts import build_editorial_package as generator

        source = {
            "doi": "10.1002/dys.70050",
            "pmid": "42878111",
            "pmcid": "PMC13670182",
            "title": "Revisiting Identification Thresholds of Specific Learning Disorders (SLD) in Gifted Children (GC). A Comparison of Three Groups: Twice-Exceptional (TE) Children, GC Without SLD and Non-GC With SLD",
            "authors": ["Laurent Lesecq", "Laurent Querne", "Julie Gornes", "Laura Buffo", "Louise Corbel", "Loïse Perrais", "Maëlys Kartner", "Anne Gaelle Le Moing", "Beatrice Bourdin", "Patrick Berquin"],
            "publication_date": "2026-10-15",
            "publication_date_note": "First published online by Wiley on 2026-10-15; PubMed issue date 2026 Nov.",
            "venue": "Dyslexia, Volume 32, Issue 4, article e70050",
            "type": ["Journal Article", "Comparative Study"],
            "landing_page_url": "https://onlinelibrary.wiley.com/doi/10.1002/dys.70050",
            "source_databases": ["PubMed", "Wiley Online Library"],
            "topic_ids": ["dupla-excepcionalidade-2e", "altas-habilidades-superdotacao", "dislexia-e-aprendizagem"],
            "editorial_status": "selected-for-synthesis",
            "provenance": [
                {"source": "Wiley Online Library", "query": "DOI 10.1002/dys.70050",
                 "source_url": "https://onlinelibrary.wiley.com/doi/10.1002/dys.70050",
                 "retrieved_at": "2026-12-03T23:59:00-03:00"},
                {"source": "PubMed", "query": "PMID 42878111",
                 "source_url": "https://pubmed.ncbi.nlm.nih.gov/42878111/",
                 "retrieved_at": "2026-12-03T23:59:00-03:00"},
            ],
            "access": {"is_open_access": True, "license": None, "license_url": None, "license_verified": None},
            "metadata_conflicts": [
                {"field": "publication_date",
                 "values": ["2026-10-15 (Wiley first published online)", "2026-11 (PubMed issue date)"],
                 "note": "Different publication-date conventions; retain both."}
            ],
            "editorial_note": "Metadata only. No abstract or full text stored. Retraction status not independently verified."
        }

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            inbox = root / "inbox.json"
            output = root / "editorial-packages"
            inbox.write_text(json.dumps({"records": [source]}, ensure_ascii=False), encoding="utf-8")
            env = {
                "SELECT_DOIS": "",
                "PACKAGE_SLUG": "lesecq-2026-real-run",
                "PACKAGE_TITLE": "Lesecq et al. (2026) — 2e e dificuldades de aprendizagem",
                "EDITORIAL_QUESTION": "O que o estudo investigou e quais são seus limites?",
                "EDITORIAL_AUDIENCE": "Pessoas 2e, familiares, educadores e interessados em ciência",
                "EDITORIAL_PILLAR": "Ciência e neurodiversidade",
                "EDITORIAL_PROMISE": "Explicar desenho, contribuição e limites sem criar critérios diagnósticos",
                "EDITORIAL_FORMATS": "vídeo",
            }
            with patch.object(generator, "ROOT", root), patch.object(generator, "INBOX", inbox), patch.object(generator, "OUT", output), patch.dict(os.environ, env, clear=False):
                generator.main()

            generated = output / "lesecq-2026-real-run.md"
            self.assertTrue(generated.exists())
            package = generated.read_text(encoding="utf-8")
            for expected in (
                "10.1002/dys.70050", "42878111", "PMC13670182",
                "https://onlinelibrary.wiley.com/doi/10.1002/dys.70050",
                "https://pubmed.ncbi.nlm.nih.gov/42878111/",
                "Não verificada; não presumir permissão de reprodução",
                "2026-10-15", "2026-11", "Different publication-date conventions", "D-014", "SEO/GEO para YouTube",
                "Pacote NotebookLM", "Thumbnail e embalagem visual",
                "Autorização de publicação:** Não concedida",
            ):
                self.assertIn(expected, package)
            self.assertNotIn("PRIVATE ABSTRACT MUST NOT APPEAR", package)
            self.assertNotIn("PRIVATE FULL TEXT MUST NOT APPEAR", package)

if __name__ == "__main__":
    unittest.main()
