"""Conservative normalization and deduplication for scientific metadata.

This module handles bibliographic metadata only. It deliberately strips abstract
and full-text fields before records can be persisted or passed downstream.
"""
from __future__ import annotations

from copy import deepcopy
import json
import re
import unicodedata
from typing import Any

SCHEMA_VERSION = 1
PROTECTED_KEYS = {
    "abstract", "abstracts", "abstracttext", "abstractinvertedindex", "summary",
    "fulltext", "fulltextcontent", "fulltextbody", "fulltextxml", "fulltexturlcontent", "articlebody",
    "bodytext", "rawtext", "textcontent", "plaintext",
}
IDENTIFIER_KEYS = ("doi", "pmid", "pmcid", "openalex_id")


def _key_name(value: object) -> str:
    return re.sub(r"[^a-z0-9]", "", str(value).casefold())


def _as_list(value: Any) -> list:
    if value is None:
        return []
    return value if isinstance(value, list) else [value]


def strip_protected_content(value: Any) -> Any:
    """Return a deep copy with abstract/full-text payload fields removed."""
    if isinstance(value, dict):
        return {
            key: strip_protected_content(item)
            for key, item in value.items()
            if _key_name(key) not in PROTECTED_KEYS
        }
    if isinstance(value, (list, tuple)):
        return [strip_protected_content(item) for item in value]
    return deepcopy(value)


def contains_protected_content(value: Any) -> bool:
    if isinstance(value, dict):
        return any(
            _key_name(key) in PROTECTED_KEYS or contains_protected_content(item)
            for key, item in value.items()
        )
    if isinstance(value, (list, tuple)):
        return any(contains_protected_content(item) for item in value)
    return False


def normalize_doi(value: object) -> str | None:
    if not value:
        return None
    doi = str(value).strip()
    doi = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", doi, flags=re.I)
    doi = doi.strip().rstrip(".,;")
    return doi.casefold() or None


def normalize_pmid(value: object) -> str | None:
    if value is None or str(value).strip() == "":
        return None
    return re.sub(r"^pmid:\s*", "", str(value).strip(), flags=re.I)


def normalize_pmcid(value: object) -> str | None:
    if value is None or str(value).strip() == "":
        return None
    value = re.sub(r"^pmcid:\s*", "", str(value).strip(), flags=re.I)
    return value.upper()


def normalize_openalex_id(value: object) -> str | None:
    if not value:
        return None
    value = str(value).strip().rstrip("/")
    return value or None


def normalize_title(value: object) -> str:
    if not value:
        return ""
    value = unicodedata.normalize("NFKD", str(value).casefold())
    value = "".join(char for char in value if not unicodedata.combining(char))
    return " ".join(re.findall(r"[a-z0-9]+", value))


def _year(record: dict) -> str | None:
    value = record.get("publication_date") or record.get("year")
    if not value:
        return None
    match = re.match(r"^(\d{4})", str(value).strip())
    return match.group(1) if match else None


def _authors(record: dict) -> set[str]:
    return {normalize_title(item) for item in _as_list(record.get("authors")) if normalize_title(item)}


def normalize_record(record: dict) -> dict:
    """Normalize known bibliographic fields while preserving safe editorial data."""
    if not isinstance(record, dict):
        raise TypeError("A scientific record must be a dictionary.")
    clean = strip_protected_content(record)
    raw_identifiers = clean.get("identifiers")
    raw_identifiers = raw_identifiers if isinstance(raw_identifiers, dict) else {}
    identifiers = {
        "doi": normalize_doi(clean.get("doi") or raw_identifiers.get("doi")),
        "pmid": normalize_pmid(clean.get("pmid") or raw_identifiers.get("pmid")),
        "pmcid": normalize_pmcid(clean.get("pmcid") or raw_identifiers.get("pmcid")),
        "openalex_id": normalize_openalex_id(
            clean.get("openalex_id") or raw_identifiers.get("openalex_id")
        ),
    }
    clean.update({key: value for key, value in identifiers.items() if value})
    clean["identifiers"] = {key: value for key, value in identifiers.items() if value}
    clean["schema_version"] = SCHEMA_VERSION

    sources = _as_list(clean.get("source_databases"))
    sources.extend(_as_list(clean.get("source_database")))
    clean["source_databases"] = sorted({str(source) for source in sources if source})

    for key in ("authors", "topic_ids"):
        if key in clean:
            clean[key] = _as_list(clean[key])

    provenance = clean.get("provenance") or []
    clean["provenance"] = deepcopy(_as_list(provenance))

    # An asserted license is retained only when its verification is explicit.
    access = clean.get("access") if isinstance(clean.get("access"), dict) else {}
    verified = clean.get("license_verified")
    if verified is None:
        verified = access.get("license_verified")
    license_value = clean.get("license") or access.get("license")
    license_url = clean.get("license_url") or access.get("license_url")
    clean["access"] = {
        "is_open_access": clean.get("is_open_access", access.get("is_open_access")),
        "license": license_value if verified is True else None,
        "license_url": license_url if verified is True else None,
        "license_verified": verified if verified is True else None,
    }
    return clean


