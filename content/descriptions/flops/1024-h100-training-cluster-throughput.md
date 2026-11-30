---
dimension: flops
subject_key: scenario:1024-h100-training-cluster-throughput
content_status: curated
---

The combined peak of 1,024 H100 GPUs is about one exaflop per second for dense [bfloat16](https://cloud.google.com/blog/products/ai-machine-learning/bfloat16-the-secret-to-high-performance-on-cloud-tpus) matrix arithmetic. In a training job those GPUs can work on different parts of the task, but they also have to exchange updates and sometimes wait for one another. The sum gives a ceiling for this arithmetic mode before any of that coordination is counted.
