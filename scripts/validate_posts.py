#!/usr/bin/env python3
"""Validate a proposed blog contribution using only the Python standard library."""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

from zoneinfo import ZoneInfo

REQUIRED_FIELDS = {
    "id", "title", "slug", "subtitle", "year", "month", "date",
    "hour", "minute", "second", "path",
}
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*(?:/[a-z0-9]+(?:-[a-z0-9]+)*)*$")
POST_PATH_RE = re.compile(r"^/posts/(?!.*(?:^|/)\.\.(?:/|$))[A-Za-z0-9/_-]+\.md$")
ID_RE = re.compile(r"^[0-9]{10}$")
ALLOWED_EXTENSIONS = {".md"}


def fail(message: str) -> None:
    print(f"::error::{message}")
    raise SystemExit(1)


def read_json(path: Path, label: str):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"{label} is missing: {path}")
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        fail(f"{label} is not valid UTF-8 JSON: {error}")


def all_files(root: Path) -> dict[str, bytes]:
    result: dict[str, bytes] = {}
    for path in root.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        result[path.relative_to(root).as_posix()] = path.read_bytes()
    return result


def validate_manifest(root: Path) -> list[dict]:
    manifest = read_json(root / "index.json", "index.json")
    if not isinstance(manifest, list):
        fail("index.json must contain an array.")
    if len(manifest) > 10000:
        fail("index.json contains more than 10,000 posts.")

    ids: set[str] = set()
    slugs: set[str] = set()
    paths: set[str] = set()
    for number, post in enumerate(manifest, start=1):
        label = f"index.json entry {number}"
        if not isinstance(post, dict) or set(post) != REQUIRED_FIELDS:
            fail(f"{label} must contain exactly: {', '.join(sorted(REQUIRED_FIELDS))}.")
        post_id = post["id"]
        if not isinstance(post_id, str) or not ID_RE.fullmatch(post_id):
            fail(f"{label}: id must be a 10-digit string.")
        if post_id in ids:
            fail(f"{label}: duplicate post id {post_id}.")
        ids.add(post_id)

        title = post["title"]
        subtitle = post["subtitle"]
        if not isinstance(title, str) or not title.strip() or len(title.strip()) > 120:
            fail(f"{label}: title must be 1–120 characters.")
        if not isinstance(subtitle, str) or not subtitle.strip() or len(subtitle.strip()) > 240:
            fail(f"{label}: subtitle must be 1–240 characters.")

        slug = post["slug"]
        if not isinstance(slug, str) or not SLUG_RE.fullmatch(slug):
            fail(f"{label}: slug must use lowercase letters, numbers, and hyphens; nested slugs are allowed.")
        if slug in slugs:
            fail(f"{label}: duplicate slug {slug}.")
        slugs.add(slug)

        path_value = post["path"]
        if not isinstance(path_value, str) or not POST_PATH_RE.fullmatch(path_value):
            fail(f"{label}: path must point to a Markdown file below /posts/.")
        if path_value in paths:
            fail(f"{label}: duplicate post path {path_value}.")
        paths.add(path_value)

        parts = [post[key] for key in ("year", "month", "date", "hour", "minute", "second")]
        if any(isinstance(value, bool) or not isinstance(value, int) for value in parts):
            fail(f"{label}: year, month, date, hour, minute, and second must be integers.")
        try:
            local_time = datetime(*parts, tzinfo=ZoneInfo("Asia/Kolkata"))
            local_time.astimezone(timezone.utc)
        except (ValueError, OverflowError):
            fail(f"{label}: timestamp is not a valid Asia/Kolkata date and time.")

        file_path = (root / path_value.lstrip("/")).resolve()
        posts_root = (root / "posts").resolve()
        if posts_root not in file_path.parents:
            fail(f"{label}: path escapes posts/.")
        if not file_path.is_file():
            fail(f"{label}: Markdown file does not exist: {path_value}.")
        content = file_path.read_bytes()
        if not content or len(content) > 200_000:
            fail(f"{label}: Markdown file must be between 1 byte and 200 KB.")
        try:
            text = content.decode("utf-8")
        except UnicodeDecodeError:
            fail(f"{label}: Markdown must be UTF-8.")
        if "\x00" in text:
            fail(f"{label}: Markdown cannot contain NUL bytes.")

    actual_markdown = {
        "/" + path.relative_to(root).as_posix()
        for path in (root / "posts").rglob("*.md")
        if path.is_file()
    }
    if actual_markdown != paths:
        missing = sorted(actual_markdown - paths)
        absent = sorted(paths - actual_markdown)
        details = []
        if missing:
            details.append("unlisted Markdown file(s): " + ", ".join(missing))
        if absent:
            details.append("missing Markdown file(s): " + ", ".join(absent))
        fail("index.json and posts/ must match (" + "; ".join(details) + ").")
    return manifest


def validate_changes(base: Path, source: Path) -> None:
    base_files = all_files(base)
    source_files = all_files(source)
    changed = {
        name for name in set(base_files) | set(source_files)
        if base_files.get(name) != source_files.get(name)
    }
    forbidden = sorted(
        name for name in changed
        if name != "index.json" and not (name.startswith("posts/") and name.endswith(".md"))
    )
    if forbidden:
        fail("Contributions may change only index.json and Markdown files below posts/: " + ", ".join(forbidden))
    if base_files.get("credits.json") != source_files.get("credits.json"):
        fail("Do not edit credits.json; the merged-PR workflow generates post credits.")

    base_manifest = read_json(base / "index.json", "base index.json")
    source_manifest = read_json(source / "index.json", "proposed index.json")
    base_ids = {entry.get("id") for entry in base_manifest if isinstance(entry, dict)}
    new_entries = [entry for entry in source_manifest if isinstance(entry, dict) and entry.get("id") not in base_ids]
    changed_markdown = {
        name for name in changed if name.startswith("posts/") and name.endswith(".md")
    }
    for entry in new_entries:
        expected = entry["path"].lstrip("/")
        if expected not in changed_markdown:
            fail(f"New post {entry['id']} must add or update its Markdown file in the same pull request.")
    for name in changed_markdown:
        if name not in source_files:
            continue
        manifest_path = "/" + name
        if not any(isinstance(entry, dict) and entry.get("path") == manifest_path for entry in source_manifest):
            fail(f"Markdown file {manifest_path} must be referenced by index.json.")

    # Validate the source tree after checking that the change is limited to content.
    validate_manifest(source)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", required=True, type=Path)
    parser.add_argument("--source", required=True, type=Path)
    args = parser.parse_args()
    validate_changes(args.base.resolve(), args.source.resolve())
    print("Blog contribution is valid.")


if __name__ == "__main__":
    main()