def _identifiers(record: dict) -> dict[str, str]:
    ids = record.get("identifiers")
    ids = ids if isinstance(ids, dict) else {}
    return {key: value for key in IDENTIFIER_KEYS if (value := ids.get(key) or record.get(key))}


def _same_work(left: dict, right: dict) -> bool:
    left_ids, right_ids = _identifiers(left), _identifiers(right)
    for key in IDENTIFIER_KEYS:
        if left_ids.get(key) and left_ids.get(key) == right_ids.get(key):
            return True

    # Title/year is only a cautious fallback: require author overlap and reject
    # records that carry conflicting values for the same identifier type.
    for key in IDENTIFIER_KEYS:
        if left_ids.get(key) and right_ids.get(key) and left_ids[key] != right_ids[key]:
            return False
    if not left.get("title") or not right.get("title"):
        return False
    if normalize_title(left["title"]) != normalize_title(right["title"]):
        return False
    if not _year(left) or _year(left) != _year(right):
        return False
    return bool(_authors(left) & _authors(right))


def _merge_records(existing: dict, incoming: dict) -> dict:
    merged = deepcopy(existing)
    conflicts = list(merged.get("metadata_conflicts") or [])
    for key, value in incoming.items():
        if key in {"metadata_conflicts", "identifiers", "source_databases", "provenance", "authors", "topic_ids"}:
            continue
        if merged.get(key) in (None, "", []):
            merged[key] = deepcopy(value)
        elif value not in (None, "", [], merged.get(key)) and key in {
            "title", "publication_date", "venue", "type", "landing_page_url"
        }:
            conflict = {"field": key, "values": [merged[key], value]}
            if conflict not in conflicts:
                conflicts.append(conflict)

    ids = _identifiers(merged)
    ids.update({key: value for key, value in _identifiers(incoming).items() if not ids.get(key)})
    merged["identifiers"] = ids
    merged.update({key: value for key, value in ids.items() if value})

    for key in ("authors", "topic_ids", "source_databases"):
        values = _as_list(merged.get(key)) + _as_list(incoming.get(key))
        if key == "source_databases":
            merged[key] = sorted({str(value) for value in values if value})
        else:
            merged[key] = list(dict.fromkeys(value for value in values if value))

    provenance = _as_list(merged.get("provenance")) + _as_list(incoming.get("provenance"))
    seen_provenance = set()
    merged["provenance"] = []
    for item in provenance:
        marker = json.dumps(item, ensure_ascii=False, sort_keys=True, default=str)
        if marker not in seen_provenance:
            seen_provenance.add(marker)
            merged["provenance"].append(item)

    old_access = merged.get("access") if isinstance(merged.get("access"), dict) else {}
    new_access = incoming.get("access") if isinstance(incoming.get("access"), dict) else {}
    old_license = old_access.get("license")
    new_license = new_access.get("license")
    if old_license and new_license and old_license != new_license:
        conflict = {"field": "access.license", "values": [old_license, new_license]}
        if conflict not in conflicts:
            conflicts.append(conflict)
    elif not old_license and new_license and new_access.get("license_verified") is True:
        merged["access"] = deepcopy(new_access)

    # Preserve a human editorial decision over automated discovery state.
    old_status = existing.get("editorial_status")
    new_status = incoming.get("editorial_status")
    if old_status and old_status != "discovered":
        merged["editorial_status"] = old_status
    elif old_status or new_status:
        merged["editorial_status"] = old_status or new_status

    if conflicts:
        merged["metadata_conflicts"] = conflicts
    merged["schema_version"] = SCHEMA_VERSION
    return merged


def deduplicate_records(records: list[dict]) -> list[dict]:
    """Normalize and conservatively merge records, preserving first-seen order."""
    result: list[dict] = []
    for raw in records:
        candidate = normalize_record(raw)
        match_index = next(
            (index for index, current in enumerate(result) if _same_work(current, candidate)),
            None,
        )
        if match_index is None:
            result.append(candidate)
        else:
            result[match_index] = _merge_records(result[match_index], candidate)
    return result
