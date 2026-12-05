#!/usr/bin/env python3
"""Upload a reviewed 2ex-lab Short to YouTube as PRIVATE using OAuth refresh credentials."""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly",
]
EXPECTED_CHANNEL_ID = "UCmwmVmsEZTCxRDpgRIMNgdw"
TOKEN_URI = "https://oauth2.googleapis.com/token"


def metadata_from_package(path: Path) -> tuple[str, str, list[str]]:
    text = path.read_text(encoding="utf-8")
    title_match = re.search(r"^\*\*Título:\*\*\s*(.+)$", text, re.MULTILINE)
    if not title_match:
        raise ValueError("YouTube title not found in the editorial package.")
    description_match = re.search(
        r"^\*\*Descrição:\*\*\s*\n(.*?)(?=^\*\*Fontes científicas\*\*|^#DuplaExcepcionalidade)",
        text, re.MULTILINE | re.DOTALL
    )
    if not description_match:
        raise ValueError("YouTube description not found in the editorial package.")
    description = description_match.group(1).strip()
    tags_match = re.search(r"^\*\*Tags sugeridas:\*\*\s*(.+)$", text, re.MULTILINE)
    tags = [tag.strip() for tag in tags_match.group(1).split(",")] if tags_match else []
    hashtags = re.search(r"^(#DuplaExcepcionalidade(?:\s+#[^\s]+)*)$", text, re.MULTILINE)
    if hashtags:
        description += "\n\n" + hashtags.group(1).strip()
    return title_match.group(1).strip(), description, tags[:500]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--video", required=True, type=Path)
    parser.add_argument("--package", required=True, type=Path)
    args = parser.parse_args()

    if not args.video.is_file() or args.video.stat().st_size == 0:
        raise SystemExit("Rendered MP4 is missing or empty.")
    client_id = os.environ.get("YOUTUBE_CLIENT_ID")
    client_secret = os.environ.get("YOUTUBE_CLIENT_SECRET")
    refresh_token = os.environ.get("YOUTUBE_REFRESH_TOKEN")
    if not all((client_id, client_secret, refresh_token)):
        raise SystemExit("Missing one or more YouTube OAuth GitHub Actions secrets.")

    title, description, tags = metadata_from_package(args.package)
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload

    credentials = Credentials(
        token=None,
        refresh_token=refresh_token,
        token_uri=TOKEN_URI,
        client_id=client_id,
        client_secret=client_secret,
        scopes=SCOPES,
    )
    credentials.refresh(Request())
    youtube = build("youtube", "v3", credentials=credentials, cache_discovery=False)
    channels = youtube.channels().list(part="snippet", mine=True).execute().get("items", [])
    if len(channels) != 1 or channels[0].get("id") != EXPECTED_CHANNEL_ID:
        actual = [{"id": item.get("id"), "title": item.get("snippet", {}).get("title", "(sem título)")} for item in channels]
        raise RuntimeError(f"OAuth account is not the expected 2ex-lab channel. Channels returned: {actual}")

    request = youtube.videos().insert(
        part="snippet,status",
        body={
            "snippet": {
                "title": title[:100],
                "description": description[:5000],
                "tags": tags,
                "categoryId": "27",
                "defaultLanguage": "pt-BR",
                "defaultAudioLanguage": "pt-BR",
            },
            "status": {"privacyStatus": "private"},
        },
        media_body=MediaFileUpload(
            str(args.video), mimetype="video/mp4", chunksize=8 * 1024 * 1024, resumable=True
        ),
        notifySubscribers=False,
    )
    response = None
    while response is None:
        _, response = request.next_chunk()
    video_id = response.get("id")
    if not video_id:
        raise RuntimeError("YouTube did not return a video ID.")
    print(f"PRIVATE_VIDEO_ID={video_id}")
    print(f"PRIVATE_VIDEO_URL=https://www.youtube.com/watch?v={video_id}")
    print("PRIVACY_STATUS=private")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        # Never print environment values, tokens, or request headers.
        print(f"YouTube private upload failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(1)
