# BlocklistDedupe

[![Daily build](https://img.shields.io/github/actions/workflow/status/EriusCalrissian/BlocklistDedupe/update-blocklist.yml?branch=main&label=build)](https://github.com/EriusCalrissian/BlocklistDedupe/actions/workflows/update-blocklist.yml)
[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-blue.svg)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/EriusCalrissian/BlocklistDedupe)](https://github.com/EriusCalrissian/BlocklistDedupe/commits/main)

One deduplicated DNS blocklist for [AdGuard Home](https://github.com/AdguardTeam/AdGuardHome), merged several times a day from several well-known lists.
Many popular lists overlap heavily. Merging them with [HostlistCompiler](https://github.com/AdguardTeam/HostlistCompiler) removes duplicates and redundant subdomain rules, so AdGuard Home loads fewer rules with the same coverage.

## Quick start

In AdGuard Home, open **Filters → DNS blocklists → Add blocklist → Add a custom list** and paste:

```text
https://raw.githubusercontent.com/EriusCalrissian/BlocklistDedupe/main/dist/blocklist-main.txt
```

If you already use any of the [sources](#sources) individually, remove them. They are all included.

## Reduction

<!-- stats:start -->
<p align="center"><img src="https://quickchart.io/chart?bkg=transparent&w=460&h=300&v=4&c=%7B%22type%22%3A%22doughnut%22%2C%22data%22%3A%7B%22labels%22%3A%5B%22Merged%20%5Cu00b7%2070.2%25%22%2C%22Removed%20%5Cu00b7%2029.8%25%22%5D%2C%22datasets%22%3A%5B%7B%22data%22%3A%5B514127%2C218341%5D%2C%22backgroundColor%22%3A%5B%22getGradientFillHelper%28%27vertical%27%2C%20%5B%27%236ee7b7%27%2C%20%27%23059669%27%5D%29%22%2C%22getGradientFillHelper%28%27vertical%27%2C%20%5B%27%23eef1f4%27%2C%20%27%23c7cdd4%27%5D%29%22%5D%2C%22borderColor%22%3A%22rgba%280%2C0%2C0%2C0%29%22%2C%22borderWidth%22%3A3%2C%22borderRadius%22%3A8%2C%22spacing%22%3A2%7D%5D%7D%2C%22options%22%3A%7B%22cutout%22%3A%2272%25%22%2C%22layout%22%3A%7B%22padding%22%3A8%7D%2C%22plugins%22%3A%7B%22legend%22%3A%7B%22position%22%3A%22bottom%22%2C%22labels%22%3A%7B%22usePointStyle%22%3Atrue%2C%22pointStyle%22%3A%22circle%22%2C%22padding%22%3A16%2C%22color%22%3A%22%236b7280%22%2C%22font%22%3A%7B%22size%22%3A13%2C%22weight%22%3A%22600%22%7D%7D%7D%2C%22doughnutlabel%22%3A%7B%22labels%22%3A%5B%7B%22text%22%3A%22%5Cu221230%25%22%2C%22color%22%3A%22%23059669%22%2C%22font%22%3A%7B%22size%22%3A42%2C%22weight%22%3A%22bold%22%7D%7D%2C%7B%22text%22%3A%22fewer%20rules%22%2C%22color%22%3A%22%239ca3af%22%2C%22font%22%3A%7B%22size%22%3A14%7D%7D%5D%7D%7D%7D%7D" alt="Reduction: 29.8% fewer rules than the sum of its sources" width="460"></p>

| Rules | |
| ---: | --- |
| 732,468 | Sum of all sources |
| **514,127** | Merged list |
| 218,341 (**29.8%**) | Removed (duplicates, redundant subdomains, exclusions) |
<!-- stats:end -->

## Sources

<!-- sources:start -->
| Rules | List (raw) | Source | Format | License |
| ---: | --- | --- | --- | --- |
| 260,464 | [HaGeZi's Threat Intelligence Feeds - medium version (best for browser/mobile ad blockers)](https://raw.githubusercontent.com/hagezi/dns-blocklists/refs/heads/main/adblock/tif.medium.txt) | [Link](https://github.com/hagezi/dns-blocklists#tifmedium) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) |
| 231,082 | [HaGeZi's Multi PRO - extended protection (recommended)](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/pro.txt) | [Link](https://github.com/hagezi/dns-blocklists#pro) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) |
| 217,818 | [oisd big](https://big.oisd.nl/) | [Link](https://oisd.nl/setup/adguardhome) | adblock | [GPL-3.0](https://oisd.nl/faq#license) |
| 12,564 | [AntiMalwareAdGuardHome.txt](https://raw.githubusercontent.com/DandelionSprout/adfilt/refs/heads/master/Alternate%20versions%20Anti-Malware%20List/AntiMalwareAdGuardHome.txt) | [Link](https://github.com/DandelionSprout/adfilt) | adblock | [Dandelicence](https://github.com/DandelionSprout/adfilt/blob/master/LICENSE.md) |
| 3,592 | [Complete Encrypted DNS Bypass Blocklist - incl. dnsbunker.org](https://raw.githubusercontent.com/EriusCalrissian/complete-doh-vpn-proxy-bypass-blocklist/main/adblock/doh.txt) | [Link](https://github.com/EriusCalrissian/complete-doh-vpn-proxy-bypass-blocklist) | adblock | [GPL-3.0](https://github.com/EriusCalrissian/complete-doh-vpn-proxy-bypass-blocklist/blob/main/LICENSE) |
| 1,904 | [HaGeZi's DynDNS - guards against dynamic DNS abuse!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/dyndns.txt) | [Link](https://github.com/hagezi/dns-blocklists#dyndns) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) |
| 1,402 | [HaGeZi's Badware Hoster - guards against malicious hosting services!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/hoster.txt) | [Link](https://github.com/hagezi/dns-blocklists#hoster) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) |
| 929 | [Stalkerware Indicators List](https://raw.githubusercontent.com/AdguardTeam/HostlistsRegistry/refs/heads/main/filters/security/filter_31_StalkerwareIndicatorsList/filter.txt) | [Link](https://github.com/AssoEchap/stalkerware-indicators) | adblock | [CC BY 4.0](https://github.com/AssoEchap/stalkerware-indicators#license) |
| 548 | [HaGeZi's TikTok Tracker - blocks built-in trackers from devices, apps, and OSes!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.tiktok.txt) | [Link](https://github.com/hagezi/dns-blocklists#native) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) |
| 515 | [HaGeZi's OPPO & Realme Tracker - blocks built-in trackers from devices, apps, and OSes!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.oppo-realme.txt) | [Link](https://github.com/hagezi/dns-blocklists#native) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) |
| 413 | [HaGeZi's Xiaomi Tracker - blocks built-in trackers from devices, apps, and OSes!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.xiaomi.txt) | [Link](https://github.com/hagezi/dns-blocklists#native) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) |
| 407 | [HaGeZi's Microsoft Tracker - blocks built-in trackers from devices, apps, and OSes!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.winoffice.txt) | [Link](https://github.com/hagezi/dns-blocklists#native) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) |
| 382 | [HaGeZi's Amazon Tracker - blocks built-in trackers from devices, apps, and OSes!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.amazon.txt) | [Link](https://github.com/hagezi/dns-blocklists#native) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) |
| 200 | [HaGeZi's Samsung Tracker - blocks built-in trackers from devices, apps, and OSes!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.samsung.txt) | [Link](https://github.com/hagezi/dns-blocklists#native) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) |
| 148 | [HaGeZi's Huawei Tracker - blocks built-in trackers from devices, apps, and OSes!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.huawei.txt) | [Link](https://github.com/hagezi/dns-blocklists#native) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) |
| 100 | [HaGeZi's Apple Tracker - blocks built-in trackers from devices, apps, and OSes!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.apple.txt) | [Link](https://github.com/hagezi/dns-blocklists#native) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) |
<!-- sources:end -->

## How it works

A [GitHub Action](.github/workflows/update-blocklist.yml) builds the list:

- **When:** three times a day at 00:14, 09:14 and 16:14 UTC, after the upstream lists publish their own builds (HaGeZi around 23:00, 08:00 and 15:00 UTC; the DoH list at 00:07, 09:07 and 16:07 UTC). Also on every push to `main` that changes `configuration.json`, `exclusions.txt`, `scripts/update_stats.py` or the workflow, and manually via **Actions → Update blocklist → Run workflow**.
- **Build:** HostlistCompiler merges all sources, removes duplicates and redundant subdomains, and applies the exclusions.
- **Safety:** if fewer than 1,000 rules compile (for example because sources are down), the build fails and the previous list stays in place.
- **Commit:** the list is committed only if its rules changed (header timestamps are ignored). Both tables above are refreshed by [`scripts/update_stats.py`](scripts/update_stats.py).

## Customize

Sources live under `sources` in [`configuration.json`](configuration.json):

- **Add a source:** append an entry. Use `"type": "hosts"` for lists in `/etc/hosts` format.
  ```json
  { "source": "https://example.org/list.txt", "type": "adblock" }
  ```
- **Rename a source:** the table shows the list's own `! Title:` header, otherwise the file name. Set `"name": "My list"` to override it.
- **License:** the table reads the list's `! License:` header. If a list has none, add it to `LICENSE_OVERRIDES` in [`scripts/update_stats.py`](scripts/update_stats.py). Only add lists whose license allows redistribution in a GPL-3.0 list.
- **Source:** the table derives the source (repo) link from a `raw.githubusercontent.com` source URL. For other hosts, add the project page to `REPO_OVERRIDES` in [`scripts/update_stats.py`](scripts/update_stats.py). The displayed list link and license can be overridden there too (`LINK_OVERRIDES`, `LICENSE_OVERRIDES`).
- **Order and counts:** rules are counted from each live source and the table is sorted highest to lowest automatically; no need to edit numbers by hand.
- **Remove a source:** delete its entry.
- **Never block a domain:** add it to [`exclusions.txt`](exclusions.txt).

To run your own copy:

1. Fork the repository. It must be **public** for the raw URL to work.
2. Enable **Settings → Actions → General → Workflow permissions → Read and write permissions**.
3. Run the workflow once manually to create `dist/blocklist-main.txt`.

## License and disclaimer

The merged list is licensed under [GPL-3.0](LICENSE), as required by its GPL-3.0 sources (HaGeZi, oisd). Rules taken from sources under other licenses stay under those licenses. The [sources table](#sources) credits every source and links its license.

Provided **as is**, without warranty. A blocklist can break legitimate services, so keep your own allowlist as needed.
