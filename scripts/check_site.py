#!/usr/bin/env python3
"""Validate internal links, essential metadata, and basic accessibility in the generated site."""

from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET
import sys


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []
        self.ids: set[str] = set()
        self.duplicate_ids: set[str] = set()
        self.title = False
        self.description = False
        self.canonical = False
        self.robots = ''
        self.language = ''
        self.images_without_alt: int = 0
        self.unsafe_blank_links: int = 0
        self.main_landmarks: int = 0
        self.h1_count: int = 0
        self.label_targets: set[str] = set()
        self.form_controls: list[tuple[str, str, str]] = []
        self._in_title = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        element_id = values.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicate_ids.add(element_id)
            self.ids.add(element_id)
        if tag == "html":
            self.language = values.get("lang") or ""
        if tag == "main":
            self.main_landmarks += 1
        if tag == "h1":
            self.h1_count += 1
        if tag == "label" and values.get("for"):
            self.label_targets.add(values["for"])
        if tag in {"input", "select", "textarea"}:
            self.form_controls.append((tag, values.get("id") or "", values.get("aria-label") or ""))
        if tag == "a" and values.get("href"):
            self.links.append(values["href"] or "")
            if (values.get("target") or "").lower() == "_blank":
                rel = set((values.get("rel") or "").lower().split())
                if not {"noopener", "noreferrer"}.intersection(rel):
                    self.unsafe_blank_links += 1
        if tag == "img" and "alt" not in values:
            self.images_without_alt += 1
        if tag == "title":
            self._in_title = True
        if tag == "meta" and values.get("name") == "description" and values.get("content"):
            self.description = True
        if tag == "meta" and values.get("name") == "robots":
            self.robots = values.get("content") or ""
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
        relative = page.relative_to(root)
        if not parser.title:
            errors.append(f"{relative}: missing document title")
        if not parser.description:
            errors.append(f"{relative}: missing meta description")
        if not parser.canonical:
            errors.append(f"{relative}: missing canonical URL")
        if not parser.language:
            errors.append(f"{relative}: html element is missing its lang attribute")
        if parser.main_landmarks != 1:
            errors.append(f"{relative}: expected exactly one main landmark, found {parser.main_landmarks}")
        if parser.h1_count != 1:
            errors.append(f"{relative}: expected exactly one h1, found {parser.h1_count}")
        for tag, control_id, aria_label in parser.form_controls:
            if not aria_label and (not control_id or control_id not in parser.label_targets):
                errors.append(f"{relative}: {tag} control must have an associated label or aria-label")
        if parser.images_without_alt:
            errors.append(f"{relative}: {parser.images_without_alt} image(s) missing alt attribute")
        if parser.unsafe_blank_links:
            errors.append(f"{relative}: {parser.unsafe_blank_links} link(s) with target=_blank missing noopener/noreferrer")
        for element_id in sorted(parser.duplicate_ids):
            errors.append(f"{relative}: duplicate id attribute {element_id!r}")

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

    sitemap_path = root / "sitemap.xml"
    robots_path = root / "robots.txt"
    sitemap_urls: set[str] = set()

    if not sitemap_path.is_file():
        errors.append("dist/sitemap.xml: missing sitemap")
    else:
        try:
            sitemap = ET.parse(sitemap_path).getroot()
            namespace = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
            locations = [node.text or "" for node in sitemap.findall(".//sm:loc", namespace)]
            if not locations:
                errors.append("dist/sitemap.xml: contains no URL locations")
            for location in locations:
                parsed = urlsplit(location)
                if parsed.scheme != "https" or parsed.netloc != "2exlab.github.io":
                    errors.append(f"dist/sitemap.xml: unexpected URL host or scheme: {location}")
                    continue
                if location in sitemap_urls:
                    errors.append(f"dist/sitemap.xml: duplicate URL: {location}")
                sitemap_urls.add(location)
                relative = unquote(parsed.path).lstrip("/")
                target = root / relative
                if not relative or parsed.path.endswith("/"):
                    target = target / "index.html"
                elif not target.suffix:
                    target = target / "index.html"
                if not target.is_file():
                    errors.append(f"dist/sitemap.xml: URL does not resolve to a generated page: {location}")
                    continue
                target_parser = parsed_pages.get(target.resolve())
                if target_parser and "noindex" in target_parser.robots.lower():
                    errors.append(f"dist/sitemap.xml: noindex page must not be listed: {location}")
        except ET.ParseError as error:
            errors.append(f"dist/sitemap.xml: invalid XML ({error})")

    if not robots_path.is_file():
        errors.append("dist/robots.txt: missing robots file")
    elif "sitemap: https://2exlab.github.io/sitemap.xml" not in robots_path.read_text(encoding="utf-8").lower():
        errors.append("dist/robots.txt: sitemap declaration missing")

    for page, parser in parsed_pages.items():
        if "noindex" in parser.robots.lower() or page.name == "404.html":
            continue
        relative = page.relative_to(root.resolve())
        if relative.name == "index.html":
            parent = relative.parent.as_posix()
            expected_path = "/" if parent == "." else f"/{parent}/"
        else:
            expected_path = f"/{relative.as_posix()}"
        if not any(urlsplit(location).path == expected_path for location in sitemap_urls):
            errors.append(f"{relative}: indexable page is missing from sitemap")

    if errors:
        print(f"Site validation failed: {len(errors)} issue(s)")
        for error in errors:
            print(f"- {error}")
        return 1

    print(
        f"Site validation passed: {len(pages)} HTML pages; internal links, "
        "metadata, landmarks, heading structure, form labels, image alt attributes, and external-link safety are valid."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
