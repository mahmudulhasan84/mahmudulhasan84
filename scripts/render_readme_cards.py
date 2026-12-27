#!/usr/bin/env python3
"""Render modern Cyan/Electric-Blue animated SVG cards for mahmudulhasan84's GitHub README."""

from __future__ import annotations

import html
import json
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "contributions.json"
CARDS_DIR = ROOT / "cards"

# Shared adaptive CSS variables for GitHub Light & Dark modes
BASE_THEME_CSS = """
  :root {
    --bg: #f8fafc;
    --card: #ffffff;
    --border: #e2e8f0;
    --border-accent: rgba(2, 132, 199, 0.35);
    --text: #0f172a;
    --muted: #475569;
    --subtle: #64748b;
    --accent: #0284c7;
    --accent-2: #06b6d4;
    --pill-bg: rgba(6, 182, 212, 0.12);
    --pill-text: #0369a1;
    --lvl0: #e2e8f0;
    --lvl1: #bae6fd;
    --lvl2: #38bdf8;
    --lvl3: #0284c7;
    --lvl4: #0369a1;
    --bar-bg: #e2e8f0;
  }
  @media (prefers-color-scheme: dark) {
    :root {
      --bg: #0d1117;
      --card: #0b1220;
      --border: #1e293b;
      --border-accent: rgba(56, 189, 248, 0.42);
      --text: #f1f5f9;
      --muted: #94a3b8;
      --subtle: #64748b;
      --accent: #38bdf8;
      --accent-2: #22d3ee;
      --pill-bg: rgba(34, 211, 238, 0.12);
      --pill-text: #67e8f9;
      --lvl0: #161b22;
      --lvl1: #0c4a6e;
      --lvl2: #0284c7;
      --lvl3: #0ea5e9;
      --lvl4: #22d3ee;
      --bar-bg: #1e293b;
    }
  }
  .sans { font-family: system-ui, -apple-system, 'Segoe UI', Inter, Roboto, sans-serif; }
  .mono { font-family: 'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, monospace; }
  @keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.45; transform: scale(0.86); }
  }
  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(6px); }
    to { opacity: 1; transform: translateY(0); }
  }
  @keyframes shimmer {
    0%, 100% { opacity: 0.88; }
    50% { opacity: 1; }
  }
  .pulse-dot { transform-box: fill-box; transform-origin: center; animation: pulse 2.2s ease-in-out infinite; }
  .fade-in { animation: fadeUp 0.7s ease-out both; }
"""


