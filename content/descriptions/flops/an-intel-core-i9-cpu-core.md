---
dimension: flops
subject_key: scenario:flops:an-intel-core-i9-cpu-core
content_status: curated
---

One performance core of a Core i9-12900K can theoretically reach about 163 billion single-precision operations a second at its rated turbo clock. An [AVX2](https://cdrdv2-public.intel.com/821612/248966-Optimization-Reference-Manual-V1-050.pdf) instruction applies the same arithmetic to a group of values in one go, keeping several calculations in flight on one core. That rate depends on a stream of independent operations and on the core sustaining its turbo frequency.
