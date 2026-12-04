"""Offline tests for metadata-only PubMed and Europe PMC adapters."""
import io
import unittest
from email.message import Message
from urllib.error import HTTPError
from unittest.mock import patch
from urllib.parse import parse_qs, urlparse

from scripts.research_adapters import _RESPONSE_CACHE, _get_json, discover_europe_pmc, discover_pubmed
from scripts.research_records import contains_protected_content, deduplicate_records
from scripts.discover_research import additional_providers_enabled


TOPIC = {
    "id": "dupla-excepcionalidade-2e",
    "label": "Dupla excepcionalidade (2e)",
    "query": "twice exceptional 2e gifted",
}


class ProviderActivationGateTests(unittest.TestCase):
    def test_additional_providers_require_explicit_boolean_true(self):
        self.assertFalse(additional_providers_enabled({}))
        self.assertFalse(additional_providers_enabled({"additional_providers_enabled": "true"}))
        self.assertFalse(additional_providers_enabled({"additional_providers_enabled": 1}))
        self.assertTrue(additional_providers_enabled({"additional_providers_enabled": True}))


class HttpCacheTests(unittest.TestCase):
    @patch("scripts.research_adapters.time.sleep")
    @patch("scripts.research_adapters.urllib.request.urlopen")
    def test_retryable_http_error_is_retried(self, urlopen, _sleep):
        _RESPONSE_CACHE.clear()
        headers = Message()
        headers["Retry-After"] = "0"
        error = HTTPError("https://example.org/metadata", 429, "rate limited", headers, io.BytesIO(b""))
        urlopen.side_effect = [error, io.BytesIO(b'{"count": 2}')]
        self.assertEqual(_get_json("https://example.org/retry"), {"count": 2})
        self.assertEqual(urlopen.call_count, 2)

    @patch("scripts.research_adapters.urllib.request.urlopen")
    def test_successful_json_response_is_cached_per_url(self, urlopen):
        _RESPONSE_CACHE.clear()
        urlopen.return_value = io.BytesIO(b'{"count": 1}')
        self.assertEqual(_get_json("https://example.org/metadata"), {"count": 1})
        self.assertEqual(_get_json("https://example.org/metadata"), {"count": 1})
        urlopen.assert_called_once()


class PubMedAdapterTests(unittest.TestCase):
    @patch("scripts.research_adapters.time.sleep")
    @patch("scripts.research_adapters._get_json")
    def test_searches_and_fetches_metadata_without_abstracts(self, get_json, _sleep):
        get_json.side_effect = [
            {"esearchresult": {"idlist": ["12345"]}},
            {"result": {
                "uids": ["12345"],
                "12345": {
                    "uid": "12345",
                    "title": "A metadata-only study",
                    "pubdate": "2025 Jan",
                    "fulljournalname": "Journal of Example Research",
                    "pubtype": ["Journal Article"],
                    "authors": [{"name": "Ana Silva"}],
                    "articleids": [
                        {"idtype": "doi", "value": "10.1234/example"},
                        {"idtype": "pmc", "value": "PMC9876"},
                    ],
                    "abstract": "must never persist",
                },
            }},
        ]

        records = discover_pubmed(TOPIC, "2025-01-01", "2025-12-31", 15)

        self.assertEqual(len(records), 1)
        record = records[0]
        self.assertEqual(record["pmid"], "12345")
        self.assertEqual(record["pmcid"], "PMC9876")
        self.assertEqual(record["doi"], "10.1234/example")
        self.assertEqual(record["source_database"], "PubMed")
        self.assertEqual(record["authors"], ["Ana Silva"])
        self.assertEqual(record["publication_date"], "2025-01-01")
        self.assertFalse(contains_protected_content(record))
        self.assertNotIn("abstract", record)
        search_params = parse_qs(urlparse(get_json.call_args_list[0].args[0]).query)
        self.assertEqual(search_params["tool"], ["2exlab"])
        self.assertEqual(search_params["email"], ["2exlab.br@gmail.com"])
        self.assertIn("Date - Publication", search_params["term"][0])
        summary_params = parse_qs(urlparse(get_json.call_args_list[1].args[0]).query)
        self.assertEqual(summary_params["version"], ["2.0"])
        self.assertEqual(summary_params["id"], ["12345"])

    @patch("scripts.research_adapters.time.sleep")
    @patch("scripts.research_adapters._get_json")
    def test_provider_error_is_visible_to_caller(self, get_json, _sleep):
        get_json.side_effect = RuntimeError("NCBI unavailable")
        with self.assertRaisesRegex(RuntimeError, "NCBI unavailable"):
            discover_pubmed(TOPIC, "2025-01-01", "2025-12-31", 15)

    @patch("scripts.research_adapters.time.sleep")
    @patch("scripts.research_adapters._get_json")
    def test_invalid_search_response_is_rejected(self, get_json, _sleep):
        get_json.return_value = {"unexpected": []}
        with self.assertRaisesRegex(ValueError, "invalid response"):
            discover_pubmed(TOPIC, "2025-01-01", "2025-12-31", 15)

    @patch("scripts.research_adapters.time.sleep")
    @patch("scripts.research_adapters._get_json")
    def test_empty_search_does_not_call_summary(self, get_json, _sleep):
        get_json.return_value = {"esearchresult": {"idlist": []}}
        self.assertEqual(discover_pubmed(TOPIC, "2025-01-01", "2025-12-31", 15), [])
        get_json.assert_called_once()


