# Information Stub Plaques

Integration replaced the 3.2 Gbp rounded GRCh38 figure with the primary
T2T-CHM13 nuclear assembly span (3,054,815,472 bp). The three already existing
benchmarks move from 800,000,000 to 763,703,868 bytes (haploid), 1.60e9 to
1,527,407,736 bytes (diploid), and 1.312e19 to about 1.25e19 bytes (hypothetical
one copy per person using the UN's 8.2 billion estimate for 2024, not 2025).
An explicit BDA announcement confirms 100 GB, not gigabits, for the UHD disc.
These are refinements to the worker pass below, not new observations.

The rebuild exposed two more selected stubs. The bread wheat proxy now uses the
14.5 Gbp Chinese Spring IWGSC RefSeq v1.0 assembly span (3.625 GB instead of
4.25 GB); the axolotl proxy uses the 32.4 Gbp first-reference span in Table 1
of Nowoshilow et al. (8.1 GB instead of 8.0 GB). Both are idealized two-bit
estimates that treat gaps as if the bases there were known.

## Scope and result

Evaluated displayed records in `data/information.yaml` with `js/item-status.js:itemLevel` before editing. All 20 level-0 items received Markdown plaques and primary/official source links or documented source-backed scenario inputs. No numeric values changed. IDs were preserved. The ambiguous `Lungfish genome` label was narrowed to `Australian lungfish genome`: its 43-Gbp figure is the Australian species' cytometric haploid DNA-content estimate, not a universal lungfish value or the approximately 40-Gbp assembly length.

## Drafted items

- Raw 1080p30 and raw 4K60 video: ITU raster standards plus explicit 24-bit RGB, frame-rate and no-compression assumptions; pixel payload only.
- One hour of CD audio: fixed CD-DA sample rate, bit depth, channels and duration; uncompressed samples only.
- CD-ROM, DVD, single/dual-layer Blu-ray and UHD Blu-ray: ECMA/Blu-ray Disc Association capacities; nominal decimal bytes distinguished from binary display units and usable file payload.
- 1 TB microSDXC and LTO-9: Samsung product specification and HPE native capacity; decimal capacity, with LTO compression excluded.
- Maize, mouse, human haploid/diploid, Australian lungfish and `Paris japonica`: specified reference assemblies or cytometric genome-size estimates; compact two-bit storage is clearly marked as theoretical, not the assembly file size.
- GPT-3 daily text, annual YouTube uploads, daily YouTube TV viewing and all-human-DNA proxy: primary reporting/population source plus explicit bytes-per-word or bitrate/population inputs; estimates are identified as proxies, not observed stored data or traffic.

## Deferred

No audited displayed Stub was left without a draft. The values remain the pre-existing rounded catalog values; this pass did not revise them. In particular, human and mouse genome lengths remain rounded reference-scale approximations, and proxy scenarios remain dependent on their stated assumptions. The new descriptions are drafts, not owner-reviewed entries; rebuild the Information dimension before checking their frontend status.
