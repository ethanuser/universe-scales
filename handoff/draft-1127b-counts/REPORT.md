# Counts anchor audit, 2026-11-27

This scoped pass revises eleven already displayed Counts observations whose prose or source notes needed clearer definitions. All 83 raw records, subject keys, numeric values, and display selections are retained; one materially misleading canonical name was corrected. No entries were added or deleted. These are drafts, not owner-reviewed plaques.

## Revised anchors

- **1080p frame:** replaced a general secondary reference with ITU-R BT.709-6. The count is explicitly 1,920 active samples × 1,080 active lines = 2,073,600 positions per frame.
- **2×2 Rubik's Cube:** gives the count as 7! corner permutations × 3^6 independent twists = 3,674,160, with whole-cube orientation identified. Constrained twists and rotation-equivalent views are not extra reachable states.
- **15-puzzle:** states 16!/2 = 10,461,394,944,000 configurations from one solvable start. This counts boards, not slide histories; the other parity class is unreachable by legal slides.
- **Legal chess positions:** replaces Wikipedia with John Tromp's random-sampling estimate, corroborated by Peter Österlund's Texel legality checks: (4.82 ± 0.03) × 10^44 at 95% confidence. The plaque distinguishes legal, reachable board positions from sequences of moves.
- **Shannon number:** links Shannon's 1950 article. Its approximately 10^120 comes from a rough game-tree branching/length model (about 32 choices and 40 moves per side), not a count of unique positions or an exact census of all chess games.
- **Observable-universe stars:** retains 10^23 and its display, but now says it is the geometric midpoint of ESA's illustrative 10^22–10^24 range, not an independently measured total or statistical mean.
- **Milky Way stars:** preserves the approximate 10^11 benchmark and identifies it as a population estimate, not a complete Gaia census.
- **Bright stars:** renames the materially misleading “Naked-eye stars” label to “Yale Bright Star Catalogue entries at V ≤ 6” while preserving its subject key and value. The plaque explains that 5,080 is a catalog cut, not a count of stars simultaneously visible to a person.
- **World population:** calls 8,231,613,000 the UN medium-variant mid-2025 projection rather than a one-day headcount; the raw value type is now derived.
- **YouTube uploads:** clarifies that 20 billion is the company's April 2025 “over” threshold for cumulative uploads, including Shorts and podcasts, not an exact count of currently available videos.
- **King James Bible words:** pins the total to a Project Gutenberg edition and the existing explicit body-text/tokenization rule; this is not a universal count across editions.

## Scope and verification

No molecular, DNA/protein, pathogenic-biology, or harmful-cryptography records were edited. No arbitrary bit-field examples or duplicate variants were added. The former broad Counts pass's baryon, relic-particle, Go, SHA, elliptic-curve, mole, Sudoku, and card-ordering entries were left untouched. No benchmark tests, configuration, generated exports, build artifacts, or Git state were changed by this pass.

Checks: raw JSON parses; all eleven targeted records remain present and display-eligible with stable subject keys and values; each has a plaque over 200 characters; `git diff --check` passes. No rebuild or test suite was run, per scope.

## Sources consulted

- [ITU-R BT.709-6](https://www.itu.int/rec/R-REC-BT.709-6-201506-I/en)
- [Jaap Scherphuis, Mini Cube](https://www.jaapsch.net/puzzles/cube2.htm)
- [Johnson and Story, 15-puzzle parity result](https://sites.math.rutgers.edu/~zeilberg/math436/15puzzle.pdf)
- [John Tromp, ChessPositionRanking estimate and methodology, with Peter Österlund's legality validation](https://github.com/tromp/ChessPositionRanking)
- [Claude Shannon, “Programming a Computer for Playing Chess” (1950)](https://web.stanford.edu/class/sts145/Library/shannon1950.pdf)
- [ESA, stellar-population estimates](https://www.esa.int/articles/about-us/directorates/science/how-many-stars-are-there-in-the-universe)
- [Yale Bright Star Catalogue through CDS VizieR](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=V/50)
- [UN World Statistics Pocketbook 2025](https://unstats.un.org/UNSDWebsite/publications/pocketbook/world-stats-pocketbook-2025.pdf) and [World Population Prospects 2024](https://population.un.org/wpp/)
- [YouTube, twentieth-anniversary upload threshold](https://blog.youtube/news-and-events/happy-birthday-youtube-20/)
- [Project Gutenberg ebook 10](https://www.gutenberg.org/ebooks/10)