def svg_shell(width: int, height: int, body: str, extra_css: str = "") -> str:
    """Wrap SVG body with responsive viewBox and adaptive light/dark theme CSS."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" fill="none">\n'
        f"  <defs>\n"
        f'    <linearGradient id="cyanGrad" x1="0" y1="0" x2="1" y2="1">\n'
        f'      <stop offset="0%" stop-color="#22d3ee" />\n'
        f'      <stop offset="100%" stop-color="#2563eb" />\n'
        f"    </linearGradient>\n"
        f'    <linearGradient id="barGrad" x1="0" y1="0" x2="0" y2="1">\n'
        f'      <stop offset="0%" stop-color="#22d3ee" />\n'
        f'      <stop offset="100%" stop-color="#0284c7" />\n'
        f"    </linearGradient>\n"
        f"  </defs>\n"
        f"  <style>{BASE_THEME_CSS}\n{extra_css}</style>\n"
        f"{body}\n"
        f"</svg>\n"
    )


def card_frame(x: int, y: int, w: int, h: int, rx: int = 14) -> str:
    """Render a consistent card container with subtle accent border."""
    return (
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
        f'fill="var(--card)" stroke="var(--border)" stroke-width="1.2" />\n'
        f'  <rect x="{x}" y="{y}" width="{w}" height="3" rx="1.5" fill="url(#cyanGrad)" opacity="0.85" />'
    )


def render_hero() -> str:
    """Render the top hero banner SVG."""
    body = f"""{card_frame(4, 4, 892, 198, 16)}
  <g class="fade-in">
    <!-- Status Pill -->
    <rect x="34" y="30" width="292" height="26" rx="13" fill="var(--pill-bg)" stroke="var(--border-accent)" stroke-width="1" />
    <circle cx="50" cy="43" r="4.5" fill="var(--accent-2)" class="pulse-dot" />
    <text x="64" y="47" fill="var(--pill-text)" font-size="11" font-weight="600" letter-spacing="0.9" class="mono">FULL-STACK &amp; AUTOMATION</text>

    <!-- Name & Role -->
    <text x="34" y="102" fill="var(--text)" font-size="40" font-weight="800" letter-spacing="-0.8" class="sans">Hameem Mahmud</text>
    <text x="34" y="135" fill="var(--muted)" font-size="17" font-weight="500" class="sans">Fullstack Developer &amp; Web and Business Automation Builder</text>

    <!-- Bottom tags -->
    <text x="34" y="174" fill="var(--subtle)" font-size="12.5" class="mono">@mahmudulhasan84  ·  Next.js / React / Python / Business Workflows</text>

    <!-- Right-side decorative cyan code emblem -->
    <rect x="706" y="36" width="158" height="134" rx="12" fill="var(--pill-bg)" stroke="var(--border-accent)" stroke-width="1" />
    <text x="724" y="66" fill="var(--accent-2)" font-size="12" font-weight="700" class="mono">&gt;_ whoami</text>
    <text x="724" y="90" fill="var(--text)" font-size="12" class="mono">role: builder</text>
    <text x="724" y="112" fill="var(--text)" font-size="12" class="mono">web:  full-stack</text>
    <text x="724" y="134" fill="var(--text)" font-size="12" class="mono">auto: workflows</text>
    <text x="724" y="156" fill="var(--accent)" font-size="12" class="mono">status: shipping</text>
  </g>"""
    return svg_shell(900, 206, body)


def render_heatmap(data: dict) -> str:
    """Render the 53-week contribution heatmap in Cyan/Electric-Blue."""
    days = data.get("days", [])
    total = data.get("total_contributions", 0)
    updated = data.get("updated_at", "")[:10]

    # Group into columns (weeks) of 7 days starting Sunday
    cells_svg = []
    start_x = 34
    start_y = 62
    step = 15.6
    size = 11.8

    for idx, day in enumerate(days[-371:]):
        col = idx // 7
        row = idx % 7
        cx = start_x + col * step
        cy = start_y + row * step
        lvl = min(max(int(day.get("level", 0)), 0), 4)
        extra = ' style="animation: shimmer 3.2s ease-in-out infinite;"' if lvl >= 3 else ""
        cells_svg.append(
            f'  <rect x="{cx:.1f}" y="{cy:.1f}" width="{size}" height="{size}" '
            f'rx="2.6" fill="var(--lvl{lvl})"{extra}/>'
        )

    legend_x = 742
    legend_cells = "".join(
        f'<rect x="{legend_x + i * 16}" y="176" width="11" height="11" rx="2.5" fill="var(--lvl{i})" />'
        for i in range(5)
    )

    body = f"""{card_frame(4, 4, 892, 194, 16)}
  <text x="34" y="38" fill="var(--text)" font-size="13.5" font-weight="700" letter-spacing="0.8" class="mono">CONTRIBUTION GRAPH</text>
  <rect x="652" y="20" width="214" height="24" rx="12" fill="var(--pill-bg)" stroke="var(--border-accent)" stroke-width="1" />
  <text x="759" y="36" text-anchor="middle" fill="var(--pill-text)" font-size="11.5" font-weight="600" class="mono">{total} contributions / year</text>
{chr(10).join(cells_svg)}
  <text x="34" y="185" fill="var(--subtle)" font-size="11" class="mono">Auto-synced daily via GitHub Actions ({updated})</text>
  <text x="706" y="185" fill="var(--subtle)" font-size="11" class="mono">Less</text>
  {legend_cells}
  <text x="826" y="185" fill="var(--subtle)" font-size="11" class="mono">More</text>"""
    return svg_shell(900, 202, body)


def render_activity(data: dict) -> str:
    """Render monthly activity bar chart + streak & busiest day stats."""
    days = data.get("days", [])
    cur_streak = data.get("current_streak", 0)
    long_streak = data.get("longest_streak", 0)
    busiest = data.get("busiest_day", {"date": "—", "count": 0})

    monthly: dict[str, int] = defaultdict(int)
    for d in days:
        ym = d["date"][:7]
        monthly[ym] += d.get("count", 0)

    months_sorted = sorted(monthly.items())[-12:]
    max_val = max((v for _, v in months_sorted), default=1) or 1

    bars_svg = []
    chart_x = 38
    base_y = 148
    max_h = 74
    bar_w = 28
    gap = 16

    for i, (ym, val) in enumerate(months_sorted):
        bx = chart_x + i * (bar_w + gap)
        bh = max(4, int((val / max_h if False else (val / max_val) * max_h)))
        by = base_y - bh
        month_lbl = datetime.strptime(ym, "%Y-%m").strftime("%b")
        bars_svg.append(
            f'  <rect x="{bx}" y="{base_y - max_h}" width="{bar_w}" height="{max_h}" rx="5" fill="var(--bar-bg)" opacity="0.45" />\n'
            f'  <rect x="{bx}" y="{by}" width="{bar_w}" height="{bh}" rx="5" fill="url(#barGrad)" />\n'
            f'  <text x="{bx + bar_w / 2:.1f}" y="{base_y + 18}" text-anchor="middle" fill="var(--subtle)" font-size="10.5" class="mono">{month_lbl}</text>'
        )

    busiest_date = busiest.get("date") or "—"
    busiest_cnt = busiest.get("count", 0)

    body = f"""{card_frame(4, 4, 892, 178, 16)}
  <text x="38" y="38" fill="var(--text)" font-size="13.5" font-weight="700" letter-spacing="0.8" class="mono">MONTHLY ACTIVITY</text>
{chr(10).join(bars_svg)}

  <!-- Divider -->
  <line x1="590" y1="28" x2="590" y2="158" stroke="var(--border)" stroke-width="1.2" />

  <!-- Stats column -->
  <text x="616" y="46" fill="var(--subtle)" font-size="11" font-weight="600" letter-spacing="0.8" class="mono">CURRENT STREAK</text>
  <text x="616" y="72" fill="var(--accent-2)" font-size="24" font-weight="800" class="sans">{cur_streak} days</text>

  <text x="758" y="46" fill="var(--subtle)" font-size="11" font-weight="600" letter-spacing="0.8" class="mono">LONGEST STREAK</text>
  <text x="758" y="72" fill="var(--text)" font-size="24" font-weight="800" class="sans">{long_streak} days</text>

  <text x="616" y="116" fill="var(--subtle)" font-size="11" font-weight="600" letter-spacing="0.8" class="mono">BUSIEST DAY</text>
  <text x="616" y="142" fill="var(--text)" font-size="18" font-weight="700" class="sans">{busiest_cnt} commits</text>
  <text x="758" y="141" fill="var(--muted)" font-size="12" class="mono">{html.escape(busiest_date)}</text>"""
    return svg_shell(900, 186, body)


def render_tile(eyebrow: str, title: str, subtitle: str, tag: str) -> str:
    """Render a 300x142 highlight tile SVG (3 side-by-side)."""
    body = f"""{card_frame(4, 4, 292, 134, 14)}
  <text x="24" y="34" fill="var(--accent-2)" font-size="11" font-weight="700" letter-spacing="1" class="mono">{html.escape(eyebrow)}</text>
  <text x="24" y="66" fill="var(--text)" font-size="21" font-weight="800" class="sans">{html.escape(title)}</text>
  <text x="24" y="92" fill="var(--muted)" font-size="13" class="sans">{html.escape(subtitle)}</text>
  <rect x="24" y="106" width="124" height="20" rx="10" fill="var(--pill-bg)" />
  <text x="86" y="120" text-anchor="middle" fill="var(--pill-text)" font-size="10.5" font-weight="600" class="mono">{html.escape(tag)}</text>"""
    return svg_shell(300, 142, body)


def render_section_title(title: str, mode: str) -> str:
    """Render light/dark section header SVG."""
    is_dark = mode == "dark"
    text_col = "#f1f5f9" if is_dark else "#0f172a"
    line_col = "#1e293b" if is_dark else "#e2e8f0"
    accent_col = "#22d3ee" if is_dark else "#0284c7"
    body = f"""  <rect x="4" y="23" width="28" height="3" rx="1.5" fill="{accent_col}" />
  <text x="42" y="29" fill="{text_col}" font-size="14" font-weight="800" letter-spacing="1.2" class="mono">{html.escape(title)}</text>
  <line x1="220" y1="24.5" x2="896" y2="24.5" stroke="{line_col}" stroke-width="1.2" />"""
    return svg_shell(900, 48, body)


def render_repo_card(name: str, desc_line1: str, desc_line2: str, badge: str) -> str:
    """Render a 300x160 featured repository card SVG."""
    body = f"""{card_frame(4, 4, 292, 152, 14)}
  <text x="24" y="38" fill="var(--accent)" font-size="16" font-weight="800" class="mono">{html.escape(name)}</text>
  <text x="272" y="38" text-anchor="end" fill="var(--accent-2)" font-size="16" font-weight="700" class="sans">↗</text>
  <text x="24" y="72" fill="var(--muted)" font-size="13" class="sans">{html.escape(desc_line1)}</text>
  <text x="24" y="92" fill="var(--muted)" font-size="13" class="sans">{html.escape(desc_line2)}</text>
  <rect x="24" y="116" width="118" height="22" rx="11" fill="var(--pill-bg)" stroke="var(--border-accent)" stroke-width="0.8" />
  <text x="83" y="131" text-anchor="middle" fill="var(--pill-text)" font-size="10.5" font-weight="600" class="mono">{html.escape(badge)}</text>"""
    return svg_shell(300, 160, body)


def main() -> int:
    data = {}
    if DATA_PATH.exists():
        data = json.loads(DATA_PATH.read_text(encoding="utf-8"))

    CARDS_DIR.mkdir(parents=True, exist_ok=True)

    outputs = {
        "hero.svg": render_hero(),
        "heatmap.svg": render_heatmap(data),
        "activity.svg": render_activity(data),
        "build.svg": render_tile("01 / BUILD", "Full-Stack Web", "Production apps & storefronts", "Next.js · React"),
        "automate.svg": render_tile("02 / AUTOMATE", "Business Workflows", "Bots, sync & process automation", "Python · APIs"),
        "stack.svg": render_tile("03 / STACK", "Modern Tech", "Clean UI, backend & deployment", "JS · TS · Node.js"),
        "title-coding-dark.svg": render_section_title("FEATURED PROJECTS", "dark"),
        "title-coding-light.svg": render_section_title("FEATURED PROJECTS", "light"),
        "repo-coffeebilash.svg": render_repo_card(
            "coffeebilash",
            "Modern coffee & café brand",
            "web storefront experience",
            "Web Storefront",
        ),
        "repo-asbimart.svg": render_repo_card(
            "AsbiMart",
            "Full-stack e-commerce store",
            "& marketplace platform",
            "E-Commerce",
        ),
        "repo-asbimart-automation.svg": render_repo_card(
            "asbimart-automation",
            "Business workflow & order",
            "automation scripts & pipelines",
            "Automation",
        ),
    }

    for filename, svg_content in outputs.items():
        (CARDS_DIR / filename).write_text(svg_content, encoding="utf-8")

    print(f"Rendered {len(outputs)} SVG cards into {CARDS_DIR}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
