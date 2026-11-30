---
dimension: flops
subject_key: scenario:70b-llm-single-token-inference-flops
content_status: curated
---

To generate one [token](https://arxiv.org/abs/2211.05102) per second, a dense 70-billion-parameter language model needs roughly 140 billion floating-point operations per second for its main arithmetic. A token can be a word or a piece of one. For a single response, the processor also has to read a large collection of model weights for each new token, so memory speed can determine how fast the text appears.
