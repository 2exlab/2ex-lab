"""Offline tests for the conservative scientific metadata contract."""
import unittest

from scripts.research_records import (
    contains_protected_content,
    deduplicate_records,
    normalize_doi,
    normalize_pmcid,
    normalize_pmid,
    normalize_record,
)


class ScientificRecordTests(unittest.TestCase):
    def test_normalizes_identifiers(self):
        record = normalize_record({
            "doi": "https://doi.org/10.1234/ABC.1",
            "pmid": "PMID: 12345",
            "pmcid": "pmcid: PMC9876",
            "openalex_id": "https://openalex.org/W123/",
        })
        self.assertEqual(record["doi"], "10.1234/abc.1")
        self.assertEqual(record["pmid"], "12345")
        self.assertEqual(record["pmcid"], "PMC9876")
        self.assertEqual(record["openalex_id"], "https://openalex.org/W123")
        self.assertEqual(normalize_doi("doi:10.1234/X"), "10.1234/x")
        self.assertEqual(normalize_pmid("PMID: 8"), "8")
        self.assertEqual(normalize_pmcid("pmc9"), "PMC9")

    def test_strips_abstract_and_full_text_recursively(self):
        record = normalize_record({
            "title": "Study",
            "abstract": "protected abstract",
            "abstracts": ["protected abstract variant"],
            "abstract_inverted_index": {"word": [1]},
            "nested": {"fullText": "protected body", "keep": "metadata"},
        })
        self.assertFalse(contains_protected_content(record))
        self.assertEqual(record["nested"], {"keep": "metadata"})

    def test_same_doi_deduplicates_and_merges_sources(self):
        result = deduplicate_records([
            {"doi": "10.1234/x", "title": "Study", "source_database": "OpenAlex"},
            {"doi": "https://doi.org/10.1234/X", "title": "Study", "source_database": "Crossref"},
        ])
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["source_databases"], ["Crossref", "OpenAlex"])

    def test_pubmed_europe_pmc_identifiers_merge_without_losing_provenance(self):
        result = deduplicate_records([
            {"pmid": "12345", "doi": "10.1234/example", "title": "Study",
             "source_database": "PubMed", "source_databases": ["PubMed"]},
            {"pmid": "PMID:12345", "pmcid": "PMC9876",
             "doi": "https://doi.org/10.1234/EXAMPLE", "title": "Study",
             "source_database": "Europe PMC", "source_databases": ["Europe PMC"]},
        ])
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["pmcid"], "PMC9876")
        self.assertEqual(result[0]["source_databases"], ["Europe PMC", "PubMed"])

    def test_pmid_and_pmcid_are_identity_keys(self):
        result = deduplicate_records([
            {"pmid": "123", "title": "A"},
            {"pmid": "PMID:123", "title": "Different title"},
            {"pmcid": "PMC7", "title": "B"},
            {"pmcid": "pmc7", "title": "Another title"},
        ])
        self.assertEqual(len(result), 2)

    def test_openalex_id_is_identity_key(self):
        result = deduplicate_records([
            {"openalex_id": "https://openalex.org/W1", "title": "A"},
            {"openalex_id": "https://openalex.org/W1/", "title": "B"},
        ])
        self.assertEqual(len(result), 1)

    def test_title_year_fallback_requires_author_overlap(self):
        result = deduplicate_records([
            {"title": "A Study of 2e", "publication_date": "2025-01-01", "authors": ["Ana Silva"]},
            {"title": "A study of 2E!", "publication_date": "2025-09-01", "authors": ["Ana Silva", "João"]},
            {"title": "A Study of 2e", "publication_date": "2025-01-01", "authors": ["Carlos Souza"]},
        ])
        self.assertEqual(len(result), 2)
        self.assertEqual(len(result[0]["authors"]), 2)

    def test_conflicting_identifiers_block_title_fallback(self):
        result = deduplicate_records([
            {"doi": "10.1/a", "title": "Same study", "publication_date": "2024-01-01", "authors": ["A"]},
            {"doi": "10.1/b", "title": "Same study", "publication_date": "2024-01-01", "authors": ["A"]},
        ])
        self.assertEqual(len(result), 2)

    def test_human_editorial_status_is_preserved(self):
        result = deduplicate_records([
            {"doi": "10.1/a", "title": "Study", "editorial_status": "selected-for-synthesis",
             "editorial_notes": "Keep this note"},
            {"doi": "10.1/a", "title": "Study", "editorial_status": "discovered"},
        ])
        self.assertEqual(result[0]["editorial_status"], "selected-for-synthesis")
        self.assertEqual(result[0]["editorial_notes"], "Keep this note")

    def test_oa_flag_does_not_infer_a_license(self):
        record = normalize_record({"title": "Study", "is_open_access": True})
        self.assertIsNone(record["access"]["license"])
        self.assertIsNone(record["access"]["license_verified"])

    def test_unverified_license_is_not_retained(self):
        record = normalize_record({
            "license": "CC BY 4.0",
            "license_url": "https://creativecommons.org/licenses/by/4.0/",
            "license_verified": False,
            "is_open_access": True,
        })
        self.assertIsNone(record["access"]["license"])
        self.assertIsNone(record["access"]["license_url"])
        self.assertIsNone(record["access"]["license_verified"])
        self.assertTrue(record["access"]["is_open_access"])

    def test_string_author_and_topic_fields_remain_atomic(self):
        result = deduplicate_records([
            {"doi": "10.1/x", "authors": "Ana Silva", "topic_ids": "2e"},
            {"doi": "10.1/x", "authors": "Ana Silva", "topic_ids": "neurodiversity"},
        ])
        self.assertEqual(result[0]["authors"], ["Ana Silva"])
        self.assertEqual(result[0]["topic_ids"], ["2e", "neurodiversity"])

    def test_non_mapping_identifiers_are_ignored_safely(self):
        record = normalize_record({"title": "Study", "identifiers": "not-a-map"})
        self.assertEqual(record["identifiers"], {})

    def test_conflicting_verified_licenses_are_recorded(self):
        result = deduplicate_records([
            {"doi": "10.1/x", "access": {"license": "CC BY 4.0",
             "license_url": "https://example.org/a", "license_verified": True}},
            {"doi": "10.1/x", "access": {"license": "CC BY-NC 4.0",
             "license_url": "https://example.org/b", "license_verified": True}},
        ])
        conflicts = result[0].get("metadata_conflicts", [])
        self.assertTrue(any(item["field"] == "access.license" for item in conflicts))

    def test_license_fields_are_only_carried_when_supplied(self):
        record = normalize_record({
            "license": "CC BY 4.0",
            "license_url": "https://creativecommons.org/licenses/by/4.0/",
            "license_verified": True,
        })
        self.assertEqual(record["access"]["license"], "CC BY 4.0")
        self.assertTrue(record["access"]["license_verified"])


if __name__ == "__main__":
    unittest.main()
