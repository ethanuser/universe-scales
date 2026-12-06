# FLOPS draft and source audit

Promoted all 29 requested stubs to Draft and preserved their display IDs. Added four historical benchmarks to fill gaps below the CDC 6600, between the Cray-1 and Deep Blue, and around the teraflop and petaflop milestones. All 33 display entries have a museum plaque, a web source, a source locator and an identified rate. Four older records for the PlayStation 3 Cell, Blue Gene/L, RTX 3090 and Tianhe-2 are hidden and deprecated with their historical values intact.

The dimension introduction distinguishes measured benchmark results, theoretical hardware peaks and estimates for timed workloads. Hardware records identify the precision, workload and configuration when applicable. The large-system figures for Blue Gene/L, Tianhe-2, Summit, Fugaku and Frontier all use dated Linpack results. The 1,024-GPU training cluster value sums the dense BF16 Tensor Core peak of each H100 SXM5.

The chart now expresses the three AI workload examples as throughput requirements. The two inference estimates use one-second decode targets and retain their numerical positions. The GPT-3 entry uses a hypothetical one-day target and records the published training total of about 3.14 × 10²³ FLOP in the metadata. The three labels now show the target durations. Existing links that use the original label in the `?item=` parameter need the updated label.

## Value audit

The current column gives FLOP/s. The previous column gives the stored value, which was a count of operations for the three AI workload examples marked with an asterisk. Fifteen existing stored values changed. The rows with a dash in the previous column are additions. Derivations and unit conversions are recorded in `dataset/raw/curated/flops.json`.

