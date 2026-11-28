#!/usr/bin/env python3
"""Validate internal links and essential metadata in the generated static site."""

from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []
        self.ids: set[str] = set()
        self.title = False
        self.description = False
        self.canonical = False
        self._in_title = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"] or "")
        if tag == "a" and values.get("href"):
            self.links.append(values["href"] or "")
        if tag == "title":
            self._in_title = True
        if tag == "meta" and values.get("name") == "description" and values.get("content"):
            self.description = True
        if tag == "link" and values.get("rel") == "canonical" and values.get("href"):
            self.canonical = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False

    def handle_data(self, data: str) -> None:
        if self._in_title and data.strip():
            self.title = True


def resolve_target(root: Path, page: Path, href: str) -> tuple[Path | None, str]:
    parsed = urlsplit(href.strip())
    if parsed.scheme or parsed.netloc or not parsed.path:
        return None, unquote(parsed.fragment)

    raw_path = unquote(parsed.path)
    root_resolved = root.resolve()
    if raw_path.startswith("/"):
        relative = raw_path.lstrip("/")
    else:
        relative = str((page.parent / raw_path).resolve().relative_to(root_resolved))

    target = (root_resolved / relative).resolve()
    if target != root_resolved and root_resolved not in target.parents:
        return None, unquote(parsed.fragment)

    candidates = [target]
    if raw_path.endswith("/") or target.is_dir():
        candidates.insert(0, target / "index.html")
    elif not target.suffix:
        candidates.extend([target / "index.html", target.with_suffix(".html")])

    for candidate in candidates:
        if candidate.is_file():
            return candidate, unquote(parsed.fragment)
    return target, unquote(parsed.fragment)


def main() -> int:
    root = Path("dist")
    if not root.is_dir():
        print("ERROR: dist/ does not exist. Run the site build first.", file=sys.stderr)
        return 2

    pages = sorted(root.rglob("*.html"))
    if not pages:
        print("ERROR: no HTML pages found in dist/.", file=sys.stderr)
        return 2

    parsed_pages: dict[Path, PageParser] = {}
    errors: list[str] = []
    for page in pages:
        parser = PageParser()
        parser.feed(page.read_text(encoding="utf-8"))
        parsed_pages[page.resolve()] = parser
        if not parser.title:
            errors.append(f"{page}: missing document title")
        if not parser.description:
            errors.append(f"{page}: missing meta description")
        if not parser.canonical:
            errors.append(f"{page}: missing canonical URL")

    for page, parser in parsed_pages.items():
        for href in parser.links:
            target, fragment = resolve_target(root, page, href)
            if target is None:
                continue
            if not target.is_file():
                errors.append(f"{page.relative_to(root.resolve())}: broken internal link {href}")
                continue
            if fragment and target.suffix.lower() == ".html":
                target_parser = parsed_pages.get(target.resolve())
                if target_parser and fragment not in target_parser.ids:
                    errors.append(f"{page.relative_to(root.resolve())}: missing anchor #{fragment} in {target.relative_to(root.resolve())}")

    if errors:
        print(f"Site validation failed: {len(errors)} issue(s)")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Site validation passed: {len(pages)} HTML pages; internal links and essential metadata are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
