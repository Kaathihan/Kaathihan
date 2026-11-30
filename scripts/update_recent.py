#!/usr/bin/env python3
"""Rewrite the <!-- recent:start --> ... <!-- recent:end --> block in README.md
with the latest commit on each of my most recently pushed public repos.

Standard library only. Uses GITHUB_TOKEN when present for a higher rate limit.
"""
import json
import os
import re
import sys
import urllib.request

USER = os.environ.get("PROFILE_USER", "Kaathihan")
LIMIT = int(os.environ.get("RECENT_LIMIT", "5"))
SKIP = {USER.lower()}  # the profile repo itself
README = os.environ.get("README_PATH", "README.md")
START, END = "<!-- recent:start -->", "<!-- recent:end -->"


def get(path):
    req = urllib.request.Request(f"https://api.github.com{path}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", f"{USER}-profile-readme")
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def first_line(message, width=72):
    line = message.strip().splitlines()[0] if message.strip() else ""
    line = line.replace("|", "\\|").replace("[", "\\[").replace("]", "\\]").replace("<", "&lt;")
    return line if len(line) <= width else line[: width - 1].rstrip() + "…"


def build_lines(repos, latest_commit):
    lines = []
    for repo in repos:
        if repo["fork"] or repo["archived"] or repo["name"].lower() in SKIP:
            continue
        commit = latest_commit(repo["full_name"])
        if not commit:
            continue
        date = commit["commit"]["committer"]["date"][:10]
        msg = first_line(commit["commit"]["message"])
        lines.append(
            f"- `{date}` [**{repo['name']}**]({repo['html_url']}): "
            f"[{msg}]({commit['html_url']})"
        )
        if len(lines) == LIMIT:
            break
    return lines


def replace_block(text, lines):
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        sys.exit(f"Markers {START} / {END} not found in {README}")
    body = "\n".join(lines) if lines else "_Nothing public pushed recently._"
    return pattern.sub(lambda _: f"{START}\n{body}\n{END}", text)


def main():
    repos = get(f"/users/{USER}/repos?sort=pushed&direction=desc&per_page=20&type=owner")

    def latest(full_name):
        commits = get(f"/repos/{full_name}/commits?per_page=1")
        return commits[0] if commits else None

    with open(README, encoding="utf-8") as fh:
        text = fh.read()
    new = replace_block(text, build_lines(repos, latest))
    if new != text:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(new)
        print("README updated")
    else:
        print("No changes")


if __name__ == "__main__":
    main()
