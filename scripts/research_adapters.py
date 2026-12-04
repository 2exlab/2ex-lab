"""Metadata-only adapters for PubMed and Europe PMC.

Never request or persist abstracts or full text. Europe PMC is queried with
resultType=lite; PubMed uses ESearch + ESummary and never EFetch.
"""
from __future__ import annotations

import json
from copy import deepcopy
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

try:
    from scripts.research_records import normalize_record
except ModuleNotFoundError:  # Direct execution via `python scripts/discover_research.py`.
    from research_records import normalize_record

NCBI_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
EUROPE_PMC_SEARCH = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
NCBI_TOOL = "2exlab"
NCBI_EMAIL = "2exlab.br@gmail.com"
USER_AGENT = "2ex-lab-literature-discovery/1.0 (https://github.com/2exlab/2exlab.github.io)"
RETRYABLE_STATUS = {408, 425, 429, 500, 502, 503, 504}
_RESPONSE_CACHE: dict[str, dict] = {}


def _get_json(url: str, timeout: int = 30, attempts: int = 3) -> dict:
    """Fetch JSON with bounded retries and a per-run URL cache."""
    if url in _RESPONSE_CACHE:
        return deepcopy(_RESPONSE_CACHE[url])
    request = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
    )
    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                payload = json.load(response)
                if not isinstance(payload, dict):
                    raise ValueError("Provider returned a non-object JSON response.")
                _RESPONSE_CACHE[url] = deepcopy(payload)
                return payload
        except urllib.error.HTTPError as error:
            if error.code not in RETRYABLE_STATUS or attempt == attempts - 1:
                raise
            retry_after = error.headers.get("Retry-After")
            delay = min(30, 2 ** attempt)
            if retry_after:
                try:
                    delay = min(30, max(0, int(retry_after)))
                except ValueError:
                    try:
                        delay = min(30, max(0, int((parsedate_to_datetime(retry_after) - datetime.now(timezone.utc)).total_seconds())))
                    except (TypeError, ValueError, OverflowError):
                        pass
            time.sleep(delay)
        except (urllib.error.URLError, TimeoutError):
            if attempt == attempts - 1:
                raise
            time.sleep(min(30, 2 ** attempt))
    raise RuntimeError("Scientific metadata request failed after retries.")


def _text(value: object) -> str | None:
    if value is None:
        return None
    result = " ".join(str(value).split()).strip()
    return result or None


def _topic_fields(topic: dict) -> dict:
    return {
        "topic_id": topic["id"],
        "topic_ids": [topic["id"]],
        "topic_label": topic["label"],
        "editorial_status": "discovered",
    }


def _provenance(source: str, query: str, url: str, retrieved_at: str) -> list[dict]:
    return [{
        "source": source,
        "query": query,
        "source_url": url,
        "retrieved_at": retrieved_at,
    }]


def _pubmed_query(topic: dict, since: str, today: str) -> str:
    return (
        f'({topic["query"]}) AND '
        f'("{since}"[Date - Publication] : "{today}"[Date - Publication])'
    )


def _pubmed_date(value: object) -> str | None:
    """Convert common PubMed summary dates to sortable ISO year/month/day values."""
    raw = _text(value)
    if not raw:
        return None
    match = re.match(r"^(\d{4})(?:\s+([A-Za-z]{3}))?(?:\s+(\d{1,2}))?", raw)
    if not match:
        return raw
    year, month_name, day_value = match.groups()
    months = {
        "Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "Jun": 6,
        "Jul": 7, "Aug": 8, "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12,
    }
    if not month_name or month_name.title() not in months:
        return year
    month = months[month_name.title()]
    try:
        day = int(day_value) if day_value else 1
        return datetime(int(year), month, day, tzinfo=timezone.utc).date().isoformat()
    except ValueError:
        return f"{year}-{month:02d}-01"


def _pubmed_record(summary: dict, topic: dict, query: str, retrieved_at: str) -> dict | None:
    pmid = _text(summary.get("uid"))
    title = _text(summary.get("title"))
    if not pmid or not title:
        return None

    identifiers = summary.get("articleids") or []
    doi = None
    pmcid = None
    if isinstance(identifiers, list):
        for item in identifiers:
            if not isinstance(item, dict):
                continue
            kind = str(item.get("idtype") or "").casefold()
            value = _text(item.get("value"))
            if not value:
                continue
            if kind == "doi":
                doi = value
            elif kind in {"pmc", "pmcid"}:
                pmcid = value

    authors = [
        name for item in (summary.get("authors") or [])
        if isinstance(item, dict) and (name := _text(item.get("name")))
    ]
    retrieved_url = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
    record = {
        "doi": doi,
        "pmid": pmid,
        "pmcid": pmcid,
        "title": title,
        "authors": authors,
        "publication_date": _pubmed_date(summary.get("pubdate")),
        "type": summary.get("pubtype") or [],
        "venue": _text(summary.get("fulljournalname") or summary.get("source")),
        "landing_page_url": retrieved_url,
        "doi_url": f"https://doi.org/{doi}" if doi else None,
        "is_open_access": None,
        "source_database": "PubMed",
        "source_databases": ["PubMed"],
        "discovered_at": retrieved_at,
        "provenance": _provenance("PubMed", query, retrieved_url, retrieved_at),
        **_topic_fields(topic),
    }
    return normalize_record(record)