class EuropePmcAdapterTests(unittest.TestCase):
    @patch("scripts.research_adapters.time.sleep")
    @patch("scripts.research_adapters._get_json")
    def test_uses_lite_metadata_and_never_keeps_abstract_or_license(self, get_json, _sleep):
        get_json.return_value = {
            "resultList": {"result": [{
                "id": "12345",
                "source": "MED",
                "pmid": "12345",
                "pmcid": "PMC9876",
                "doi": "10.1234/example",
                "title": "A metadata-only study",
                "authorString": "Ana Silva, Bruno Souza",
                "firstPublicationDate": "2025-03-04",
                "journalTitle": "Journal of Example Research",
                "pubType": "research-article",
                "isOpenAccess": "Y",
                "abstractText": "must never persist",
                "license": "CC BY 4.0",
            }]},
        }

        records = discover_europe_pmc(TOPIC, "2025-01-01", "2025-12-31", 15)

        self.assertEqual(len(records), 1)
        record = records[0]
        self.assertEqual(record["source_database"], "Europe PMC")
        self.assertTrue(record["access"]["is_open_access"])
        self.assertIsNone(record["access"]["license"])
        self.assertNotIn("license", record)
        self.assertFalse(contains_protected_content(record))
        self.assertNotIn("abstractText", record)
        params = parse_qs(urlparse(get_json.call_args.args[0]).query)
        self.assertEqual(params["resultType"], ["lite"])
        self.assertEqual(params["format"], ["json"])
        self.assertEqual(params["pageSize"], ["15"])
        self.assertIn("FIRST_PDATE", params["query"][0])

    @patch("scripts.research_adapters.time.sleep")
    @patch("scripts.research_adapters._get_json")
    def test_empty_result_is_valid(self, get_json, _sleep):
        get_json.return_value = {"resultList": {"result": []}}
        self.assertEqual(discover_europe_pmc(TOPIC, "2025-01-01", "2025-12-31", 15), [])

    @patch("scripts.research_adapters.time.sleep")
    @patch("scripts.research_adapters._get_json")
    def test_invalid_response_is_rejected(self, get_json, _sleep):
        get_json.return_value = {"unexpected": []}
        with self.assertRaisesRegex(ValueError, "invalid response"):
            discover_europe_pmc(TOPIC, "2025-01-01", "2025-12-31", 15)

    @patch("scripts.research_adapters.time.sleep")
    @patch("scripts.research_adapters._get_json")
    def test_provider_error_is_visible_to_caller(self, get_json, _sleep):
        get_json.side_effect = RuntimeError("provider unavailable")
        with self.assertRaisesRegex(RuntimeError, "provider unavailable"):
            discover_europe_pmc(TOPIC, "2025-01-01", "2025-12-31", 15)


class CrossProviderDeduplicationTests(unittest.TestCase):
    def test_pubmed_and_europe_pmc_records_merge_by_shared_identifiers(self):
        records = deduplicate_records([
            {
                "pmid": "12345",
                "doi": "10.1234/example",
                "title": "A metadata-only study",
                "authors": ["Ana Silva"],
                "source_database": "PubMed",
                "source_databases": ["PubMed"],
            },
            {
                "pmid": "PMID:12345",
                "pmcid": "PMC9876",
                "doi": "https://doi.org/10.1234/EXAMPLE",
                "title": "A metadata-only study",
                "authors": ["Ana Silva", "Bruno Souza"],
                "source_database": "Europe PMC",
                "source_databases": ["Europe PMC"],
            },
        ])
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["pmcid"], "PMC9876")
        self.assertEqual(records[0]["source_databases"], ["Europe PMC", "PubMed"])


if __name__ == "__main__":
    unittest.main()
