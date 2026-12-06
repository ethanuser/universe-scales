# Information draft pass

Promoted the 30 assigned Information entries from Stub to Draft by writing a plaque for each in `content/descriptions/information/` and adding a source locator and measurement basis in `dataset/raw/curated/information.json`. Information now has 34 Draft items out of 54 displayed and reads as In progress. The four additions fill gaps below the UUID and between the LTO-9 tape and the YouTube upload estimate. All 50 existing display IDs were preserved.

## Value corrections

All values are in bytes. The genome figures use two bits per resolved sequence position, before rounding to whole bytes. For double-stranded DNA, one strand specifies its complement.

| Item | Old | New | Evidence and basis |
| --- | ---: | ---: | --- |
| 80x25 text screen | 2,000 | 4,000 | One character byte and one attribute byte for each of 2,000 cells on the original IBM PC monochrome adapter. [IBM PC Technical Reference](https://bitsavers.trailing-edge.com/pdf/ibm/pc/pc/6025008_PC_Technical_Reference_Aug81.pdf) |
| Human mitochondrial genome | 4,142.25 | 4,142 | 16,568 actual base pairs in the revised Cambridge Reference Sequence. Position 3107 is a numbering placeholder. [NIST, Chapter 14 and Table 14.3](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908011) |
| Escherichia coli genome | 1,150,000 | 1,160,413 | 4,641,652 base pairs for laboratory strain K-12 MG1655. [NCBI RefSeq NC_000913.3](https://www.ncbi.nlm.nih.gov/nuccore/NC_000913.3) |
| Yeast genome | 3,025,000 | 3,017,831.5 | 12,071,326 base pairs on the 16 S288C nuclear chromosomes. [NCBI R64 assembly](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000146045.2/) |
| C. elegans genome | 25,000,000 | 25,068,151.75 | 100,272,607 base pairs on six nuclear chromosomes. [NCBI WBcel235 assembly](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002985.6/) |
| Fruit fly genome | 35,000,000 | 35,638,375 | 142,553,500 resolved nuclear bases, including unplaced nuclear scaffolds. [NCBI Release 6 assembly](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001215.4/) |
| Rice genome | 107,500,000 | 93,419,350.25 | 373,677,401 resolved nuclear bases in the Nipponbare reference, including unplaced nuclear scaffolds. [NCBI IRGSP-1.0 assembly](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001433935.1/) |

For the last two figures, NCBI Datasets reports the resolved count as `assembly_stats.atgc_count`. The Yeast and C. elegans figures use `assembly_stats.total_sequence_length` for the nuclear assembly. The SARS-CoV-2 figure still derives from 29,903 nucleotides. Its metadata now identifies RNA and the original reference isolate. [Wu et al.](https://pmc.ncbi.nlm.nih.gov/articles/7094943/)

## New entries

| Item | Bytes | Evidence and basis |
| --- | ---: | --- |
| One ASCII character | 0.875 | Seven packed bits before byte padding. [RFC 20](https://www.rfc-editor.org/rfc/rfc20) |
| Grinning face emoji in UTF-8 | 4 | Four bytes for U+1F600. [Unicode character chart](https://www.unicode.org/Public/UCD/latest/charts/nameslist/1f600/), [RFC 3629](https://www.rfc-editor.org/rfc/rfc3629#section-3) |
| AWS Snowball Edge 210 TB | 210,000,000,000,000 | Usable storage for the model AWS introduced in 2023. [AWS announcement](https://aws.amazon.com/blogs/aws/new-snowball-edge-storage-optimized-devices-with-more-storage-and-bandwidth/) |
| LHC collision data on tape in 2012 | 27,000,000,000,000,000 | 27 decimal petabytes in CERN's end-of-year report. [CERN, 21 December 2012](https://home.cern/another-vintage-year/) |

Both Information selection targets are 54 so the four additions appear alongside the original 50. The other three existing observations remain outside the display set.

## Sources and conventions

- Network and format widths come from the RFCs for UUID, IPv4, IPv6 and IP over Ethernet, FIPS 180-4 for SHA-256 and SHA-512, 3GPP for SMS and DENSO WAVE for QR. The tweet represents 280 single-weight ASCII characters saved as UTF-8. Character weights and byte lengths can differ. [RFC 9562](https://www.rfc-editor.org/rfc/rfc9562), [RFC 791](https://www.rfc-editor.org/rfc/rfc791), [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200), [RFC 894](https://www.rfc-editor.org/rfc/rfc894), [NIST FIPS 180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final), [ETSI TS 23.040](https://www.etsi.org/deliver/etsi_ts/123000_123099/123040/17.03.00_60/ts_123040v170300p.pdf), [DENSO WAVE capacity table](https://www.qrcode.com/en/about/versionPage/versionPage31_40.html), [X counting rules](https://docs.x.com/fundamentals/counting-characters)
- The punched card is an 80-byte single-byte text equivalent. Apollo's 73,728 bytes count the parity bit in each 16-bit stored word. Its data and program bits alone amount to 69,120 bytes. The floppy uses formatted sector capacity, and the Zip 100 uses Iomega's nominal decimal capacity. [IBM PUNCH](https://www.ibm.com/docs/en/hla-and-tf/1.6.0?topic=statements-punch-instruction), [Draper Laboratory report](https://www.ibiblio.org/apollo/Documents/a042186.pdf), [Microsoft disk formats](https://ftp.zx.net.nz/pub/Patches/ftp.microsoft.com/MISC/KB/en-us/75/131.HTM), [Iomega User’s Guide](https://lastin.dti.supsi.ch/VET/disks/Iomega-ZIP/Iomega-ZIP-100-UG.pdf)
- Audio CD figures count stereo sample bytes. The MP3 represents the nominal audio stream over 300 seconds. The raw video figures use ITU-R picture dimensions with a specified packing of three 8-bit RGB channels. [Philips CD format history](https://www.philips.com/c-dam/corporate/research/technologies/cd/The-Emergence-of-the-Compact-Disc_v2.pdf), [Fraunhofer IIS MP3](https://www.iis.fraunhofer.de/en/ff/amm/consumer-electronics/mp3.html), [ITU-R BT.709-6](https://www.itu.int/rec/R-REC-BT.709/en), [ITU-R BT.2020-2](https://www.itu.int/rec/R-REC-BT.2020-2-201510-I/en)
- The remaining entries use NHGRI's DNA base-pair definition, published machine documentation for the Commodore 64 and Macintosh 128K, and Intel's small page size. Each entry's exact inputs and derivation are in the curated JSON and exported source trace. [NHGRI Base Pair](https://www.genome.gov/genetics-glossary/Base-Pair), [Commodore 64 User’s Guide](https://retro-bobbel.de/zimmers/cbm/c64/manuals/C64_User_Manual_1984_2nd_Edition.pdf), [Apple technical specifications](https://support.apple.com/en-us/112190), [Intel Software Developer’s Manual](https://www.intel.com/content/dam/support/us/en/documents/processors/pentium4/sb/25366821.pdf)

## Rebuild and checks

Rebuild from the worktree root.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension information
node scripts/build_status.cjs
```

- Scoped rebuild and staged dry run passed. Both SQLite copies and both Information YAML copies matched. Independent calculations matched all 34 drafted values. The scope check also compared the 50 original display items and other dimensions’ JSON and SQLite observation rows to HEAD.
- `node --test tests/*.test.cjs tests/*.test.mjs` passed all 283 tests.
- Python unittest discovery ran 178 tests with one existing skip and no failures.
- `scripts/dataset/verify_dataset.py --skip-determinism`, `node scripts/build_status.cjs --check`, `scripts/bump_versions.py --check` and `git diff --check` passed.
- The description audit found zero issues across the 34 drafted entries. Its full Information run flagged the 20 pre-existing displayed Stubs for short descriptions.
- All 32 distinct source URLs and 30 inline link destinations returned successful HTTP responses.

## Models

This pass produced data and descriptions only.

## Open questions

- Decide whether to commission images for the four new entries.
- When the remaining genome Stubs are drafted, consider adopting the same practice of naming a reference assembly and documenting exactly which sequence positions its plotted value counts.
