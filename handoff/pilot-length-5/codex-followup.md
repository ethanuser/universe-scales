# Follow-up: proton radius table and sources for the interactive captions

Work only inside this folder. Do not edit `facts/` (another model is reading it); write to `extra/`.

1. `extra/proton-measurements.json`: one entry per key determination of the proton charge radius
   from 2010 to today, plus each CODATA recommended value (2010, 2014, 2018, 2022):
   `{ "label": "CREMA", "year": 2010, "value_fm": 0.84184, "sigma_fm": 0.00067,
      "method": "muonic | electron | hydrogen | codata", "citation": { same fields as in facts/ } }`
   Include at least: Mainz A1 (Bernauer 2010), CREMA 2010 and 2013, Beyer 2017, Fleurbaey 2018,
   PRad (Xiong 2019), Bezginov 2019, Grinin 2020, and CODATA 2010/2014/2018/2022. Copy each value
   and total uncertainty from the paper (if only stat and syst are given, combine in quadrature
   and add a "note"). Year = publication year. Exact locators (table, equation, page).

2. `extra/interactive-sources.json`: the site shows small interactive figures whose captions are
   in `extra/captions.txt` (one paragraph per figure: Planck length, weak force, tau, quark,
   proton). For every claim in each caption, give `{ "figure": "...", "claim": "...",
   "verdict": "ok | wrong | imprecise", "fix": "corrected wording if needed", "citation": {...} }`.
   Use review articles or textbooks for the heuristics (for example Hossenfelder 2013, Living
   Reviews in Relativity, on the black-hole argument behind a minimal length; a standard QFT or
   particle physics text for Compton wavelength and pair creation, and for the Yukawa range;
   the ZEUS paper for the quark radius limit and resolution).

Open every source you cite and copy quotes verbatim. Never disguise your client to get past a
refusal; list refusals in an "unreachable" array.
