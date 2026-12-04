---
dimension: information-rate
item_name: PCI Express 6.0 x16
summary_short: A sixteen-lane PCIe 6.0 link has up to 118 GB/s in one direction for transaction packets.
content_status: curated
---

PCIe 6.0 uses [four-level signaling](https://pcisig.com/pci-express-6.0-specification), so each symbol carries two bits. It groups traffic into 256-byte blocks called flits, with space for 236 bytes of transaction packets in each block. Across sixteen lanes, a fully occupied packet region gives up to 118 gigabytes per second in one direction, including packet headers. The remaining bytes manage the link and detect or correct errors.
