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

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config" / "research-topics.json"
INBOX_PATH = ROOT / "data" / "discovery" / "inbox.json"
API = "https://api.openalex.org/works"

def get_json(url: str) -> dict:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "2ex-lab-literature-discovery/1.0 (https://github.com/2exlab/2ex-lab)",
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

    added = 0
    for topic in config["topics"]:
        params = {
            "search": topic["query"],
            "filter": f"from_publication_date:{since},to_publication_date:{date.today().isoformat()},is_retracted:false",
            "sort": "publication_date:desc",
            "per-page": str(limit),
            "select": "id,doi,title,publication_date,type,authorships,primary_location,best_oa_location,open_access,cited_by_count,is_retracted"
        }
        url = API + "?" + urllib.parse.urlencode(params)
        payload = get_json(url)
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

    # DOI and OpenAlex ID are aliases for the same work; emit each object once.
    unique_records = {id(record): record for record in by_key.values()}
    records = sorted(
        unique_records.values(),
        key=lambda item: (item.get("publication_date") or "", item.get("title") or ""),
        reverse=True
    )
    output = {
        "schema_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source": "OpenAlex API",
        "lookback_days": lookback,
        "records_total": len(records),
        "records_added_this_run": added,
        "editorial_notice": "Discovery metadata only. Records are not peer-reviewed by 2ex-lab and must not be treated as endorsed or published content.",
        "records": records
    }
    INBOX_PATH.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Discovery complete: {added} new records; {len(records)} total in inbox.")

if __name__ == "__main__":
    main()
