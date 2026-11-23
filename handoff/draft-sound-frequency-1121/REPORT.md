# Sound Frequency drafting

Promoted all 30 requested entries from Stub to Draft and added one sourced infrasound example. Sound Frequency now displays 37 items, 31 at Draft. All 36 existing display IDs still resolve to their original labels. The dimension introduction now explains that the scale includes reference pitches, hearing and equipment limits, features of recorded sounds, and physical comparisons. Each new plaque is in `content/descriptions/sound-frequency/`. The numeric references, source locators and calculation notes are in `dataset/raw/curated/sound-frequency.json`.

## Value changes

| Item | Previous (Hz) | Rebuilt (Hz) | Numeric basis |
| --- | ---: | ---: | --- |
| Power-line hum | 50 | 100 | ABB reports that a transformer with a 50 Hz supply has a 100 Hz acoustic fundamental. The core deforms twice per electrical cycle. [ABB Review, “The quiet life,” Core noise](https://resources.news.e.abb.com/attachments/published/49383/en-US/325B7AE737EA/ABB-SR-Transformers-121031.pdf) |
| Kick drum fundamental | 60 | 38.89 | Overtone Labs lists D-sharp 1 as a suggested fundamental for a 22-inch drum. Equal temperament at A4 = 440 Hz gives 38.89 Hz. The 58 Hz and 87 Hz columns in that row are head frequencies measured by the lugs. [Overtone Labs, Bass Drum Tuning](https://tune-bot.com/tunebottuningguide.pdf), [UNSW note frequencies](https://newt.phys.unsw.edu.au/jw/notes.html) |
| Dog whistle | 23,000 | 12,800 | This is the upper end of ACME’s stated 5,400–12,800 Hz range for its adjustable 535 whistle. [ACME 535 specifications](https://acmewhistles.ca/products/dog-whistles/535-silent-dog-whistle/) |

## Source choices

- Schumann resonance keeps the nominal 7.83 Hz as an electromagnetic comparison. The 20 Hz and 20 kHz hearing markers are conventional reference points. Audibility depends on level and, particularly near the upper edge, on the listener’s age. [NASA Schumann resonance slides](https://ntrs.nasa.gov/api/citations/20160005340/downloads/20160005340.pdf), [ISO 226](https://www.iso.org/standard/83117.html), [Young adult high-frequency threshold study](https://pubmed.ncbi.nlm.nih.gov/9728777/)
- The musical pitches record the named note, sounding octave and equal-temperament calculation. Concert A4 is the 440 Hz standard. The plaque for E7 identifies a high violin note documented in Prout’s orchestration treatise. [ISO 16](https://www.iso.org/standard/3601.html), [UNSW note frequencies](https://newt.phys.unsw.edu.au/jw/notes.html), [Prout’s violin range figure](https://timbreandorchestration.org/treatises/figures/prout/volume-1/chapter-iii)
- The 14 Hz elephant point rounds the mean of individual call peaks for the smaller male maturity group. The 20 Hz whale point is the upper end of the third unit of the Antarctic Z-call. The 300 Hz frog point is the upper end of a low spectral peak in the American bullfrog’s advertisement call, whose repetition rate is near 100 Hz. The 500 Hz dog bark is a representative value inside the study’s 401–531 Hz low-pitch group. [Stoeger and Baotic, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4897791/), [Antarctic blue whale acoustic analysis](https://doi.org/10.3389/fmars.2021.671145), [Schwartz and Simmons on bullfrog calls](https://webpage.pace.edu/jschwartz2/schwartz_encoding_of_a_spectrally-complex.pdf), [Jégh-Czinege et al. on dog barks](https://real.mtak.hu/149699/1/Jegh-CzinegeFaragoPongracz-2019-Bioacoustics.pdf)
- The 600 Hz mosquito buzz represents a male yellow fever mosquito in Cator et al. The 4.5 kHz cricket point is the dominant frequency of one Arizona long-chirp field cricket recording, and 7 kHz marks the approximate upper end of the range reported for most domestic canary song syllables. [Cator et al.](https://pubmed.ncbi.nlm.nih.gov/19131593/), [Orthopterists’ Society recordings](https://www.orthsoc.org/sina/499a.htm), [Canary song production study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4083689/)
- The speaking fundamentals keep the rounded 120 Hz and 210 Hz adult examples. The 6 kHz sibilant point rounds the 6,133 Hz spectral mean for American English “s” and “z.” [Traunmüller and Eriksson](https://resources.ling.su.se/hartmut/f0_m%26f.pdf), [Jongman, Wayland and Wong, Table I](https://kuscholarworks.ku.edu/server/api/core/bitstreams/9d82b21d-4d9d-434e-a233-43d0f2472146/content)
- The 80 Hz crossover is a named Denon receiver setting. The 3.1 kHz smoke alarm tone comes from Bruck and Thomas’s waking experiments. The 3.4 kHz telephone edge is the upper end of the ITU narrowband digital handset band. [Denon crossover manual](https://manuals.denon.com/avcx3800h/eu/en/GFNFSYitmloggd.php), [Bruck and Thomas, p. 406](https://publications.iafss.org/publications/fss/9/403), [ITU-T P.310](https://www.itu.int/ITU-T/recommendations/rec.aspx?lang=en&rec=9733)

## Addition

Chelyabinsk meteor infrasound anchors the low end with a measured pressure oscillation. The 2013 fireball had a mean dominant frequency of 0.025 Hz in the network analysis, corresponding to about 40 seconds per cycle. The entry adds data and prose. [Pilger et al., section 2](https://www.osti.gov/servlets/purl/1367155)

## Rebuild and checks

This batch has no model, image, or audio asset changes. Rebuild the data and status with:

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension sound-frequency
node scripts/build_status.cjs
```

- Node suite passed all 285 tests. Python suite ran 185 tests with one existing skip.
- Dataset verification passed with `--skip-determinism`. A scoped comparison against the original worktree verified all 36 display IDs, the 31 descriptions and source traces, the three value changes, the six untouched items, matching frontend and deployment YAML, and unchanged out-of-scope SQLite and JSON observation records.
- The content audit reports six short descriptions, all existing stubs outside this batch. All 31 new descriptions pass the audit.
- Completeness, cache-version and whitespace checks passed.

## Open questions

The six remaining stubs are Quartz watch crystal, Ultrasonic cleaner, Bat echolocation, Dolphin clicks, Fish-finder sonar, and Medical ultrasound. A later pass can decide whether to keep the watch crystal as a mechanical comparison and which species, equipment or operating mode the higher-frequency points should represent.
