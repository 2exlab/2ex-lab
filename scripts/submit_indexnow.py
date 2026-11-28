#!/usr/bin/env python3
"""Submit the deployed sitemap URLs to IndexNow after a successful deployment."""
from __future__ import annotations
import json
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

SITE = "https://2exlab.github.io"
KEY_FILE = Path("public/indexnow-key.txt")
ENDPOINT = "https://api.indexnow.org/indexnow"

def main() -> int:
    if not KEY_FILE.is_file():
        print("IndexNow skipped: verification key file is missing.")
        return 0
    key = KEY_FILE.read_text(encoding="utf-8").strip()
    try:
        with urlopen(f"{SITE}/sitemap.xml", timeout=30) as response:
            root = ET.fromstring(response.read())
    except (HTTPError, URLError, TimeoutError) as error:
        print(f"IndexNow skipped: unable to fetch deployed sitemap ({error}).")
        return 0
    namespace = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = sorted({
        (node.text or "").strip()
        for node in root.findall(".//sm:loc", namespace)
        if (node.text or "").strip().startswith(SITE + "/")
    })
    if not urls:
        print("IndexNow skipped: no eligible URLs found in sitemap.")
        return 0
    payload = {
        "host": "2exlab.github.io",
        "key": key,
        "keyLocation": f"{SITE}/indexnow-key.txt",
        "urlList": urls,
    }
    request = Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urlopen(request, timeout=30) as response:
            print(f"IndexNow response: HTTP {response.status}; {len(urls)} sitemap URL(s) submitted.")
            return 0 if response.status in (200, 202) else 1
    except HTTPError as error:
        print(f"IndexNow rejected submission: HTTP {error.code} {error.reason}")
        return 1
    except (URLError, TimeoutError) as error:
        print(f"IndexNow request failed: {error}")
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
