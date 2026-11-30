---
dimension: information-rate
item_name: PCI Express 6.0 x16
summary_short: A sixteen-lane PCIe 6.0 link has up to 118 GB/s in one direction for transaction packets.
content_status: curated
---

PCIe 6.0 uses [four-level signaling](https://pcisig.com/pci-express-6.0-specification), packing two bits into each symbol. It sends 256-byte blocks called flits, with room for 236 bytes of transaction packets in each block. Across sixteen lanes, that gives packets and their headers up to 118 gigabytes per second in either direction. The other bytes in each flit help manage the link and detect or correct errors.
