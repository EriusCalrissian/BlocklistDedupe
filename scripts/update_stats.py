"""Write the source list and blocklist size statistics into README.md between their markers."""

import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "configuration.json"
OUTPUT = ROOT / "dist" / "blocklist-main.txt"
README = ROOT / "README.md"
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

    # Doughnut chart (QuickChart, rendered as a PNG so it shows in the README).
    # The merged slice uses a green gradient, the removed slice a muted grey one;
    # rounded, spaced segments on a transparent background read well on GitHub's
    # light and dark themes. The centre shows the reduction, big and bold.
    merged_fill = "getGradientFillHelper('vertical', ['#6ee7b7', '#059669'])"
    removed_fill = "getGradientFillHelper('vertical', ['#eef1f4', '#c7cdd4'])"
    chart = {
        "type": "doughnut",
        "data": {
            "labels": [f"Merged \u00b7 {100 - percent:.1f}%", f"Removed \u00b7 {percent:.1f}%"],
            "datasets": [{
                "data": [merged, removed],
                "backgroundColor": [merged_fill, removed_fill],
                "borderColor": "rgba(0,0,0,0)",
                "borderWidth": 3,
                "borderRadius": 8,
                "spacing": 2,
            }],
        },
        "options": {
            "cutout": "72%",
            "layout": {"padding": 8},
            "plugins": {
                "legend": {
                    "position": "bottom",
                    "labels": {
                        "usePointStyle": True, "pointStyle": "circle",
                        "padding": 16, "color": "#6b7280",
                        "font": {"size": 13, "weight": "600"},
                    },
                },
                "doughnutlabel": {
                    "labels": [
                        {"text": f"\u2212{percent:.0f}%", "color": "#059669",
                         "font": {"size": 42, "weight": "bold"}},
                        {"text": "fewer rules", "color": "#9ca3af", "font": {"size": 14}},
                    ]
                },
            },
        },
    }
    chart_url = "https://quickchart.io/chart?bkg=transparent&w=460&h=300&v=4&c=" + urllib.parse.quote(
        json.dumps(chart, separators=(",", ":")), safe=""
    )

    stats = [
        f'<p align="center"><img src="{chart_url}" alt="Reduction: {percent:.1f}% fewer rules than the sum of its sources" width="460"></p>',
        "",
        "| Rules | |",
        "| ---: | --- |",
        f"| {total:,} | Sum of all sources |",
        f"| **{merged:,}** | Merged list |",
        f"| {removed:,} (**{percent:.1f}%**) | Removed (duplicates, redundant subdomains, exclusions) |",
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
