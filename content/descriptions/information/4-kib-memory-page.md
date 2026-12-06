---
dimension: information
item_name: "4 KiB memory page"
summary_short: "A standard small x86 memory page spans 4,096 bytes."
content_status: curated
---

A 4 KiB page is a common building block of [virtual memory](https://docs.kernel.org/admin-guide/mm/concepts.html). Page tables let a computer map a whole block of addresses to physical memory at once, sparing it from keeping a separate mapping for every byte. One block is about the size of the entire human mitochondrial reference sequence when that sequence is packed tightly.
