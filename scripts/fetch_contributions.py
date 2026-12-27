#!/usr/bin/env python3
"""Fetch public GitHub contribution calendar data for a user and save to JSON."""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "mahmudulhasan84")
ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = ROOT / "data" / "contributions.json"


def fetch_contributions(username: str) -> dict:
    """Scrape the public GitHub contributions calendar HTML."""
    url = f"https://github.com/users/{username}/contributions"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "profile-art-updater/1.0"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        html = resp.read().decode("utf-8")

    # Parse each <td ...> cell regardless of attribute order
    cells: dict[str, tuple[str, int]] = {}
    for td_tag in re.findall(r"<td\b[^>]*data-date=[^>]*>", html):
        cid_m = re.search(r'id="(contribution-day-component-[^"]+)"', td_tag)
        date_m = re.search(r'data-date="(\d{4}-\d{2}-\d{2})"', td_tag)
        lvl_m = re.search(r'data-level="(\d+)"', td_tag)
        if cid_m and date_m and lvl_m:
            cells[cid_m.group(1)] = (date_m.group(1), int(lvl_m.group(1)))

    # Map tooltip for="component id" -> count
    tip_pattern = re.compile(
        r'for="(contribution-day-component-[^"]+)"[^>]*>\s*'
        r'(\d+|No)\s+contribution',
        re.S,
    )
    counts: dict[str, int] = {}
    for cid, raw_count in tip_pattern.findall(html):
        counts[cid] = 0 if raw_count == "No" else int(raw_count)

    days = []
    for cid, (date_str, level) in cells.items():
        days.append(
            {
                "date": date_str,
                "level": level,
                "count": counts.get(cid, 0),
            }
        )

    days.sort(key=lambda d: d["date"])

    total_match = re.search(r"([\d,]+)\s+contributions?\s+in the last year", html)
    total_contributions = (
        int(total_match.group(1).replace(",", ""))
        if total_match
        else sum(d["count"] for d in days)
    )

    # Calculate current streak, longest streak, and busiest day
    current_streak = 0
    for d in reversed(days):
        if d["count"] > 0:
            current_streak += 1
        elif current_streak > 0:
            break

    longest_streak = 0
    running = 0
    for d in days:
        if d["count"] > 0:
            running += 1
            longest_streak = max(longest_streak, running)
        else:
            running = 0

    busiest = max(days, key=lambda d: d["count"], default={"date": "", "count": 0})

    return {
        "username": username,
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total_contributions": total_contributions,
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "busiest_day": busiest,
        "days": days,
    }


def main() -> int:
    data = fetch_contributions(USERNAME)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(
        f"Saved {len(data['days'])} days for {USERNAME} "
        f"(total={data['total_contributions']}, streak={data['current_streak']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
