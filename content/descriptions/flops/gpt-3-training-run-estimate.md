---
dimension: flops
subject_key: entity:gpt3-training-flops-estimate
content_status: curated
---

Training the largest original GPT-3 model took an estimated 314 sextillion floating-point operations. Fitting that arithmetic into a single day would call for an average of 3.64 exaflops per second. During training, each [backward pass](https://www.deeplearningbook.org/contents/mlp.html) works out how to adjust the model’s weights, adding considerably more arithmetic than generating text with weights that are already set.
