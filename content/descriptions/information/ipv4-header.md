---
dimension: information
item_name: "IPv4 header"
summary_short: "The minimum IPv4 header takes 20 bytes before packet data."
content_status: curated
---

An IPv4 packet starts with at least 20 bytes of addressing and delivery information. The header holds two 32-bit addresses and a [time to live](https://www.rfc-editor.org/rfc/rfc1812#section-5.3.1) field that routers reduce as they forward it. Those 20 bytes are the minimum overhead even for a packet that carries just one byte of data.
