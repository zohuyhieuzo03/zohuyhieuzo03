#!/usr/bin/env python3
"""Collect published GitHub security advisories that credit USER and render them.

The repos to check come from the TRACKED_REPOS env var (comma or newline separated
"owner/repo"), kept in a repo secret so that repos with reports still under private
triage are not exposed. Only published advisories are read, through the public API.

Writes data/advisories.json and rewrites the block between the advisories markers in
README.md. Exits 0 without touching files when nothing changed.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

USER = os.environ.get("CREDIT_USER", "zohuyhieuzo03")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEV_ORDER = {"critical": 0, "high": 1, "medium": 2, "low": 3}
SEV_LABEL = {"critical": "🔴 Critical", "high": "🟠 High", "medium": "🟡 Medium", "low": "🟢 Low"}
README_ROWS = int(os.environ.get("README_ROWS", "10"))


def api(path):
    """GET a path or full URL; returns (json, next_url) following the Link header."""
    req = urllib.request.Request(
        path if path.startswith("https://") else "https://api.github.com" + path,
        headers={"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28",
                 "User-Agent": "advisory-list"} | ({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}),
    )
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                m = re.search(r'<([^>]+)>;\s*rel="next"', r.headers.get("Link") or "")
                return json.load(r), (m.group(1) if m else None)
        except urllib.error.HTTPError as e:
            if e.code in (403, 404):  # repo gone, private, or advisories unavailable
                print(f"skip {path}: HTTP {e.code}", file=sys.stderr)
                return [], None
            if e.code < 500 or attempt == 3:
                raise
        except (urllib.error.URLError, TimeoutError, OSError):
            if attempt == 3:
                raise
        time.sleep(5 * (attempt + 1))


def collect(repos):
    out = []
    for n, repo in enumerate(repos, 1):
        print(f"[{n}/{len(repos)}] {repo}", file=sys.stderr, flush=True)
        url = f"/repos/{repo}/security-advisories?state=published&per_page=100"
        while url:
            items, url = api(url)
            for a in items:
                credited = any((c.get("user") or {}).get("login", "").lower() == USER.lower()
                               for c in (a.get("credits_detailed") or []))
                if not credited:
                    continue
                vuln = (a.get("vulnerabilities") or [{}])[0] or {}
                pkg = vuln.get("package") or {}
                cvss = (a.get("cvss_severities") or {}).get("cvss_v3") or a.get("cvss") or {}
                out.append({
                    "repo": repo,
                    "ghsa_id": a["ghsa_id"],
                    "cve_id": a.get("cve_id"),
                    "url": a["html_url"],
                    "summary": a.get("summary", "").strip(),
                    "severity": (a.get("severity") or "unknown").lower(),
                    "cvss_score": cvss.get("score"),
                    "ecosystem": pkg.get("ecosystem"),
                    "package": pkg.get("name"),
                    "published_at": a.get("published_at"),
                    "credits": len(a.get("credits_detailed") or []),
                })
    out.sort(key=lambda x: (SEV_ORDER.get(x["severity"], 9), -(x["cvss_score"] or 0), x["published_at"] or ""))
    return out


def readme_block(items):
    cves = sum(1 for i in items if i["cve_id"])
    counts = {s: sum(1 for i in items if i["severity"] == s) for s in SEV_ORDER}
    parts = [f"{n} {s}" for s, n in counts.items() if n]
    head = f"**{len(items)} published advisories** ({', '.join(parts)})"
    head += f", {cves} with a CVE." if cves else "."
    rows = ["| Severity | Project | Issue | CVE |", "|---|---|---|---|"]
    for i in items[:README_ROWS]:
        score = f" {i['cvss_score']:.1f}" if i["cvss_score"] else ""
        name = i["repo"].split("/")[1]
        summary = i["summary"].replace("|", "\\|")
        rows.append(f"| {SEV_LABEL.get(i['severity'], i['severity'].title())}{score} | [{name}]({i['url']}) | {summary} | {i['cve_id'] or '–'} |")
    more = len(items) - README_ROWS
    tail = f"\nFull list: [greyscope.fyi/research](https://greyscope.fyi/research)" + (f" ({more} more)." if more > 0 else ".")
    return "\n".join([head, "", *rows, tail])


def main():
    repos = sorted({r.strip() for r in re.split(r"[,\n]", os.environ.get("TRACKED_REPOS", "")) if r.strip()})
    if not repos:
        sys.exit("TRACKED_REPOS is empty")
    items = collect(repos)
    data_path = os.path.join(ROOT, "data", "advisories.json")
    os.makedirs(os.path.dirname(data_path), exist_ok=True)
    payload = json.dumps({"user": USER, "advisories": items}, indent=2, ensure_ascii=False) + "\n"
    old = open(data_path).read() if os.path.exists(data_path) else ""
    if payload != old:
        open(data_path, "w").write(payload)
    readme_path = os.path.join(ROOT, "README.md")
    readme = open(readme_path).read()
    new = re.sub(r"<!-- advisories:start -->.*?<!-- advisories:end -->",
                 lambda m: "<!-- advisories:start -->\n" + readme_block(items) + "\n<!-- advisories:end -->", readme, flags=re.S)
    if new != readme:
        open(readme_path, "w").write(new)
    print(f"{len(items)} advisories from {len(repos)} repos")


if __name__ == "__main__":
    main()
