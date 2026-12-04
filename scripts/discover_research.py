#!/usr/bin/env python3
"""Collect recent scholarly records from OpenAlex into a review-only inbox."""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, timedelta, datetime, timezone
from pathlib import Path

try:
    from scripts.research_adapters import discover_europe_pmc, discover_pubmed
    from scripts.research_records import deduplicate_records
except ModuleNotFoundError:  # Direct execution via the existing GitHub Actions command.
    from research_adapters import discover_europe_pmc, discover_pubmed
    from research_records import deduplicate_records

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config" / "research-topics.json"
INBOX_PATH = ROOT / "data" / "discovery" / "inbox.json"
API = "https://api.openalex.org/works"

def get_json(url: str) -> dict:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "2ex-lab-literature-discovery/1.0 (https://github.com/2exlab/2exlab.github.io)",
            "Accept": "application/json"
        }
    )
    attempts = 6
    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(request, timeout=45) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            retryable = error.code in (408, 425, 429, 500, 502, 503, 504)
            if not retryable or attempt == attempts - 1:
                raise
            retry_after = error.headers.get("Retry-After")
            try:
                delay = min(60, int(retry_after)) if retry_after else min(30, 2 ** attempt)
            except ValueError:
                delay = min(30, 2 ** attempt)
            print(f"OpenAlex returned HTTP {error.code}; retrying in {delay}s.")
            time.sleep(delay)
        except (urllib.error.URLError, TimeoutError) as error:
            if attempt == attempts - 1:
                raise
            delay = min(30, 2 ** attempt)
            print(f"OpenAlex connection issue ({error}); retrying in {delay}s.")
            time.sleep(delay)
    raise RuntimeError("OpenAlex request failed after retries")
def clean_doi(value: str | None) -> str | None:
    if not value:
        return None
    value = value.strip()
    for prefix in ("https://doi.org/", "http://doi.org/", "doi:"):
        if value.lower().startswith(prefix):
            value = value[len(prefix):]
            break
    return value.lower() or None

def normalize(work: dict, topic: dict) -> dict:
    authors = []
    for authorship in work.get("authorships") or []:
        author = (authorship.get("author") or {}).get("display_name")
        if author and author not in authors:
            authors.append(author)
    location = work.get("best_oa_location") or work.get("primary_location") or {}
    source = location.get("source") or {}
    doi = clean_doi(work.get("doi"))
    return {
        "openalex_id": work.get("id"),
        "doi": doi,
        "title": (work.get("title") or "").strip(),
        "publication_date": work.get("publication_date"),
        "type": work.get("type"),
        "authors": authors,
        "venue": source.get("display_name"),
        "landing_page_url": location.get("landing_page_url"),
        "doi_url": ("https://doi.org/" + doi) if doi else None,
        "is_open_access": (work.get("open_access") or {}).get("is_oa"),
        "cited_by_count": work.get("cited_by_count", 0),
        "is_retracted": work.get("is_retracted", False),
        "topic_id": topic["id"],
        "topic_label": topic["label"],
        "discovered_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "editorial_status": "discovered",
        "source_database": "OpenAlex"
    }

def crossref_date(item: dict) -> str | None:
    for field in ("published-online", "published-print", "published", "created"):
        parts = ((item.get(field) or {}).get("date-parts") or [])
        if parts and parts[0]:
            values = parts[0]
            year = int(values[0])
            month = int(values[1]) if len(values) > 1 else 1
            day = int(values[2]) if len(values) > 2 else 1
            return date(year, month, day).isoformat()
    return None

def normalize_crossref(item: dict, topic: dict) -> dict | None:
    doi = clean_doi(item.get("DOI"))
    title_values = item.get("title") or []
    title = (title_values[0] if title_values else "").strip()
    if not doi or not title:
        return None
    authors = []
    for author in item.get("author") or []:
        name = " ".join(part for part in (author.get("given"), author.get("family")) if part)
        if name and name not in authors:
            authors.append(name)
    container = item.get("container-title") or []
    return {
        "openalex_id": None,
        "doi": doi,
        "title": title,
        "publication_date": crossref_date(item),
        "type": item.get("type"),
        "authors": authors,
        "venue": container[0] if container else None,
        "landing_page_url": item.get("URL") or ("https://doi.org/" + doi),
        "doi_url": "https://doi.org/" + doi,
        "is_open_access": None,
        "cited_by_count": item.get("is-referenced-by-count", 0),
        "is_retracted": None,
        "topic_id": topic["id"],
        "topic_label": topic["label"],
        "discovered_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "editorial_status": "discovered",
        "source_database": "Crossref",
        "source_databases": ["Crossref"]
    }

