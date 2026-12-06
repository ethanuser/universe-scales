# Information Rate rigor audit

Audited all 58 displayed entries. All 58 are still Draft, with their display
IDs and names preserved. Revised 46 description files and updated 24
value-source URLs. Every entry has a source unit, a measurement basis and a
locator. The structured records retain the full per-item source ledger.
[Authoring records](../../dataset/raw/curated/information-rate.json)

The scale now distinguishes coded wire rates, radio physical-layer data rates,
Ethernet media-access rates, packet payload, media bit rates, theoretical
memory bandwidth and fixed-width DNA sequence equivalents. All rates use
decimal prefixes and eight bits per byte. The dimension introduction explains
why comparing these rates requires checking what each one counts.
[Dimension metadata](../../dataset/raw/config/dimensions.json), [NIST units reference](https://physics.nist.gov/cuu/Units/binary.html)

## Value changes

| Entry | Old (bit/s) | New (bit/s) | Evidence and calculation |
| --- | ---: | ---: | --- |
| Wi-Fi 7 | 46,000,000,000 | 23,060,000,000 | The revised benchmark is the theoretical PHY data rate of a single 320 MHz link. EHT-MCS 13 uses 3,920 data subcarriers, 12 coded bits per subcarrier and coding rate 5/6. Eight spatial streams and a 13.6 µs symbol give 23.0588235 Gbit/s, rounded to 23.06. Sixteen streams were considered for Wi-Fi 7 during development. [IEEE Std 802.11be-2024, §36.5.16](https://standards.ieee.org/ieee/802.11be/7516/), [Cisco technical guide on spatial streams](https://documentation.meraki.com/Wireless/Design_and_Configure/Architecture_and_Best_Practices/Wi-Fi_7_(802.11be)_Technical_Guide), [MathWorks EHT waveform reference](https://www.mathworks.com/help/wlan/ug/802-11be-waveform-generation.html) |

The other 57 values retain their published precision or previous rounding.

## Measurement and source decisions

- Bell 103 now uses Bell System's own 103A interface specification and is
  defined as up to 300 bit/s in each direction. Teletype counts 11 serial
  intervals per character, including parity and framing. T1 and E1 both run
  at 8,000 frames/s, with 193 and 256 bits per frame respectively. V.34
  explicitly labels 33.6 kbit/s as an optional ceiling. The 8 Mbit/s ADSL
  example now names the SureConnect 9001 modem and its downstream mode.
  [Bell 103A](https://bitsavers.trailing-edge.com/communications/westernElectric/modems/103A_Interface_Specification_Feb67.pdf),
  [Teletype 310B](https://bitsavers.trailing-edge.com/communications/teletype/33/310B_Vol_1_33_Teletypewriter_Sets_Technical_Manual_Sep74.pdf),
  [ITU-T G.704](https://www.itu.int/rec/T-REC-G.704/en),
  [ITU-T V.34](https://www.itu.int/rec/T-REC-V.34/en),
  [USRobotics SureConnect 9001](https://support.usr.com/support/9001/9001-ug/Standards%20and%20Protocols.html)
- Wi-Fi 5 keeps 6.93 Gbit/s as the rounded eight-stream VHT ceiling at
  160 MHz. Bluetooth 1.2 keeps the forward DH5 user-data rate of 723.2 kbit/s,
  with 57.6 kbit/s in the reverse direction. Ethernet rates from Fast Ethernet
  through 800 Gigabit Ethernet are nominal per-direction MAC rates. The
  plaques give representative links where the physical implementation
  helps explain the rate. [IEEE 802.11ac, Table 22-61](https://standards.ieee.org/ieee/802.11ac/4473/),
  [Bluetooth 1.2, Table 6.9](https://www.btnode.ethz.ch/pub/uploads/Documentation/BT_Core_v1_2.pdf),
  [IEEE Ethernet standard](https://standards.ieee.org/ieee/802.3/10422/),
  [IEEE 802.3df](https://standards.ieee.org/ieee/802.3df/11107/)
- HDMI, DisplayPort, USB and SATA headline rates count coded or nominal
  signaling as defined for each interface. DisplayPort 2.1 retains the
  80 Gbit/s four-lane UHBR20 rate and now gives VESA's 77.37 Gbit/s payload
  figure in the plaque. Thunderbolt 3 defines 40 Gbit/s in each direction
  for the bonded link shared by tunneled traffic.
  [HDMI rate history](https://www.hdmi.org/blog/detail/151),
  [VESA DisplayPort 2.1](https://vesa.org/press/vesa-releases-displayport-2-1-specification/),
  [VESA UHBR20 payload](https://vesa.org/featured-articles/vesa-releases-updated-displayport-alt-mode-spec-to-bring-displayport-2-0-performance-to-usb4-and-new-usb-type-c-devices/),
  [USB-IF 3.2](https://www.usb.org/usb-32-0),
  [SATA-IO Revision 3.0 FAQ](https://sata-io.org/sites/default/files/documents/SATA-Revision-3.0-FAQ-FINAL.pdf),
  [Intel Thunderbolt 3 Technology Brief](https://www.thunderbolttechnology.net/sites/default/files/Thunderbolt3_TechBrief_FINAL.pdf)
- The memory figures use 64 data bits for DDR4 and two 32-bit subchannels
  for one DDR5 module. HBM keeps the published peak of one named stack.
  PCIe 5.0 x16 uses one direction after 128b/130b coding. PCIe 6.0 x16
  uses one direction's 236 transaction-packet bytes per 256-byte flit,
  including transaction headers. The reported 64 GT/s corresponds to
  32 Gbaud with two bits per symbol. [Kingston DDR4 module](https://www.kingston.com/datasheets/KVR32N22S8_8.pdf),
  [Kingston DDR5 module](https://www.kingston.com/datasheets/KF564C32RW-16.pdf),
  [PCI-SIG PCIe 5.0 roadmap](https://pcisig.com/sites/default/files/files/PCI-SIG-Seamless_Transition_to_PCIe_5.0_in_System_Implementations_FINAL.pdf),
  [PCI-SIG PCIe 6.0 flit layout](https://pcisig.com/blog/evolution-pci-express-specification-its-sixth-generation-third-decade-and-still-going-strong),
  [Samsung HBM2 Flarebolt](https://semiconductor.samsung.com/news-events/tech-blog/high-bandwidth-memory-is-catching-on-for-data-intensive-computing/),
  [Samsung HBM3](https://semiconductor.samsung.com/dram/hbm/hbm3/)
- Philips' format history documents the audio CD basis. DVD represents the
  combined playback ceiling and Blu-ray represents nominal transfer at 1×.
  Opus is an example operating point for fullband stereo music. Psyche is the
  optical link rate in the December 11, 2023 test. The two DNA entries retain
  their two-bit-per-letter conversions for one active pore or one fork.
  [Philips CD format](https://www.philips.com/c-dam/corporate/research/technologies/cd/The-Emergence-of-the-Compact-Disc_v2.pdf),
  [Apple DVD Studio Pro 4 manual](https://www.manualsdir.com/manuals/548379/apple-dvd-studio-pro-4.html?page=40),
  [Panasonic disc rates](https://docs.connect.panasonic.com/blu-ray_disc/),
  [Opus RFC 6716](https://datatracker.ietf.org/doc/html/rfc6716#section-2.1.1),
  [JPL downlink test](https://www.jpl.nasa.gov/news/nasas-tech-demo-streams-first-video-from-deep-space-via-laser/),
  [Oxford Nanopore R9.4 chronology](https://nanoporetech.com/about/continuous-development-and-improvement),
  [Pham et al., Figure 4D](https://kowalczykowskilab.ucdavis.edu/PDF_files/Pham%20et%20al.,%202013,%20Mol%20Microbiol%2090,%20584-596.pdf)

## Images

All 58 entries have distinct original and thumbnail JPEGs. Replaced 50 legacy
pairs, including the unrelated grocery advertisement, logos, repeated cable
photos and the unreadable V.34 image. Added eight missing pairs. The 56
original diagrams are CC0 and depict rate-defining features schematically.
The other two pairs show a Teletype Model 33 ASR and the Psyche demonstration
at JPL. The manifest records the two photo sources, terms, input hashes and
every output hash. The full-size Psyche image and its thumbnail carry the JPL
credit. [Image credits](../../images/credits/information-rate.json)

Removing punctuation used to send both 2.5 and 25 Gigabit Ethernet to the same
filename. The chart, picker, editor and image tools now share the distinct
2.5 Gigabit Ethernet path. No 3D models changed.

## Rebuild

From the worktree root, using the repository's shared venv:

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension information-rate
node scripts/build_status.cjs
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_information_rate_images.py
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/bump_versions.py
```

The image builder downloads the two pinned photo originals. A local directory
containing them as `teletype-model-33.jpg` and
`psyche-laser-video-downlink.jpg` can be supplied with `--inputs`. Using
`--check` without the originals rebuilds the diagrams and checks the stored
photo-pair hashes offline.

## Verification

- Node suite passed 317 tests, including chart and editor image lookup for
  both Ethernet entries. Python suite ran 193 tests with one existing skip.
- Dataset verification passed with `--skip-determinism`. The scoped comparison
  against HEAD found the same 58 display IDs and names and exactly one changed
  value. YAML, JSON/JSONL and both SQLite copies agree. Unrelated JSONL records
  and SQLite observations and content matched HEAD. SQLite integrity and
  foreign-key checks passed.
- Source triage reported complete traces for all 58 entries. The description
  audit reported zero issues. Status, version references and `git diff --check`
  passed.
- All 58 image pairs passed readability checks and visual contact-sheet review.
  The builder's offline and staged-photo verification both passed.
- Asset verification passed for 285 GLBs and 295 exact-name matches.
  `model_lab.cjs audit` reached the known Chromium sandbox limit. macOS denied
  the browser's Mach port registration before the audit could render.

## Open questions

- Wi-Fi 7's simultaneous multi-link aggregate could be a separate benchmark
  if a named device or fully specified channel configuration is chosen.
- The dataset uses its existing `measured` type for direct standards and
  manufacturer figures. The qualifiers distinguish specification ceilings
  from measurements and examples, including Opus's recommended operating point.
