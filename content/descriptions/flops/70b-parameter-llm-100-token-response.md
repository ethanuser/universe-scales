---
dimension: flops
subject_key: scenario:70b-llm-100-token-response-flops
content_status: curated
---

A 100-token reply from a dense 70-billion-parameter [language model](https://arxiv.org/abs/2307.09288) would need about 14 trillion operations per second to finish decoding in one second. A typical model generates these chunks of text in order, using earlier ones to pick the next. The arithmetic target alone gives little indication of whether the machine can keep that pace for a single reply.
