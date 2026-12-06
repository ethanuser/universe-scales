# Information Rate bounded batch

Integration drafted the remaining six items and raised the display target to
58, preserving the existing items. PCIe 6.0 uses 236 transaction-packet bytes
per 256-byte flit, for 944 Gbit/s one way rather than the previous
1,008.25 Gbit/s. See [the integration ledger](../bulk-1126/REPORT.md).

Completed plaques for 20 previously open items in the requested Information
Rate focus. No Luna-specific request text or connected Luna tool was available
in this session, so the batch follows the 20-item scope stated in the task.
Subject keys, names and numeric values were preserved. Twenty existing
Wikipedia value-source links were replaced with
primary sources from ITU-T, IEEE, USB-IF, SATA-IO, VESA, HDMI, Apple Developer
and JEDEC. No already-drafted plaque was changed.

The plaques distinguish advertised or standards-defined maximum link rates
from useful application throughput. For Wi-Fi 5 and Wi-Fi 7, the catalog values
are theoretical PHY ceilings rather than measured household performance. The
DisplayPort notes distinguish signaling from coded payload: DP 1.2's four
5.4-Gbit/s lanes total 21.6 Gbit/s on the link and 17.28 Gbit/s after 8b/10b
coding; DP 2.1 UHBR20's 80-Gbit/s four-lane link leaves about 77.6 Gbit/s after
128b/132b coding. DDR4-3200 checks arithmetically: 3.2 billion transfers/s ×
8 bytes/transfer = 25.6 GB/s; × 8 bits/byte = 204.8 Gbit/s.

## Values

No value changes. The 20 catalog values agree with the selected official
standard/source figures at the precision represented in the catalog. The
description of the Bell 103, 2.5/25/50-Gigabit Ethernet, USB rates, HDMI,
DisplayPort, Thunderbolt and SATA rates treats them as nominal link or signaling
rates. The 802.11ac 6.93-Gbit/s and Wi-Fi 7 46-Gbit/s figures are theoretical
maximum configurations, not measured throughput.

## Remaining stubs

Six items remain open and were outside this batch: DDR5-6400 memory channel,
PCI Express 5.0 x16, 800 Gigabit Ethernet, PCI Express 6.0 x16, HBM2 memory
stack and HBM3 memory stack. The dimension now has 52 plaques for 58 curated
records.

## Scope and checks

Only `dataset/raw/curated/information-rate.json`,
`content/descriptions/information-rate/*.md`, and this report were edited. No
rebuild, staging, commit or generated-export changes were made.
