"""One-shot live smoke test for the metadata-only research adapters.

Queries one small topic, stores nothing, and prints identifiers/counts only.
"""
from datetime import date, timedelta
import json
import time

try:
    from scripts.research_adapters import discover_europe_pmc, discover_pubmed
    from scripts.research_records import contains_protected_content, deduplicate_records
except ModuleNotFoundError:
    from research_adapters import discover_europe_pmc, discover_pubmed
    from research_records import contains_protected_content, deduplicate_records


def main() -> None:
    topic = {"id": "autismo", "label": "Autismo", "query": "autism"}
    today = date.today().isoformat()
    since = (date.today() - timedelta(days=365)).isoformat()

    pubmed = discover_pubmed(topic, since, today, 2)
    time.sleep(0.25)
    europe_pmc = discover_europe_pmc(topic, since, today, 2)

    all_records = pubmed + europe_pmc
    if any(contains_protected_content(record) for record in all_records):
        raise SystemExit("Protected abstract/full-text fields detected; refusing smoke-test success.")
    for record in all_records:
        access = record.get("access") or {}
        if access.get("license") and access.get("license_verified") is not True:
            raise SystemExit("Unverified license detected; refusing smoke-test success.")

    merged = deduplicate_records(all_records)
    print(json.dumps({
        "window": {"since": since, "today": today},
        "limit_per_provider": 2,
        "pubmed_records": len(pubmed),
        "europe_pmc_records": len(europe_pmc),
        "deduplicated_records": len(merged),
        "pubmed_identifiers": [
            {"pmid": item.get("pmid"), "doi": item.get("doi"), "pmcid": item.get("pmcid")}
            for item in pubmed
        ],
        "europe_pmc_identifiers": [
            {"pmid": item.get("pmid"), "doi": item.get("doi"), "pmcid": item.get("pmcid")}
            for item in europe_pmc
        ],
        "protected_content_detected": False,
        "unverified_license_retained": False,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
