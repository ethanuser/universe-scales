# Fact sheets for five Length items (pilot)

You gather and verify data for a science-scale website (Universe Scales). Another model writes
the prose from your fact sheets, and every sentence it writes must trace back to a fact you
supply, so be complete and exact. Rigor matters more than speed.

Items (current text, value in meters and stored source are in `current.json` in this folder):
Planck Length, Quark, Weak Force Range, Tau Compton Wavelength, Proton Radius.

For each item write `facts/<slug>.json` (slug: lowercase, hyphens, e.g. `planck-length.json`) with:

```json
{
  "item": "Planck Length",
  "value_check": { "stored_value_m": 1.616255e-35, "agrees": true, "best_value_m": 1.616255e-35,
                   "uncertainty": "...", "note": "what the value is, which definition, any caveat" },
  "citations": [
    { "id": 1, "tier": "standard|review|primary|report|reference|encyclopedia|news",
      "publisher": "NIST", "year": 2024, "title": "...",
      "url": "exact place: a PDF with #page=N, or a page with #:~:text=...",
      "locator": "Table 3, p. 12 / section 4.2 / the 'plkl' entry",
      "quote": "verbatim words copied from the source (max ~30 words), or omit",
      "figure": "the figure taken, in your words, when no verbatim quote fits" }
  ],
  "derivation": [ "LaTeX lines (KaTeX/MathJax syntax, no $), each input tagged with its citation like 1.054571817^{[1]}" ],
  "facts": [ { "claim": "one plain-language fact usable in prose", "citations": [1], "support": "where in the source it is said" } ],
  "assumptions": [ "definitions or conventions the value depends on" ],
  "interactive_ideas": [ { "idea": "...", "shows": "meaning, mechanism or variability (NOT the item's size; the site already shows size and comparison)", "facts": [ "claim indices or citation ids it relies on" ] } ],
  "unreachable": [ "URLs that refused automated access, and what you used instead" ]
}
```

Rules:
- Prefer the most trustworthy source for each fact: CODATA/NIST and BIPM for constants, the
  Particle Data Group (PDG) Review of Particle Physics for particle properties, peer-reviewed
  papers (journal or arXiv with the journal reference) for measurements, then textbooks and
  agency or university pages. Use Wikipedia only to find primary sources, never as a citation.
- Open every source you cite and copy quotes verbatim. Point the URL at the exact page or table.
  If a site refuses automated access, say so in `unreachable` and use another source; never
  disguise your client to get around a refusal.
- 6 to 10 facts per item, each sourced: what the quantity is, how it is defined or measured,
  the current best value with uncertainty, and two or three vivid but strictly true hooks
  (history, a measurement controversy, a consequence). Flag anything contested.
- The derivation shows how the stored meters value follows from the sources (unit conversions
  included), with the numbers that appear in the sources.
- Proton Radius: cover the "proton radius puzzle" (muonic hydrogen vs electron scattering) and
  its current status per CODATA 2018/2022. Quark: the stored value is an upper limit on an
  effective quark radius from HERA (ZEUS); find the paper. Weak Force Range: explain how it
  follows from the W boson mass (reduced Compton wavelength hbar/(m_W c)). Tau Compton
  Wavelength: say whether the stored value is h/(mc) or hbar/(mc), with CODATA values.
- Only write files inside this folder. Finish with a short summary of anything you could not
  verify.
