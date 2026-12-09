"""Write the source list and blocklist size statistics into README.md between their markers."""

import json
import math
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "configuration.json"
OUTPUT = ROOT / "dist" / "blocklist-main.txt"
README = ROOT / "README.md"
CHART = ROOT / "assets" / "reduction.svg"
TITLE = re.compile(r"^[!#]\s*Title\s*:\s*(.+)$", re.IGNORECASE)
LICENSE = re.compile(r"^[!#]\s*License\s*:\s*(\S+)", re.IGNORECASE)
# (texts that must all appear near the top of the license file, short name)
LICENSE_NAMES = [
    (("GNU GENERAL PUBLIC LICENSE", "Version 3"), "GPL-3.0"),
    (("Dandelicence",), "Dandelicence"),
    (("MIT License",), "MIT"),
]
# Licenses of sources whose header does not declare one, keyed by source URL.
LICENSE_OVERRIDES = {
    "https://big.oisd.nl":
        ("GPL-3.0", "https://oisd.nl/faq#license"),
    "https://raw.githubusercontent.com/AdguardTeam/HostlistsRegistry/refs/heads/main/filters/security/filter_31_StalkerwareIndicatorsList/filter.txt":
        ("CC BY 4.0", "https://github.com/AssoEchap/stalkerware-indicators#license"),
    "https://raw.githubusercontent.com/DandelionSprout/adfilt/refs/heads/master/Alternate%20versions%20Anti-Malware%20List/AntiMalwareAdGuardHome.txt":
        ("Dandelicence", "https://github.com/DandelionSprout/adfilt/blob/master/LICENSE.md"),
}
# Link shown in the "List (raw)" column, keyed by source URL. Defaults to the raw source URL.
LINK_OVERRIDES = {
    "https://big.oisd.nl": "https://big.oisd.nl/",
}
# Project/source page for a source, keyed by source URL. Overrides the repo
# auto-derived from a github.com raw URL. HaGeZi lists point to their README section.
HAGEZI = "https://github.com/hagezi/dns-blocklists"
REPO_OVERRIDES = {
    "https://big.oisd.nl": "https://oisd.nl/setup/adguardhome",
    "https://raw.githubusercontent.com/AdguardTeam/HostlistsRegistry/refs/heads/main/filters/security/filter_31_StalkerwareIndicatorsList/filter.txt":
        "https://github.com/AssoEchap/stalkerware-indicators",
    "https://raw.githubusercontent.com/hagezi/dns-blocklists/refs/heads/main/adblock/tif.medium.txt": f"{HAGEZI}#tifmedium",
    "https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/pro.txt": f"{HAGEZI}#pro",
    "https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/dyndns.txt": f"{HAGEZI}#dyndns",
    "https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/hoster.txt": f"{HAGEZI}#hoster",
    "https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.amazon.txt": f"{HAGEZI}#native",
    "https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.apple.txt": f"{HAGEZI}#native",
    "https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.huawei.txt": f"{HAGEZI}#native",
    "https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.oppo-realme.txt": f"{HAGEZI}#native",
    "https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.samsung.txt": f"{HAGEZI}#native",
    "https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.tiktok.txt": f"{HAGEZI}#native",
    "https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.winoffice.txt": f"{HAGEZI}#native",
    "https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.xiaomi.txt": f"{HAGEZI}#native",
}


def source_repo(url):
    """Return the source/repo URL for a source, or None."""
    if url in REPO_OVERRIDES:
        return REPO_OVERRIDES[url]
    match = re.match(r"https://raw\.githubusercontent\.com/([^/]+)/([^/]+)/", url)
    if not match:
        return None
    return f"https://github.com/{match.group(1)}/{match.group(2)}"


