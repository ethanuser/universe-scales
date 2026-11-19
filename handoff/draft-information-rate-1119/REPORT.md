# Information Rate draft batch

All 30 requested entries now meet the site's Draft criteria. Each has a short
Markdown plaque, a primary value source, and a locator in the structured
source trace. The plaques explain what the displayed rate counts, including
wire signaling, encoded media, packet payload, and fixed-width DNA sequence
symbols. The dimension now displays 52 entries, 32 at Draft. All 50 previous
display IDs are retained.

## Existing value changes

| Entry | Old (bit/s) | New (bit/s) | Source and basis |
| --- | ---: | ---: | --- |
| DNA replication fork | 2,000 | 1,306 | A measured mean replaces the generic bacterial estimate. Pham et al. report 653 ± 9 nucleotide positions/s (mean ± SEM) for one fork in growing E. coli K-12 eCOMB at 37 °C. The conversion assigns two bits per position and counts each base pair once. [Pham et al., Figure 4D](https://kowalczykowskilab.ucdavis.edu/PDF_files/Pham%20et%20al.,%202013,%20Mol%20Microbiol%2090,%20584-596.pdf) |
| Bluetooth 1.2 payload | 721,000 | 723,200 | The v1.2 DH5 row gives 723.2 kbit/s forward and 57.6 kbit/s reverse in asymmetric mode. The forward figure counts packet payload. [Bluetooth Core Specification v1.2, Vol. 2, Part B, Table 6.9](https://www.btnode.ethz.ch/pub/uploads/Documentation/BT_Core_v1_2.pdf) |
| DVD-Video stream | 9,800,000 | 10,080,000 | The combined standard-definition playback limit includes picture, sound and subtitles. The video-only ceiling is 9.8 Mbit/s. [Apple DVD Studio Pro 4 User Manual](https://www.manualsdir.com/manuals/548379/apple-dvd-studio-pro-4.html?page=40) |
| Blu-ray Disc | 54,000,000 | 36,000,000 | Panasonic lists 36 Mbit/s at the specified 1× disc data-transfer speed. [Panasonic Blu-ray Disc specifications](https://docs.connect.panasonic.com/blu-ray_disc/) |

The other 26 requested rates retain their numbers. ADSL stays at 8 Mbit/s as
the published downstream rating of a named first-generation USRobotics
SureConnect modem. Group 3 fax stays at 9,600 bit/s for V.29 mode. The nanopore
rate stays at 900 bit/s as a two-bit encoding of the sequence from one active
Oxford Nanopore R9.4 pore at 450 bases/s. The CD rate is now recorded as derived
from the two channels, sample rate and bit depth. Teletype and MIDI likewise
show their conversion from binary baud rates. The catalog records the value
sources and locators for every draft. [Structured sources](../../dataset/raw/curated/information-rate.json)

## Added examples

| Entry | Value (bit/s) | Source and basis |
| --- | ---: | --- |
| Opus stereo music | 128,000 | Representative operating point at the top of the RFC's 64–128 kbit/s starting range for fullband stereo music with 20 ms frames. [IETF RFC 6716 §2.1.1](https://datatracker.ietf.org/doc/html/rfc6716#section-2.1.1) |
| Psyche laser video downlink | 267,000,000 | Demonstrated downlink from 31 million km on December 11, 2023. [NASA demonstration results](https://www.nasa.gov/missions/psyche-mission/nasas-optical-comms-demo-transmits-data-over-140-million-miles/), [JPL test report](https://www.jpl.nasa.gov/news/nasas-tech-demo-streams-first-video-from-deep-space-via-laser/) |

## Rebuild and verification

No images or models were part of this batch. Rebuild the dataset and status from
the worktree root with these commands.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension information-rate
node scripts/build_status.cjs
```

- Node suite passed all 283 tests. Python suite ran 178 tests with one skip.
- Corpus verification passed with `--skip-determinism`. That option avoids the
  verifier's full rebuild.
- The content audit passed all 32 edited plaques. The frontend status function
  classified each as Draft and the dimension as In progress.
- Scoped comparison confirmed all 50 original display IDs, exactly two new IDs
  and exactly four changes to existing values. The other 20 display items and
  observations outside Information Rate compare equal to the baseline. The JSON
  bundle, both frontend YAML copies and both SQLite copies agree on the
  displayed entries. SQLite integrity and foreign-key checks passed.
- Completeness, version references and `git diff --check` passed.

## Open questions

A future expansion could extend the slow end with WWVB at 1 bit/s and Voyager
interstellar telemetry at 160 bit/s per spacecraft. Trial selections with those
candidates displaced existing examples, so the display target only increased
for the two additions above. [NIST WWVB](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwvb),
[NASA Voyager](https://science.nasa.gov/mission/voyager/interstellar-science/)

The dimension still has 20 displayed stubs. Future curation can decide whether
to label measurement bases such as radio signaling and user payload directly
on the plot. This batch states the basis in each new plaque and its metadata.
