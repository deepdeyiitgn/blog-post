#!/usr/bin/env python3
"""Add the merged pull request author to credits.json for newly published posts."""

from __future__ import annotations

import base64
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.github.com"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
REPOSITORY = os.environ.get("GITHUB_REPOSITORY", "")
PR_AUTHOR = os.environ.get("PR_AUTHOR", "")
MERGE_SHA = os.environ.get("MERGE_SHA", "")
OUTPUT = os.environ.get("GITHUB_OUTPUT", "")


def api_json(url: str):
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "quicklink-blog-credit-sync",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.loads(response.read().decode("utf-8"))


def contents_at(path: str, ref: str):
    quoted_ref = urllib.parse.quote(ref, safe="")
    data = api_json(f"{API}/repos/{REPOSITORY}/contents/{path}?ref={quoted_ref}")
    encoded = data.get("content", "")
    return json.loads(base64.b64decode(encoded).decode("utf-8"))


def write_output(name: str, value: str) -> None:
    if OUTPUT:
        with open(OUTPUT, "a", encoding="utf-8") as stream:
            stream.write(f"{name}={value}\n")


def main() -> None:
    if not REPOSITORY or not PR_AUTHOR or not MERGE_SHA:
        raise SystemExit("Missing trusted pull request context.")

    commit = api_json(f"{API}/repos/{REPOSITORY}/commits/{urllib.parse.quote(MERGE_SHA, safe='')}")
    parents = commit.get("parents", [])
    if not parents:
        raise SystemExit("Could not identify the pre-merge parent commit.")
    base_sha = parents[0]["sha"]
    before = contents_at("index.json", base_sha)
    after = contents_at("index.json", MERGE_SHA)
    before_ids = {str(entry.get("id")) for entry in before if isinstance(entry, dict)}
    new_entries = [entry for entry in after if isinstance(entry, dict) and str(entry.get("id")) not in before_ids]

    credits_path = Path("credits.json")
    credits = json.loads(credits_path.read_text(encoding="utf-8"))
    if not isinstance(credits, dict):
        raise SystemExit("credits.json must contain an object.")
    missing = [entry for entry in new_entries if str(entry.get("id")) not in credits]
    if not missing:
        write_output("changed", "false")
        write_output("added", "0")
        print("No new post IDs need credits.")
        return

    profile = api_json(f"{API}/users/{urllib.parse.quote(PR_AUTHOR, safe='')}")
    login = profile.get("login")
    avatar = profile.get("avatar_url")
    profile_url = profile.get("html_url")
    if not isinstance(login, str) or not re.fullmatch(r"[A-Za-z0-9-]{1,39}", login):
        raise SystemExit("GitHub returned an invalid contributor login.")
    if not isinstance(avatar, str) or not avatar.startswith("https://avatars.githubusercontent.com/"):
        raise SystemExit("GitHub returned an unexpected contributor avatar URL.")
    if profile_url != f"https://github.com/{login}":
        raise SystemExit("GitHub returned an unexpected contributor profile URL.")
    display_name = profile.get("name")
    if not isinstance(display_name, str) or not display_name.strip():
        display_name = login

    verified = login.casefold() in {"deepdeyiitgn", "qlynk"}
    for entry in missing:
        post_id = str(entry["id"])
        credits[post_id] = {
            "name": display_name.strip()[:100],
            "username": login,
            "avatarUrl": avatar,
            "profileUrl": profile_url,
            "verified": verified,
        }

    credits_path.write_text(json.dumps(credits, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_output("changed", "true")
    write_output("added", str(len(missing)))
    print(f"Added {len(missing)} author credit(s).")


if __name__ == "__main__":
    main()