def render_chart(total, merged, removed, percent):
    """Return an SVG card: a gradient ring of kept rules plus a kept/removed bar.

    The card has its own dark background, so it looks the same on GitHub's light
    and dark themes.
    """
    w, h = 820, 300
    cx, cy, r, stroke = 150, 150, 92, 22
    circ = 2 * math.pi * r
    kept_share = merged / total if total else 0
    gap = 6  # px of empty ring between the two arcs (round caps eat into it)
    kept_len = max(circ * kept_share - gap - stroke, 0)
    removed_len = max(circ * (1 - kept_share) - gap - stroke, 0)
    removed_offset = -(circ * kept_share + gap / 2 + stroke / 2)

    bx, by, bw, bh = 330, 150, 440, 26
    kept_w = bw * kept_share

    def row(y, color, label, value, note=""):
        # Two right-aligned columns that end inside the bar width: rule count, then percentage.
        # Numbers end at one x, percentages start at one x, so the "(" lines up.
        note_svg = f'<text x="{bx + bw - 54}" y="{y}" class="value muted">{note}</text>' if note else ""
        return (
            f'<circle cx="{bx + 6}" cy="{y - 5}" r="6" fill="{color}"/>'
            f'<text x="{bx + 22}" y="{y}" class="label">{label}</text>'
            f'<text x="{bx + bw - 60}" y="{y}" class="value" text-anchor="end">{value}</text>'
            f'{note_svg}'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Merged list: {merged:,} of {total:,} rules, {percent:.1f}% removed">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0f172a"/>
      <stop offset="1" stop-color="#1e1b4b"/>
    </linearGradient>
    <linearGradient id="kept" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#34d399"/>
      <stop offset="0.55" stop-color="#22d3ee"/>
      <stop offset="1" stop-color="#818cf8"/>
    </linearGradient>
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#22d3ee" stop-opacity="0.28"/>
      <stop offset="1" stop-color="#22d3ee" stop-opacity="0"/>
    </radialGradient>
    <pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="8" height="8" fill="#334155"/>
      <line x1="0" y1="0" x2="0" y2="8" stroke="#64748b" stroke-width="3"/>
    </pattern>
    <filter id="soft" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="6"/>
    </filter>
  </defs>
  <style>
    text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .big {{ font-size: 34px; font-weight: 800; fill: #f8fafc; letter-spacing: -1px; }}
    .sub {{ font-size: 13px; fill: #94a3b8; letter-spacing: 2px; }}
    .title {{ font-size: 13px; font-weight: 700; fill: #94a3b8; letter-spacing: 3px; }}
    .headline {{ font-size: 26px; font-weight: 700; fill: #f8fafc; }}
    .accent {{ fill: url(#kept); }}
    .label {{ font-size: 15px; fill: #cbd5e1; }}
    .value {{ font-size: 15px; font-weight: 700; fill: #f8fafc; font-variant-numeric: tabular-nums; }}
    .muted {{ font-weight: 400; fill: #94a3b8; }}
  </style>

  <clipPath id="card"><rect width="{w}" height="{h}" rx="20"/></clipPath>
  <g clip-path="url(#card)">
    <rect width="{w}" height="{h}" fill="url(#bg)"/>
    <circle cx="{w - 60}" cy="40" r="120" fill="#818cf8" opacity="0.08"/>
    <circle cx="{w - 180}" cy="{h + 40}" r="110" fill="#34d399" opacity="0.05"/>
    <circle cx="{cx}" cy="{cy}" r="{r + 40}" fill="url(#glow)"/>
  </g>

  <g transform="rotate(-90 {cx} {cy})" fill="none" stroke-linecap="round" stroke-width="{stroke}">
    <circle cx="{cx}" cy="{cy}" r="{r}" stroke="#1e293b" stroke-linecap="butt"/>
    <circle cx="{cx}" cy="{cy}" r="{r}" stroke="#475569" stroke-dasharray="{removed_len:.2f} {circ:.2f}" stroke-dashoffset="{removed_offset:.2f}"/>
    <circle cx="{cx}" cy="{cy}" r="{r}" stroke="url(#kept)" filter="url(#soft)" opacity="0.6" stroke-dasharray="{kept_len:.2f} {circ:.2f}" stroke-dashoffset="{-(gap / 2 + stroke / 2):.2f}"/>
    <circle cx="{cx}" cy="{cy}" r="{r}" stroke="url(#kept)" stroke-dasharray="{kept_len:.2f} {circ:.2f}" stroke-dashoffset="{-(gap / 2 + stroke / 2):.2f}"/>
  </g>
  <text x="{cx}" y="{cy + 8}" text-anchor="middle" class="big">{percent:.1f}%</text>
  <text x="{cx}" y="{cy + 34}" text-anchor="middle" class="sub">FEWER RULES</text>

  <text x="{bx}" y="64" class="title">REDUCTION</text>
  <text x="{bx}" y="104" class="headline"><tspan class="accent">{merged:,}</tspan> rules left of {total:,}</text>

  <rect x="{bx}" y="{by - bh / 2}" width="{bw}" height="{bh}" rx="{bh / 2}" fill="url(#hatch)"/>
  <rect x="{bx}" y="{by - bh / 2}" width="{kept_w:.2f}" height="{bh}" rx="{bh / 2}" fill="url(#kept)"/>

  {row(214, "#334155", "Sum of all sources", f"{total:,}", f"({100}%)")}
  {row(246, "#64748b", "Removed (duplicates, redundant rules)", f"{removed:,}", f"({percent:.1f}%)")}
  {row(278, "url(#kept)", "Merged list", f"{merged:,}", f"({100 - percent:.1f}%)")}
</svg>
"""


def count_rules(lines):
    return sum(1 for line in lines if line.strip() and not line.lstrip().startswith(("!", "#")))


def header_field(lines, pattern):
    """Return the first match of pattern in the comment header, which ends at the first rule."""
    for line in lines:
        line = line.strip()
        if not line or (line.startswith("[") and line.endswith("]")):
            continue
        if not line.startswith(("!", "#")):
            return None
        match = pattern.match(line)
        if match:
            return match.group(1).strip()
    return None


def source_name(source, lines):
    return source.get("name") or (lines and header_field(lines, TITLE)) or source["source"].rstrip("/").rsplit("/", 1)[-1]


def fetch_lines(url):
    request = urllib.request.Request(url, headers={"User-Agent": "BlocklistDedupe"})
    with urllib.request.urlopen(request, timeout=120) as response:
        return response.read().decode("utf-8", errors="replace").splitlines()


def license_name(url):
    raw = url.replace("https://github.com/", "https://raw.githubusercontent.com/", 1).replace("/blob/", "/", 1)
    try:
        text = "\n".join(fetch_lines(raw)[:10])
    except Exception as error:
        print(f"Failed to fetch license {url}: {error}", file=sys.stderr)
        return "License"
    return next((name for markers, name in LICENSE_NAMES if all(m in text for m in markers)), "License")


def source_license(source, lines, cache):
    if source["source"] in LICENSE_OVERRIDES:
        return LICENSE_OVERRIDES[source["source"]]
    url = lines and header_field(lines, LICENSE)
    if not url:
        return None
    if url not in cache:
        cache[url] = license_name(url)
    return cache[url], url


def replace_section(readme, name, lines):
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    pattern = re.compile(re.escape(start) + ".*?" + re.escape(end), re.DOTALL)
    if not pattern.search(readme):
        sys.exit(f"{name} markers not found in {README.name}")
    return pattern.sub(lambda _: "\n".join([start, *lines, end]), readme)


def main():
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    sources = []
    license_cache = {}
    for source in config["sources"]:
        try:
            lines = fetch_lines(source["source"])
        except Exception as error:
            print(f"Failed to fetch {source['source']}: {error}", file=sys.stderr)
            lines = None
        count = None if lines is None else count_rules(lines)
        license = source_license(source, lines, license_cache)
        sources.append((source_name(source, lines), source, count, license))

    # Highest rule count first; sources that failed to fetch sort last.
    sources.sort(key=lambda s: (s[2] is not None, s[2] or 0), reverse=True)

    total = sum(count for _, _, count, _ in sources if count is not None)
    merged = count_rules(OUTPUT.read_text(encoding="utf-8").splitlines())
    removed = total - merged
    percent = removed / total * 100 if total else 0

    CHART.parent.mkdir(exist_ok=True)
    CHART.write_text(render_chart(total, merged, removed, percent), encoding="utf-8")

    stats = [
        f'<p align="center"><img src="{CHART.relative_to(ROOT).as_posix()}" '
        f'alt="Merged list: {merged:,} rules, {percent:.1f}% fewer than the sum of its sources" width="820"></p>',
    ]

    source_table = [
        "| Rules | List (raw) | Source | Format | License |",
        "| ---: | --- | --- | --- | --- |",
    ]
    for name, source, count, license in sources:
        url = source["source"]
        rules = "n/a" if count is None else f"{count:,}"
        license = "n/a" if license is None else f"[{license[0]}]({license[1]})"
        repo = source_repo(url)
        repo = "n/a" if repo is None else f"[Link]({repo})"
        name = name.replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")
        link = LINK_OVERRIDES.get(url, url)
        source_table.append(f"| {rules} | [{name}]({link}) | {repo} | {source.get('type', 'adblock')} | {license} |")

    readme = README.read_text(encoding="utf-8")
    readme = replace_section(readme, "stats", stats)
    readme = replace_section(readme, "sources", source_table)
    README.write_text(readme, encoding="utf-8")
    print(f"Sources: {total:,}, merged: {merged:,}, removed: {removed:,} ({percent:.1f}%)")


if __name__ == "__main__":
    main()