def discover_pubmed(topic: dict, since: str, today: str, limit: int) -> list[dict]:
    """Search PubMed and retrieve metadata summaries in one bounded batch."""
    query = _pubmed_query(topic, since, today)
    params = {
        "db": "pubmed",
        "term": query,
        "retmax": str(max(1, min(int(limit), 100))),
        "sort": "date",
        "retmode": "json",
        "tool": NCBI_TOOL,
        "email": NCBI_EMAIL,
    }
    search_url = NCBI_BASE + "/esearch.fcgi?" + urllib.parse.urlencode(params)
    search_payload = _get_json(search_url)
    result = search_payload.get("esearchresult")
    if not isinstance(result, dict) or "idlist" not in result:
        raise ValueError("PubMed ESearch returned an invalid response.")
    ids = result.get("idlist") or []
    if not isinstance(ids, list):
        raise ValueError("PubMed ESearch returned an invalid idlist.")
    ids = [str(value) for value in ids if value]
    if not ids:
        return []

    # NCBI recommends no more than three requests per second without an API key.
    time.sleep(0.34)
    summary_params = {
        "db": "pubmed",
        "id": ",".join(ids),
        "retmode": "json",
        "version": "2.0",
        "tool": NCBI_TOOL,
        "email": NCBI_EMAIL,
    }
    summary_url = NCBI_BASE + "/esummary.fcgi?" + urllib.parse.urlencode(summary_params)
    summary_payload = _get_json(summary_url)
    summary_result = summary_payload.get("result")
    if not isinstance(summary_result, dict) or not isinstance(summary_result.get("uids"), list):
        raise ValueError("PubMed ESummary returned an invalid response.")
    summaries = []
    retrieved_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for pmid in summary_result.get("uids") or ids:
        item = summary_result.get(str(pmid))
        if isinstance(item, dict):
            record = _pubmed_record(item, topic, query, retrieved_at)
            if record:
                summaries.append(record)
    return summaries


def _europe_pmc_query(topic: dict, since: str, today: str) -> str:
    return f'({topic["query"]}) AND FIRST_PDATE:[{since} TO {today}] sort_date:y'


def _europe_pmc_record(item: dict, topic: dict, query: str, retrieved_at: str) -> dict | None:
    title = _text(item.get("title"))
    identifier = _text(item.get("id"))
    source = _text(item.get("source")) or "MED"
    pmid = _text(item.get("pmid"))
    pmcid = _text(item.get("pmcid"))
    doi = _text(item.get("doi"))
    if not title or not (pmid or pmcid or doi or identifier):
        return None

    if source == "PMC" and identifier:
        landing_url = f"https://europepmc.org/article/PMC/{urllib.parse.quote(identifier, safe='')}"
    elif pmid:
        landing_url = f"https://europepmc.org/article/MED/{urllib.parse.quote(pmid, safe='')}"
    elif identifier:
        landing_url = f"https://europepmc.org/article/{urllib.parse.quote(source, safe='')}/{urllib.parse.quote(identifier, safe='')}"
    else:
        landing_url = "https://europepmc.org/"

    author_string = _text(item.get("authorString")) or ""
    authors = [part.strip() for part in author_string.split(",") if part.strip()]
    oa_value = str(item.get("isOpenAccess") or "").strip().upper()
    is_open_access = True if oa_value == "Y" else False if oa_value == "N" else None

    record = {
        "doi": doi,
        "pmid": pmid,
        "pmcid": pmcid,
        "title": title,
        "authors": authors,
        "publication_date": _text(item.get("firstPublicationDate") or item.get("pubYear")),
        "type": item.get("pubType") or [],
        "venue": _text(item.get("journalTitle")),
        "landing_page_url": landing_url,
        "doi_url": f"https://doi.org/{doi}" if doi else None,
        "is_open_access": is_open_access,
        "source_database": "Europe PMC",
        "source_databases": ["Europe PMC"],
        "discovered_at": retrieved_at,
        "provenance": _provenance("Europe PMC", query, landing_url, retrieved_at),
        **_topic_fields(topic),
    }
    # Whitelist mapped metadata only; never pass provider payload fields downstream.
    return normalize_record(record)


def discover_europe_pmc(topic: dict, since: str, today: str, limit: int) -> list[dict]:
    """Search Europe PMC using lite results only (never core/abstract payloads)."""
    query = _europe_pmc_query(topic, since, today)
    params = {
        "query": query,
        "format": "json",
        "resultType": "lite",
        "pageSize": str(max(1, min(int(limit), 100))),
    }
    url = EUROPE_PMC_SEARCH + "?" + urllib.parse.urlencode(params)
    payload = _get_json(url)
    result_list = payload.get("resultList")
    if not isinstance(result_list, dict) or "result" not in result_list:
        raise ValueError("Europe PMC returned an invalid response.")
    items = result_list.get("result") or []
    if not isinstance(items, list):
        raise ValueError("Europe PMC returned an invalid result list.")
    retrieved_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    records = []
    for item in items:
        if isinstance(item, dict):
            record = _europe_pmc_record(item, topic, query, retrieved_at)
            if record:
                records.append(record)
    return records
