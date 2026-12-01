# Security Policy: Profile repository

## Reporting a vulnerability

Please **don't open a public issue** for security problems. Use GitHub's private reporting instead:
[**Report a vulnerability**](https://github.com/Kaathihan/Kaathihan/security/advisories/new).
I'll acknowledge within 5 business days and keep you updated until it's fixed. Credit is given unless you prefer otherwise.

## What this repository contains

My GitHub profile README, two static SVGs and a small Python script that refreshes the "Recently pushed" list.

## Controls

- The banner is a static SVG checked into the repo: no third-party stat services or image hosts that could change what the profile shows.
- The daily workflow follows least privilege. The workflow-level token has no permissions; the one job gets `contents: write` and nothing else; the token isn't persisted in `.git/config` and is passed only to the push step. Every action is pinned to a commit SHA.
- The script uses only the Python standard library (no dependencies to compromise) and the repository's own `GITHUB_TOKEN`. Commit messages are escaped before they're written into Markdown.

## Automated checks on this repository

- Secret scanning with push protection, plus private vulnerability reporting
- Dependabot alerts, malware alerts and security update PRs for GitHub Actions
- CodeQL scanning of the script and workflow files