| Entry | Previous | Current (FLOP/s) | Source figure | Measurement | Source and locator |
| --- | ---: | ---: | --- | --- | --- |
| CDC 6600 | `3000000` | `3000000` | 3 million floating-point operations per second | Historical nominal floating-point rate | [Los Alamos Bradbury Science Museum, CDC 6600 exhibit video description](https://www.youtube.com/watch?v=TRuAq039yN8) |
| Cray-1 | `160000000` | `160000000` | 160 MFLOP/s | Theoretical peak | [HPC at NCAR, The Cray-1A, operating specifications of serial number 3](https://cray-history.net/wp-content/uploads/2022/01/HPC-at-NCAR-Past-Present-and-Future.pdf) |
| Deep Blue | `1.138e+10` | `1.138e+10` | 11.38 GFLOP/s | Linpack Rmax | [TOP500, June 1997, rank 259, Rmax](https://top500.org/lists/top500/list/1997/06/?page=3) |
| A Raspberry Pi 4 | `1.5e+10` | `1.35e+10` | 13.5 GFLOP/s | Measured Linpack throughput | [Vincent Weaver research group, Raspberry Pi-4B (4GB), 64-bit kernel and userspace, row 5](https://web.eece.maine.edu/~vweaver/group/green_machines.html) |
| An Intel Core i9 CPU core | `1e+11` | `1.632e+11` | 5.10 GHz P-core max turbo | Theoretical FP32 vector peak | [Intel i9-12900K CPU Specifications, Performance-core Max Turbo Frequency](https://www.intel.com/content/www/us/en/products/sku/134599/intel-core-i912900k-processor-30m-cache-up-to-5-20-ghz/specifications.html) |
| 70B-parameter LLM single-token inference (1 s target) | `1.4e+11`* | `1.4e+11` | About 2 FLOP per active non-embedding parameter per forward token | Estimated arithmetic rate for a one-second decode target | [Kaplan et al., Scaling Laws for Neural Language Models, equation (2.2) and Table 1](https://arxiv.org/pdf/2001.08361#page=7) |
| PlayStation 3 Cell processor | `2.048e+11` | `1.792e+11` | 25.6 GFLOP/s per SPE, seven enabled | Theoretical FP32 peak of enabled SPEs | [Kurzak et al., The PlayStation 3 for High-Performance Scientific Computing, pp. 84–85](https://www.netlib.org/utk/people/JackDongarra/PAPERS/186_2008_the-playstation-3-for-high-performance-scientific-computing.pdf) |
| An Apple M2 GPU | `3.6e+12` | `2.24e+12` | 2.24 TFLOP/s | Measured FP32 matrix multiplication | [Hübner et al., Apple vs. Oranges, Table 3 and §5.2 Computational Performance](https://arxiv.org/pdf/2502.05317) |
| A PlayStation 5 GPU | `1.03e+13` | `1.03e+13` | 10.3 TFLOP/s | Theoretical GPU peak | [Sony, PS5 Hardware Technical Specs, GPU row](https://blog.playstation.com/2020/03/18/unveiling-new-details-of-playstation-5-hardware-technical-specs/) |
| Apple M1 Max | `1.04e+13` | `1.04e+13` | 32 GPU cores (M1 Max), 2.6 TFLOP/s from 8 GPU cores (M1) | Estimated theoretical GPU peak | [Apple M1 Pro and M1 Max announcement, M1 Max GPU configuration](https://www.apple.com/newsroom/2021/10/introducing-m1-pro-and-m1-max-the-most-powerful-chips-apple-has-ever-built/) |
| 70B-parameter LLM 100-token response (1 s target) | `1.4e+13`* | `1.4e+13` | About 2 FLOP per active non-embedding parameter per forward token | Estimated arithmetic rate for a one-second response target | [Kaplan et al., Scaling Laws for Neural Language Models, equation (2.2) and Table 1](https://arxiv.org/pdf/2001.08361#page=7) |
| An NVIDIA A100 | `1.95e+13` | `1.95e+13` | 19.5 TFLOP/s | Theoretical FP32 peak | [NVIDIA A100 data sheet, FP32 performance](https://images.nvidia.com/data-center/a100/a100-datasheet.pdf) |
| NVIDIA GeForce RTX 3090 | `3.56e+13` | `3.56e+13` | 35.6 TFLOP/s | Theoretical FP32 peak | [NVIDIA RTX Blackwell architecture whitepaper, Appendix A, peak FP32 comparison](https://images.nvidia.com/aem-dam/Solutions/geforce/blackwell/nvidia-rtx-blackwell-gpu-architecture.pdf) |
| An NVIDIA H100 | `6e+13` | `6.69e+13` | 66.9 TFLOP/s | Theoretical FP32 peak | [NVIDIA Hopper architecture whitepaper, Table 1, H100 SXM5, Peak FP32 row](https://resources.nvidia.com/en-us-hopper-architecture) |
| AMD Radeon RX 7900 XTX | `6.1e+13` | `6.14e+13` | 61.4 TFLOP/s | Theoretical FP32 vector peak | [AMD Graphics Specifications, Radeon RX 7900 XTX, FP32 vector column](https://www.amd.com/en/products/specifications/graphics.html) |
| An NVIDIA RTX 4090 | `8.26e+13` | `8.26e+13` | 82.6 TFLOP/s | Theoretical FP32 peak | [NVIDIA RTX Blackwell architecture whitepaper, Appendix A, peak FP32 comparison](https://images.nvidia.com/aem-dam/Solutions/geforce/blackwell/nvidia-rtx-blackwell-gpu-architecture.pdf) |
| AMD MI300X | `1.3e+14` | `1.634e+14` | 163.4 TFLOP/s | Theoretical FP32 vector peak | [AMD Instinct MI300X data sheet, peak performance table, FP32 Vector](https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/data-sheets/amd-instinct-mi300x-data-sheet.pdf) |
| AWS Trainium | `1.9e+14` | `1.9e+14` | 190 TFLOP/s | Theoretical FP16/BF16 peak | [AWS Neuron documentation, Trainium Architecture, Compute row](https://awsdocs-neuron.readthedocs-hosted.com/en/v2.26.1/about-neuron/arch/neuron-hardware/trainium.html) |
| Google TPU v4 | `2.75e+14` | `2.75e+14` | 275 TFLOP/s | Theoretical BF16 peak | [Google Cloud TPU v4, System architecture table, Peak compute per chip](https://docs.cloud.google.com/tpu/docs/v4) |
| IBM Blue Gene/L | `3.6e+14` | `2.806e+14` | 280.60 TFLOP/s | Linpack Rmax | [TOP500, November 2005, LLNL BlueGene/L, rank 1, Rmax](https://www.top500.org/lists/top500/list/2005/11/) |
| Google TPU v3 | `4.2e+14` | `1.23e+14` | 123 TFLOP/s | Theoretical BF16 peak | [Google Cloud TPU v3, System architecture table, Peak compute per chip](https://docs.cloud.google.com/tpu/docs/v3) |
| Tianhe-2 | `5.49e+16` | `3.38627e+16` | 33,862.70 TFLOP/s | Linpack Rmax | [TOP500, June 2013, rank 1, Rmax](https://www.top500.org/lists/top500/list/2013/06/) |
| 1024 H100 training cluster throughput | `6.144e+16` | `1.0131456e+18` | 989.4 TFLOP/s dense BF16 per H100 SXM5 | Sum of theoretical dense BF16 peaks | [NVIDIA Hopper architecture whitepaper, Table 1, H100 SXM5, dense BF16 Tensor Core peak](https://resources.nvidia.com/en-us-hopper-architecture) |
| Cerebras Wafer Scale Engine 2 | `1e+17` | `7.5e+15` | 7.5 PFLOP/s | Theoretical dense FP16 peak | [Cerebras Architecture Deep Dive, Compute section, dense FP16](https://www.cerebras.ai/blog/cerebras-architecture-deep-dive-first-look-inside-the-hw-sw-co-design-for-deep-learning) |
| Summit | `2e+17` | `1.486e+17` | 148.60 PFLOP/s | Linpack Rmax | [TOP500, June 2019, rank 1, Rmax](https://www.top500.org/lists/top500/list/2019/06/) |
| Fugaku | `4.42e+17` | `4.4201e+17` | 442.01 PFLOP/s | Linpack Rmax | [RIKEN, November 17, 2020 announcement, TOP500 LINPACK score](https://www.riken.jp/en/news_pubs/news/2020/20201117_2/index.html) |
| Frontier | `1.206e+18` | `1.206e+18` | 1,206.00 PFLOP/s | Linpack Rmax | [TOP500, Frontier, TOP500 List History, June 2024, Rmax](https://top500.org/system/180047/) |
| A future zettaflop-class machine | `1e+21` | `1e+21` | 1 ZFLOP/s | Hypothetical rate threshold | [BIPM, SI prefixes table, zetta (Z)](https://www.bipm.org/en/measurement-units/si-prefixes/) |
| GPT-3 training run estimate (1 day target) | `3.14e+23`* | `3.64e+18` | 3.64e3 PFLOP/s-days (about 3.14e23 FLOP) | Estimated average arithmetic rate for a hypothetical one-day run | [Brown et al., Language Models are Few-Shot Learners, Appendix D, Table D.1, GPT-3 175B](https://arxiv.org/pdf/2005.14165#page=46) |
| IBM 704 | — | `11900` | 84 µs per floating-point addition | Floating-point addition instruction rate | [Ballistic Research Laboratories, A Second Survey of Domestic Electronic Digital Computing Systems, IBM 704, arithmetic timings with storage access, printed page 173](https://ed-thelen.org/comp-hist/BRL2nd/I3.pdf) |
| Cray-2 | — | `1.41e+09` | 1.41 GFLOP/s | Linpack Rmax | [TOP500, CRAY-2/4-256, NASA Ames, June 1993, Linpack Performance (Rmax)](https://top500.org/system/167090/) |
| ASCI Red | — | `1.068e+12` | 1,068 GFLOP/s | Linpack Rmax | [TOP500, June 1997, Sandia ASCI Red, rank 1, Rmax](https://www.top500.org/lists/top500/list/1997/06/) |
| Roadrunner | — | `1.026e+15` | 1,026.00 TFLOP/s | Linpack Rmax | [TOP500, June 2008, Los Alamos Roadrunner, rank 1, Rmax](https://www.top500.org/lists/top500/list/2008/06/) |

The i9 estimate combines Intel’s 5.10 GHz P-core specification with its Golden Cove table for the two 256-bit fused multiply-add units. The M1 Max estimate scales Apple’s documented 2.6 TFLOP/s for the eight-core M1 GPU to 32 cores at equal throughput per core. The inference model size has a published example in Llama 2 70B. [Intel Optimization Reference Manual](https://cdrdv2-public.intel.com/821612/248966-Optimization-Reference-Manual-V1-050.pdf), [Apple M1 announcement](https://www.apple.com/newsroom/2020/11/apple-unleashes-m1/), [Llama 2 paper](https://arxiv.org/abs/2307.09288)

## Rebuild and checks

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension flops
node scripts/build_status.cjs
```

- Node passed all 285 tests. Python ran 189 tests with one skip.
- Dataset verification passed with `--skip-determinism`. The FLOPS content audit checked all 33 display entries with zero issues. Status, asset-version and whitespace checks passed.
- Verified the 33 exported values against the source figures or derivations, the 29 original display IDs, and matching site YAML, frontend YAML, dimension bundle and SQLite copies. SQLite integrity and foreign keys passed. The scoped build preserved unrelated dimension records in the shared JSON and SQLite files.
- No images or models were added or changed.

## Open questions

- The timed inference examples omit prompt processing and context-dependent attention. A future comparison could add a measured end-to-end hardware result at a fixed prompt length and batch size. The GPT-3 paper supplies estimated total pretraining work. The one-day target is an editorial choice, and a future operations-count scale could show the original budget directly.
- The M1 Max rate depends on the equal-throughput-per-core assumption. A published benchmark with a specified M1 Max configuration would give a measured comparison alongside the M2 result.
- The Bradbury Science Museum reports a nominal rate for the CDC 6600 without a test protocol. Historical instruction rates and arithmetic rates should be kept distinct if a more specific period benchmark is added.
