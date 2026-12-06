---
dimension: information
item_name: "IPv6 header"
summary_short: "The fixed IPv6 base header takes 40 bytes."
content_status: curated
---

The IPv6 base header uses 40 bytes, and its two addresses account for 32 of them. Each [IPv6 address](https://www.rfc-editor.org/rfc/rfc4291) takes as much space as a whole binary UUID. IPv6 keeps the base header the same size in every packet and puts optional information in extension headers that follow it, so 40 bytes is the starting cost.