def discover_crossref(topic: dict, since: str, today: str, limit: int) -> list[dict]:
    params = {
        "query.bibliographic": topic["query"],
        "filter": f"from-pub-date:{since},until-pub-date:{today}",
        "sort": "published",
        "order": "desc",
        "rows": str(limit),
        "select": "DOI,title,author,published,published-online,published-print,created,type,container-title,URL,is-referenced-by-count"
    }
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode(params)
    payload = get_json(url)
    return [
        record for item in (payload.get("message") or {}).get("items", [])
        if (record := normalize_crossref(item, topic)) is not None
    ]

def additional_providers_enabled(config: dict) -> bool:
    """Require an explicit boolean opt-in before external providers are activated."""
    return config.get("additional_providers_enabled") is True


def main() -> None:
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    lookback = int(config.get("lookback_days", 30))
    since = (date.today() - timedelta(days=lookback)).isoformat()
    limit = int(config.get("max_results_per_topic", 12))
    INBOX_PATH.parent.mkdir(parents=True, exist_ok=True)

    allowed_topic_ids = {topic["id"] for topic in config["topics"]}

    if INBOX_PATH.exists():
        existing_data = json.loads(INBOX_PATH.read_text(encoding="utf-8"))
        existing = existing_data.get("records", [])
    else:
        existing = []

    by_key = {}
    today = date.today().isoformat()
    for record in existing:
        # Keep only records associated with the current editorial scope.
        record_topics = set(record.get("topic_ids") or [])
        if record.get("topic_id"):
            record_topics.add(record["topic_id"])
        if not record_topics.intersection(allowed_topic_ids):
            continue
        # Exclude records with future publication dates; index metadata can be corrected later.
        if record.get("publication_date") and record["publication_date"] > today:
            continue
        for key in (record.get("doi"), record.get("openalex_id")):
            if key:
                by_key[key] = record

    existing_unique_count = len({id(record) for record in by_key.values()})
    added = 0
    openalex_errors = []
    pubmed_errors = []
    europe_pmc_errors = []
    pubmed_candidates = []
    europe_pmc_candidates = []
    pubmed_successful_queries = 0
    europe_pmc_successful_queries = 0
    for topic in config["topics"]:
        params = {
            "search": topic["query"],
            "filter": f"from_publication_date:{since},to_publication_date:{date.today().isoformat()},is_retracted:false",
            "sort": "publication_date:desc",
            "per-page": str(limit),
            "select": "id,doi,title,publication_date,type,authorships,primary_location,best_oa_location,open_access,cited_by_count,is_retracted"
        }
        url = API + "?" + urllib.parse.urlencode(params)
        try:
            payload = get_json(url)
        except Exception as error:
            # Isolate failures per topic so one bad response does not discard the whole run.
            openalex_errors.append(f"OpenAlex {topic['id']}: {error}")
            print(f"OpenAlex lookup failed for {topic['id']}: {error}")
            continue
        for work in payload.get("results", []):
            record = normalize(work, topic)
            # Defensive validation in addition to the API date filter.
            if record.get("publication_date") and record["publication_date"] > today:
                continue
            key = record.get("doi") or record.get("openalex_id")
            if not key or not record["title"]:
                continue
            existing_record = by_key.get(record.get("doi")) or by_key.get(record.get("openalex_id"))
            if existing_record:
                # Index both identifiers and preserve editorial decisions/provenance.
                topic_ids = set(existing_record.get("topic_ids") or [])
                if existing_record.get("topic_id"):
                    topic_ids.add(existing_record["topic_id"])
                topic_ids.add(topic["id"])
                existing_record["topic_ids"] = sorted(topic_ids)
                if record.get("doi"):
                    by_key[record["doi"]] = existing_record
                if record.get("openalex_id"):
                    by_key[record["openalex_id"]] = existing_record
                continue
            record["topic_ids"] = [topic["id"]]
            if record.get("doi"):
                by_key[record["doi"]] = record
            if record.get("openalex_id"):
                by_key[record["openalex_id"]] = record
            added += 1
        time.sleep(0.15)

    enable_additional_providers = additional_providers_enabled(config)
    if enable_additional_providers:
        # PubMed and Europe PMC are complementary metadata discovery sources.
        # Their adapters request only bibliographic summaries and normalize before storage.
        for topic in config["topics"]:
            try:
                found = discover_pubmed(topic, since, today, limit)
                pubmed_successful_queries += 1
                pubmed_candidates.extend(found)
                for record in found:
                    for key in (record.get("doi"), record.get("pmid"), record.get("pmcid"), record.get("openalex_id")):
                        if key and key not in by_key:
                            by_key[key] = record
            except Exception as error:
                pubmed_errors.append(f"PubMed {topic['id']}: {error}")
                print(f"PubMed lookup failed for {topic['id']}: {error}")
            # NCBI's public limit is three requests per second without an API key.
            time.sleep(0.34)
    
        for topic in config["topics"]:
            try:
                found = discover_europe_pmc(topic, since, today, limit)
                europe_pmc_successful_queries += 1
                europe_pmc_candidates.extend(found)
                for record in found:
                    for key in (record.get("doi"), record.get("pmid"), record.get("pmcid"), record.get("openalex_id")):
                        if key and key not in by_key:
                            by_key[key] = record
            except Exception as error:
                europe_pmc_errors.append(f"Europe PMC {topic['id']}: {error}")
                print(f"Europe PMC lookup failed for {topic['id']}: {error}")
            finally:
                time.sleep(0.25)
    
    else:
        print("PubMed and Europe PMC are installed but remain disabled pending a live smoke test.")

    if (
        len(openalex_errors) == len(config["topics"])
        and (
            not enable_additional_providers
            or (pubmed_successful_queries == 0 and europe_pmc_successful_queries == 0)
        )
    ):
        raise SystemExit("All enabled discovery providers failed; inbox left unchanged.")

    crossref_matched_dois: set[str] = set()
    crossref_unmatched_ignored = 0
    crossref_errors = []
    for topic in config["topics"]:
        try:
            crossref_records = discover_crossref(topic, since, today, limit)
        except Exception as error:
            crossref_errors.append(f"{topic['id']}: {error}")
            print(f"Crossref lookup failed for {topic['id']}: {error}")
            continue
        for record in crossref_records:
            if record.get("publication_date") and record["publication_date"] > today:
                continue
            # Crossref's broad bibliographic search can return weak topical matches.
            # Use it to corroborate and enrich OpenAlex candidates, never to add
            # unverified Crossref-only records to the editorial inbox.
            existing_record = by_key.get(record["doi"])
            if not existing_record:
                crossref_unmatched_ignored += 1
                continue

            sources = set(existing_record.get("source_databases") or [existing_record.get("source_database", "OpenAlex")])
            sources.add("Crossref")
            existing_record["source_databases"] = sorted(sources)

            topic_ids = set(existing_record.get("topic_ids") or [])
            if existing_record.get("topic_id"):
                topic_ids.add(existing_record["topic_id"])
            topic_ids.add(topic["id"])
            existing_record["topic_ids"] = sorted(topic_ids)

            # Fill gaps only; OpenAlex remains the primary discovery record.
            for field in ("authors", "publication_date", "venue", "landing_page_url", "type"):
                if not existing_record.get(field) and record.get(field):
                    existing_record[field] = record[field]
            crossref_matched_dois.add(record["doi"])
        time.sleep(0.2)

    # Collapse aliases and cross-provider matches while preserving editorial state.
    unique_records = {id(record): record for record in [*by_key.values(), *pubmed_candidates, *europe_pmc_candidates]}
    records = sorted(
        deduplicate_records(list(unique_records.values())),
        key=lambda item: (item.get("publication_date") or "", item.get("title") or ""),
        reverse=True
    )
    source_description = "OpenAlex discovery with Crossref DOI enrichment"
    if enable_additional_providers:
        source_description = "OpenAlex discovery, Crossref enrichment, PubMed and Europe PMC metadata"

    output = {
        "schema_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source": source_description,
        "lookback_days": lookback,
        "records_total": len(records),
        "records_added_this_run": max(0, len(records) - existing_unique_count),
        "records_added_openalex": added,
        "records_returned_pubmed": len(pubmed_candidates),
        "records_returned_europe_pmc": len(europe_pmc_candidates),
        "records_added_crossref": 0,
        "records_enriched_crossref": len(crossref_matched_dois),
        "crossref_unmatched_ignored": crossref_unmatched_ignored,
        "source_warnings": openalex_errors + pubmed_errors + europe_pmc_errors + crossref_errors,
        "editorial_notice": "Discovery metadata only. Records are not peer-reviewed by 2ex-lab and must not be treated as endorsed or published content.",
        "records": records
    }
    INBOX_PATH.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Discovery complete: {added} OpenAlex records; Crossref enriched {len(crossref_matched_dois)} matches and ignored {crossref_unmatched_ignored} unmatched results; {len(records)} total in inbox.")

if __name__ == "__main__":
    main()
