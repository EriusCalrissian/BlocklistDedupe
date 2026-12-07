# BlocklistDedupe

[![Daily build](https://img.shields.io/github/actions/workflow/status/EriusCalrissian/BlocklistDedupe/update-blocklist.yml?branch=main&label=daily%20build)](https://github.com/EriusCalrissian/BlocklistDedupe/actions/workflows/update-blocklist.yml)
[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-blue.svg)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/EriusCalrissian/BlocklistDedupe)](https://github.com/EriusCalrissian/BlocklistDedupe/commits/main)

One deduplicated DNS blocklist for [AdGuard Home](https://github.com/AdguardTeam/AdGuardHome), merged daily from several well-known lists.
Many popular lists overlap heavily. Merging them with [HostlistCompiler](https://github.com/AdguardTeam/HostlistCompiler) removes duplicates and redundant subdomain rules, so AdGuard Home loads fewer rules with the same coverage.

## Quick start

In AdGuard Home, open **Filters → DNS blocklists → Add blocklist → Add a custom list** and paste:

```text
https://raw.githubusercontent.com/EriusCalrissian/BlocklistDedupe/main/dist/blocklist-main.txt
```

If you already use any of the [sources](#sources) individually, remove them. They are all included.

## Reduction

<!-- stats:start -->
| | Rules |
| --- | ---: |
| Sum of all sources | 686,575 |
| Merged list | **480,636** |
| Removed (duplicates, redundant subdomains, exclusions) | 205,939 (**30.0%**) |
<!-- stats:end -->

## Sources

<!-- sources:start -->
| Source | Source Repo | Format | License | Rules |
| --- | --- | --- | --- | ---: |
| [HaGeZi's Threat Intelligence Feeds - medium version (best for browser/mobile ad blockers)](https://raw.githubusercontent.com/hagezi/dns-blocklists/refs/heads/main/adblock/tif.medium.txt) | [github.com/hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) | 231,218 |
| [HaGeZi's Multi PRO - extended protection (recommended)](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/pro.txt) | [github.com/hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) | 216,638 |
| [oisd big](https://oisd.nl/setup/adguardhome) | [github.com/sjhgvr/oisd](https://github.com/sjhgvr/oisd) | adblock | [GPL-3.0](https://oisd.nl/faq#license) | 215,573 |
| [AntiMalwareAdGuardHome.txt](https://raw.githubusercontent.com/DandelionSprout/adfilt/refs/heads/master/Alternate%20versions%20Anti-Malware%20List/AntiMalwareAdGuardHome.txt) | [github.com/DandelionSprout/adfilt](https://github.com/DandelionSprout/adfilt) | adblock | [Dandelicence](https://github.com/DandelionSprout/adfilt/blob/master/LICENSE.md) | 12,564 |
| [Complete Encrypted DNS Bypass Blocklist - incl. dnsbunker.org](https://raw.githubusercontent.com/EriusCalrissian/complete-doh-vpn-proxy-bypass-blocklist/main/adblock/doh.txt) | [github.com/EriusCalrissian/complete-doh-vpn-proxy-bypass-blocklist](https://github.com/EriusCalrissian/complete-doh-vpn-proxy-bypass-blocklist) | adblock | [GPL-3.0](https://github.com/EriusCalrissian/complete-doh-vpn-proxy-bypass-blocklist/blob/main/LICENSE) | 3,632 |
| [HaGeZi's DynDNS - guards against dynamic DNS abuse!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/dyndns.txt) | [github.com/hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) | 1,909 |
| [HaGeZi's Badware Hoster - guards against malicious hosting services!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/hoster.txt) | [github.com/hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) | 1,399 |
| [Stalkerware Indicators List](https://raw.githubusercontent.com/AdguardTeam/HostlistsRegistry/refs/heads/main/filters/security/filter_31_StalkerwareIndicatorsList/filter.txt) | [github.com/AssoEchap/stalkerware-indicators](https://github.com/AssoEchap/stalkerware-indicators) | adblock | [CC BY 4.0](https://github.com/AssoEchap/stalkerware-indicators#license) | 929 |
| [HaGeZi's TikTok Tracker - blocks built-in trackers from devices, apps, and OSes!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.tiktok.txt) | [github.com/hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) | 548 |
| [HaGeZi's OPPO & Realme Tracker - blocks built-in trackers from devices, apps, and OSes!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.oppo-realme.txt) | [github.com/hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) | 515 |
| [HaGeZi's Xiaomi Tracker - blocks built-in trackers from devices, apps, and OSes!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.xiaomi.txt) | [github.com/hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) | 413 |
| [HaGeZi's Microsoft Tracker - blocks built-in trackers from devices, apps, and OSes!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.winoffice.txt) | [github.com/hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) | 407 |
| [HaGeZi's Amazon Tracker - blocks built-in trackers from devices, apps, and OSes!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.amazon.txt) | [github.com/hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) | 382 |
| [HaGeZi's Samsung Tracker - blocks built-in trackers from devices, apps, and OSes!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.samsung.txt) | [github.com/hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) | 200 |
| [HaGeZi's Huawei Tracker - blocks built-in trackers from devices, apps, and OSes!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.huawei.txt) | [github.com/hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) | 148 |
| [HaGeZi's Apple Tracker - blocks built-in trackers from devices, apps, and OSes!](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.apple.txt) | [github.com/hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) | adblock | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE) | 100 |
<!-- sources:end -->

## How it works

A [GitHub Action](.github/workflows/update-blocklist.yml) builds the list:

- **When:** daily at 06:00 UTC, on every push to `main` that changes `configuration.json`, `exclusions.txt`, `scripts/update_stats.py` or the workflow, and manually via **Actions → Update blocklist → Run workflow**.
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
- **Source Repo:** the table derives the repo link from a `raw.githubusercontent.com` source URL. For other hosts, add the project page to `REPO_OVERRIDES` in [`scripts/update_stats.py`](scripts/update_stats.py). The displayed source link and license can be overridden there too (`LINK_OVERRIDES`, `LICENSE_OVERRIDES`).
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
