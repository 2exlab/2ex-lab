#!/usr/bin/env python3
"""Safely add 2ex-lab authored material to Gemini Notebook via the official API.

No third-party abstracts or full text are ingested. Original research links remain
citations in the authored Markdown manifest. The API is used only for source intake;
Video Overview generation remains a human UI step during the current preview.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API_ROOT = "https://notebook.googleapis.com/v1"
MAX_MARKDOWN_BYTES = 1_000_000


def source_payload(display_name: str, markdown: str) -> dict:
    content = markdown.encode("utf-8")
    if len(content) > MAX_MARKDOWN_BYTES:
        raise ValueError(f"Markdown source exceeds {MAX_MARKDOWN_BYTES} bytes.")
    if not markdown.strip():
        raise ValueError("Markdown source is empty.")
    return {
        "display_name": display_name,
        "mime_type": "text/markdown",
        "text_content": {"content": markdown},
    }


def api_request(method: str, path: str, token: str, project_id: str, payload: dict | None = None) -> dict:
    url = API_ROOT + path
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None
    headers = {
        "Authorization": f"Bearer {token}",
        "x-goog-user-project": project_id,
        "Content-Type": "application/json",
    }
    request = Request(url, data=body, headers=headers, method=method)
    try:
        with urlopen(request, timeout=30) as response:
            raw = response.read().decode("utf-8")
            return json.loads(raw) if raw else {}
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Gemini Notebook API returned HTTP {exc.code}: {detail}") from exc
    except URLError as exc:
        raise RuntimeError(f"Could not reach Gemini Notebook API: {exc.reason}") from exc


def resolve_token() -> str:
    token = os.environ.get("NOTEBOOKLM_ACCESS_TOKEN", "").strip()
    if token:
        return token
    try:
        result = subprocess.run(
            ["gcloud", "auth", "application-default", "print-access-token"],
            check=True, capture_output=True, text=True,
        )
    except (FileNotFoundError, subprocess.CalledProcessError) as exc:
        raise RuntimeError(
            "Set NOTEBOOKLM_ACCESS_TOKEN or configure gcloud Application Default Credentials "
            "with the https://www.googleapis.com/auth/notebook scope."
        ) from exc
    token = result.stdout.strip()
    if not token:
        raise RuntimeError("gcloud returned an empty OAuth access token.")
    return token


def list_sources(notebook: str, token: str, project_id: str) -> list[dict]:
    sources: list[dict] = []
    page_token = None
    while True:
        query = {"pageSize": 100}
        if page_token:
            query["pageToken"] = page_token
        data = api_request("GET", f"/{notebook}/sources?{urlencode(query)}", token, project_id)
        sources.extend(data.get("sources", []))
        page_token = data.get("nextPageToken")
        if not page_token:
            return sources


def wait_for_source(name: str, token: str, project_id: str, timeout_seconds: int = 120) -> dict:
    deadline = time.monotonic() + timeout_seconds
    delay = 2.0
    while time.monotonic() < deadline:
        source = api_request("GET", f"/{name}", token, project_id)
        state = source.get("state")
        if state in ("ACTIVE", "FAILED"):
            if state == "FAILED":
                raise RuntimeError(f"Notebook source failed: {source.get('error')}")
            return source
        time.sleep(delay)
        delay = min(delay * 1.5, 10.0)
    raise TimeoutError(f"Notebook source did not finish processing within {timeout_seconds}s: {name}")


def add_source(notebook: str, display_name: str, token: str, project_id: str,
               existing: list[dict], payload: dict) -> dict | None:
    if any(item.get("displayName") == display_name for item in existing):
        print(f"Already present; skipped: {display_name}")
        return None
    body = dict(payload)
    body["display_name"] = display_name
    created = api_request("POST", f"/{notebook}/sources", token, project_id, body)
    name = created.get("name")
    if not name:
        raise RuntimeError(f"API did not return a source name: {created}")
    print(f"Source submitted: {display_name}")
    active = wait_for_source(name, token, project_id)
    print(f"Source ready: {active.get('displayName', display_name)} ({active.get('state')})")
    return active


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path,
                        help="Authored Markdown package; do not pass third-party article full text.")
    parser.add_argument("--notebook", default=os.environ.get("NOTEBOOKLM_NOTEBOOK"),
                        help="Existing resource name, e.g. notebooks/UUID.")
    parser.add_argument("--create-notebook", action="store_true",
                        help="Create a new notebook instead of using --notebook.")
    parser.add_argument("--notebook-title", default="2ex-lab | Episódio 01 | Lesecq et al. (2026)")
    parser.add_argument("--article-url", default="https://2exlab.github.io/pesquisas/altas-habilidades-dificuldades-aprendizagem-2e/",
                        help="Optional 2ex-lab authored article URL; never pass third-party publisher URLs here.")
    parser.add_argument("--apply", action="store_true",
                        help="Actually call the API. Without this flag, only prints a dry-run plan.")
    args = parser.parse_args()

    markdown = args.manifest.read_text(encoding="utf-8")
    payload = source_payload("2ex-lab | Lesecq 2026 | pacote editorial v1", markdown)
    if args.article_url and not args.article_url.startswith("https://2exlab.github.io/"):
        parser.error("--article-url must point to a public 2ex-lab article.")
    print(f"Manifest: {args.manifest} ({len(markdown.encode('utf-8'))} bytes)")
    print("Planned sources: 2ex-lab authored Markdown package" +
          ("; 2ex-lab article URL" if args.article_url else ""))
    print("Third-party article URLs will remain citations only; no abstracts/full text are ingested.")
    if not args.apply:
        print("Dry run only. Add --apply after completing the one-time OAuth setup.")
        return 0

    project_id = os.environ.get("NOTEBOOKLM_PROJECT_ID", "").strip()
    if not project_id:
        parser.error("Set NOTEBOOKLM_PROJECT_ID to the Google Cloud quota project.")
    if args.create_notebook and args.notebook:
        parser.error("Use either --create-notebook or --notebook, not both.")
    if not args.create_notebook and not args.notebook:
        parser.error("Provide --notebook notebooks/UUID or --create-notebook.")

    token = resolve_token()
    notebook = args.notebook
    if args.create_notebook:
        created = api_request("POST", "/notebooks", token, project_id,
                              {"display_name": args.notebook_title})
        notebook = created.get("name")
        if not notebook:
            raise RuntimeError(f"API did not return a notebook name: {created}")
        print(f"Created notebook: {notebook}")

    existing = list_sources(notebook, token, project_id)
    add_source(notebook, "2ex-lab | Lesecq 2026 | pacote editorial v1",
               token, project_id, existing, payload)
    if args.article_url:
        article_payload = {"web_content": {"url": args.article_url}}
        add_source(notebook, "2ex-lab | Lesecq 2026 | artigo do site",
                   token, project_id, existing, article_payload)
    print(f"Notebook resource: {notebook}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (RuntimeError, TimeoutError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
