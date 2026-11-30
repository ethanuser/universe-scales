---
dimension: flops
subject_key: entity:flops:google-tpu-v3
content_status: curated
---

A single TPU v3 chip has a peak rate of 123 trillion operations per second in [bfloat16](https://cloud.google.com/blog/products/ai-machine-learning/bfloat16-the-secret-to-high-performance-on-cloud-tpus). Its dedicated units multiply blocks of numbers together, an operation that dominates much of neural-network training. Google connects up to 1,024 of the chips in a pod, so one installation has an arithmetic ceiling roughly a thousand times that of one chip.
