You review and write for Universe Scales, a site that places things on scales from the
Planck length to the observable universe. Below is a fact sheet gathered by another model for the
Length item "Tau Compton Wavelength", and the item's current description.

Step 1, review: check every citation, fact and derivation line in the sheet for accuracy against
your own knowledge of the physics and of the named sources. Mark each "ok", "wrong" (say what is
wrong) or "unclear". Be strict: a wrong number or a misattributed quote is "wrong".

Step 2, write the prose (the item's main description) from the sheet only:
- Follow the style guide below: a concise museum plaque, 3 to 5 sentences, about 70 to 120 words.
- Every factual claim must come from a fact marked ok in your review; add nothing from outside
  the sheet. Put the citation marker [^n] (the sheet's citation id) right after the sentence or
  clause the source supports, after punctuation, like "...across.[^1]". Several: "[^1][^2]".
- Do not restate the value's digits more than once; the page already shows the value.
- Plain words first; explain any technical term in context. At most one markdown link, only
  for a term worth a deeper look, and never to a cited source.
- Never use the middle dot or bullet characters. No em dashes.

Return JSON matching the schema.

STYLE GUIDE
# Description Style Guide

This guide is for the main item description shown in the tooltip or item panel. It is based on the strongest existing entries in `data/length.yaml`, which already capture much of the tone this project wants.

## Goal

Each description should read like a concise museum plaque:

- immediately intelligible to an average curious reader
- compact enough to scan quickly
- rich enough to teach one or two real ideas
- vivid enough to make the number feel situated on the scale

The main description is **not** the place for derivation notes, conversion details, or source bookkeeping. That belongs in the metadata section below.

Every finished description should earn its place on the page. If a sentence feels true but unsurprising, it probably needs to be sharper, more specific, or cut.

## Target Length

- Aim for **2 to 4 sentences**
- Usually stay around **55 to 110 words**
- Use a 1-sentence description only when the item is already extremely familiar and the scale placement is self-evident

## Core Structure

Most strong descriptions should do three jobs:

1. **Anchor the item on the scale**
   - Say what is being measured in a way that feels concrete.
   - Prefer the scale-relevant aspect, not a generic encyclopedia definition.

2. **Add one interesting fact, mechanism, or implication**
   - This is the “museum plaque” sentence.
   - Good options:
     - why the value matters
     - what physical process sets it
     - what makes the item surprising
     - a distinctive fact that helps it stick in memory
     - a concrete number or comparison that changes how the reader sees the item

3. **Situate it relative to nearby scales**
   - Help the reader understand why this item belongs here.
   - Compare it to a nearby item, a human experience, or an important threshold.
   - Prefer a comparison that is not already obvious from the plot alone.

## Tone

- Clear, calm, and slightly vivid
- Curious rather than theatrical
- Precise without sounding textbook-heavy
- Willing to introduce technical vocabulary, but only if the term is either:
  - commonly known, or
  - immediately explained in context

## Links

Descriptions may include markdown links when they make the text more useful without cluttering it.

Use links sparingly and intentionally:

- link the first mention of a genuinely important technical term, historical episode, or named effect
- prefer links that help a curious reader go one layer deeper
- do **not** link the item itself when the source link already points to that page
- do not turn the description into a cluster of blue text
- usually **0 to 2 links** is enough for one description
- if a technical term is doing real explanatory work, a link is often better than a longer parenthetical aside

Good link targets:

- named scientific puzzles or paradoxes
- specific physical mechanisms
- historically important experiments or missions
- specialist jargon that a general reader may not know

Bad link targets:

- extremely common words
- the same page already used as the item's main source link
- every noun in the sentence
- generic “more info” phrasing

## What To Emulate From `length`

The stronger `length` descriptions usually do at least one of these well:

- connect the value to a physical limit or mechanism
- point out a counterintuitive fact
- relate the item to something nearby on the scale
- explain why the number is historically, biologically, or physically important

Examples of patterns worth reusing:

- “This scale emerges from a balance between two competing effects.”
- “This value marks the point where one kind of behavior gives way to another.”
- “It is surprising because intuition suggests X, but the actual reason is Y.”
- “Compared with nearby items, this sits here because of Z.”

## What To Avoid

- Over-explaining familiar objects
  - Example: most readers do not need a full definition of a virus, kettle, or lightning bolt.
- Writing a mini textbook
  - Keep one strong idea, not five mediocre ones.
- Generic filler
  - Avoid lines like “This is important in many areas of science.”
- Tautologies dressed up as insight
  - Example: “the number is enormous because the object is enormous”
- Repeating what the scale already makes obvious
  - Avoid phrasing like “Here the quantity refers to...” in the main note.
- Smuggling metadata into the prose
  - Source figures, assumptions, formulas, and conversion notes should live below the main description.

## Preferred Description Patterns

### Familiar object, unfamiliar scale

Use the object as the anchor, then explain why its scale placement matters.

Template:

> `[Item] sits here because [the relevant feature]. [Interesting implication or surprising fact]. [Short comparison or scale-situating sentence].`

### Unfamiliar object, familiar consequence

Keep the object introduction short and spend the rest on why the reader should care.

Template:

> `[Item] is a [brief identifier]. [The measured quantity matters because...]. [Comparison or implication that makes the scale intuitive].`

### Derived or aggregate quantity

Make the aggregate feel real, not just computed.

Template:

> `[Item] represents [what is being accumulated or derived]. [Why that total is interesting or revealing]. [A comparison that gives the total perspective].`

### Counterintuitive placement

Use the surprise as the hook.

Template:

> `At first this seems like it should be [different expectation]. It lands here because [actual reason]. [Short situating or consequence sentence].`

## Jargon Rule

Use jargon only when it earns its place.

Good:

- “van der Waals radius,” followed by what that means physically
- “color confinement,” followed by a plain-language image
- “muonic hydrogen,” followed by why it mattered

Bad:

- stacking several specialist terms without giving the reader a handle on them

Better:

- if the jargon is useful but non-obvious, either explain it briefly or link it
- if a sentence names a concept like a puzzle, law, or effect, consider linking that term directly

Example:

- good: `[proton-radius puzzle](https://en.wikipedia.org/wiki/Proton_radius_puzzle)`
- good: `[wave function](https://en.wikipedia.org/wiki/Wave_function)`
- weak: `advanced quantum thing`

## Comparisons

Comparisons are often the most useful part of the description. Prefer comparisons that:

- are near the same scale
- teach why the ordering makes sense
- help the reader build intuition for the dimension

Good comparison types:

- nearby items on the same scale
- human-sized or everyday references
- threshold behavior
- natural vs engineered example
- “smaller than X, larger than Y” when that contrast actually clarifies the scale

## Interesting Facts

An interesting fact should support scale intuition, not distract from it.

Good interesting facts:

- explain why the value is unusually large, small, stable, or variable
- connect to a biological, physical, or historical consequence
- help the item stand out from neighbors

Avoid trivia that is memorable but unrelated to the measured quantity.

Whenever possible, prefer **specific** facts over generic gestures.

Better:

- “ordinary hydrogen measurements clustered near $0.88\\,\\mathrm{fm}$ while muonic hydrogen gave about $0.84\\,\\mathrm{fm}$”
- “the Moon's entire surface is only a bit larger than Africa's”
- “the horizon is about $46$ billion light-years away, so the [cosmic microwave background](https://en.wikipedia.org/wiki/Cosmic_microwave_background) is part of the same observable shell”

Weaker:

- “different methods briefly disagreed”
- “the object is very large”

## Mathematics and Metadata

The main description should usually avoid equations unless the equation itself is the memorable fact.

Keep these in the metadata section below the description:

- source-side figure
- derivation formula
- assumptions
- conversion notes
- qualifiers

If math is shown in metadata, prefer clean LaTeX formatting.

In the main description, use numbers when they sharpen the point. Do not avoid numbers just to keep the prose smooth. A short, well-chosen numeric contrast is often more informative than a vague sentence.

## Editing Checklist

Before accepting a description, check:

- Does the first sentence anchor the item quickly?
- Is there at least one genuinely interesting idea?
- Does the description help explain why the item sits at this point on the scale?
- Is at least one sentence more specific than what a reader could guess from the item name alone?
- Is it concise?
- Would an average reader learn something without being slowed down?
- Are formulas and source notes kept out of the main prose?

## Example Of The Desired Balance

Strong:

> `A proton is tiny even by subatomic standards, but its charge radius is still large enough to matter experimentally. The [proton-radius puzzle](https://en.wikipedia.org/wiki/Proton_radius_puzzle) emerged when ordinary-hydrogen measurements clustered near $0.88\\,\\mathrm{fm}$ while muonic hydrogen pointed closer to $0.84\\,\\mathrm{fm}$, a gap large enough to unsettle precision tests of quantum electrodynamics. It sits at a scale where particles are better understood through [wave functions](https://en.wikipedia.org/wiki/Wave_function) and fluctuating internal charge distributions than as simple hard spheres.`

Weak:

> `A proton is a subatomic particle found in the nucleus of an atom. It is very small and important in chemistry and physics. Scientists have measured its radius using several methods.`

The strong version teaches scale, consequence, and context. The weak one mostly gives generic definition.


CURRENT DESCRIPTION
A tau lepton's Compton wavelength is about 0.70 femtometers, a quantum length calculated from its rest mass rather than a measured particle diameter. The tau is a heavier relative of the electron, so its associated wavelength is much shorter. It belongs beside nuclear dimensions on this scale even though experiments do not describe the tau as a tiny solid ball.

FACT SHEET
{
 "item": "Tau Compton Wavelength",
 "value_check": {
  "stored_value_m": 6.97771e-16,
  "agrees": true,
  "best_value_m": 6.97744e-16,
  "uncertainty": "±3.5 × 10⁻²⁰ m (standard uncertainty propagated from the PDG 2026 tau mass [5]). The 2022 CODATA tabulation has standard uncertainty ±4.7 × 10⁻²⁰ m [1].",
  "note": "The stored value exactly matches the ordinary CODATA wavelength h/(mτc), 6.97771(47) × 10⁻¹⁶ m. CODATA's reduced value ℏ/(mτc) is 1.110538(75) × 10⁻¹⁶ m. The updated ordinary value from the PDG 2026 tau mass differs by about 0.77 of its standard uncertainty."
 },
 "citations": [
  {
   "id": 1,
   "tier": "standard",
   "publisher": "CODATA / NIST",
   "year": 2025,
   "title": "CODATA recommended values of the fundamental physical constants: 2022",
   "url": "https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=47",
   "locator": "Table XXXIII, ordinary and reduced tau Compton wavelength rows, p. 025002-47",
   "figure": "The ordinary wavelength is 6.977 71(47) × 10⁻¹⁶ m and the reduced wavelength is 1.110 538(75) × 10⁻¹⁶ m. Each has a relative standard uncertainty of 6.8 × 10⁻⁵."
  },
  {
   "id": 2,
   "tier": "standard",
   "publisher": "CODATA / NIST",
   "year": 2025,
   "title": "CODATA recommended values of the fundamental physical constants: 2022",
   "url": "https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=46",
   "locator": "Table XXXIII, Tau, p. 025002-46",
   "figure": "The tau rest energy is 1 776.86(12) MeV and the tau-to-electron mass ratio is 3 477.23(23) in the CODATA compilation."
  },
  {
   "id": 3,
   "tier": "standard",
   "publisher": "CODATA / NIST",
   "year": 2025,
   "title": "CODATA recommended values of the fundamental physical constants: 2022",
   "url": "https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=45",
   "locator": "Table XXXIII, Universal, h, ℏ and ℏc rows, p. 025002-45",
   "figure": "The derived exact ℏc is printed as 197.326 980 4… MeV fm. The h and ℏ rows also give the SI constants."
  },
  {
   "id": 4,
   "tier": "standard",
   "publisher": "BIPM",
   "year": 2026,
   "title": "The International System of Units (SI), 9th edition, version 4.01",
   "url": "https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf/2d2b50bf-f2b4-9661-f402-5f9d66e4b507?download=true&t=1780410776583&version=7.0#page=28",
   "locator": "§3, Table 7, printed p. 138",
   "figure": "A femtometer is exactly 10⁻¹⁵ meters."
  },
  {
   "id": 5,
   "tier": "review",
   "publisher": "Particle Data Group",
   "year": 2026,
   "title": "Review of Particle Physics: τ listing",
   "url": "https://pdgweb.lbl.gov/2026/listings/rpp2026-list-tau.pdf#page=1",
   "locator": "τ heading, τ MASS table and footnote 3, p. 1",
   "figure": "PDG averages the mass to 1 776.93 ± 0.09 MeV in natural units. It identifies Perl et al. (1975) as the discovery paper and describes tau-pair production near threshold as consistent with a pointlike spin-½ particle."
  },
  {
   "id": 6,
   "tier": "primary",
   "publisher": "Physical Review Letters",
   "year": 1975,
   "title": "Evidence for Anomalous Lepton Production in e⁺–e⁻ Annihilation",
   "url": "https://www.slac.stanford.edu/pubs/slacreports/reports01/ssi92-034.pdf#page=5",
   "locator": "Perl et al., abstract, printed p. 1489, original article reprinted in the SLAC proceedings",
   "figure": "The paper reports opposite-charge electron–muon pairs with missing energy in electron–positron collisions, with no other charged particles or photons detected."
  },
  {
   "id": 7,
   "tier": "primary",
   "publisher": "Physical Review D",
   "year": 2023,
   "title": "Measurement of the τ-lepton mass with the Belle II experiment",
   "url": "https://arxiv.org/pdf/2305.19116#page=2",
   "locator": "Belle II Collaboration, abstract and introduction, manuscript p. 2 (Phys. Rev. D 108, 032006)",
   "figure": "Belle II extracted the mass from the upper edge of a pseudomass distribution constructed for tau decays to three charged pions and a neutrino. The result is 1 777.09 ± 0.08 (statistical) ± 0.11 (systematic) MeV/c²."
  }
 ],
 "derivation": [
  "\\lambda_{C,\\tau}=\\frac{h}{m_\\tau c}=\\frac{2\\pi\\hbar c}{m_\\tau c^2},\\qquad \\bar\\lambda_{C,\\tau}=\\frac{\\lambda_{C,\\tau}}{2\\pi}",
  "\\hbar c={197.326\\,980\\,4\\ldots}^{[3]}\\,\\mathrm{MeV\\,fm},\\qquad 1\\,\\mathrm{fm}={10^{-15}}^{[4]}\\,\\mathrm m",
  "\\lambda_{C,\\tau}^{\\mathrm{CODATA}}\\approx \\frac{2\\pi(197.326\\,980\\,4^{[3]}\\,\\mathrm{MeV\\,fm})}{1\\,776.86^{[2]}\\,\\mathrm{MeV}}\\bigl({10^{-15}}^{[4]}\\,\\mathrm{m/fm}\\bigr)\\approx6.97771\\times10^{-16}\\,\\mathrm m",
  "u(\\lambda_{C,\\tau}^{\\mathrm{CODATA}})\\approx\\lambda_{C,\\tau}^{\\mathrm{CODATA}}\\frac{0.12^{[2]}}{1\\,776.86^{[2]}}\\approx4.7\\times10^{-20}\\,\\mathrm m",
  "\\lambda_{C,\\tau}^{\\mathrm{PDG\\,2026}}\\approx\\frac{2\\pi(197.326\\,980\\,4^{[3]}\\,\\mathrm{MeV\\,fm})}{1\\,776.93^{[5]}\\,\\mathrm{MeV}}\\bigl({10^{-15}}^{[4]}\\,\\mathrm{m/fm}\\bigr)\\approx6.97744\\times10^{-16}\\,\\mathrm m",
  "u(\\lambda_{C,\\tau}^{\\mathrm{PDG\\,2026}})\\approx\\lambda_{C,\\tau}^{\\mathrm{PDG\\,2026}}\\frac{0.09^{[5]}}{1\\,776.93^{[5]}}\\approx3.5\\times10^{-20}\\,\\mathrm m"
 ],
 "facts": [
  {
   "claim": "The catalog uses the ordinary Compton wavelength of the tau, a quantum length calculated by dividing Planck's constant by the tau's rest mass and the speed of light.",
   "citations": [
    1,
    2,
    3
   ],
   "support": "The CODATA wavelength and mass rows distinguish the reduced convention. Using h rather than ℏ with that mass reproduces the tabulated ordinary value."
  },
  {
   "claim": "CODATA gives the ordinary tau Compton wavelength as 6.97771(47) × 10⁻¹⁶ meters.",
   "citations": [
    1
   ],
   "support": "Table XXXIII, Tau Compton wavelength row. The parentheses give the standard uncertainty in the final digits."
  },
  {
   "claim": "The reduced tau Compton wavelength is smaller by a factor of 2π, and CODATA gives it as 1.110538(75) × 10⁻¹⁶ meters.",
   "citations": [
    1,
    3
   ],
   "support": "The reduced row uses ℏ/(mτc), with ℏ = h/(2π)."
  },
  {
   "claim": "The 2026 Particle Data Group tau mass implies an ordinary Compton wavelength of 6.97744 × 10⁻¹⁶ meters, with a standard uncertainty of about 3.5 × 10⁻²⁰ meters.",
   "citations": [
    1,
    3,
    4,
    5
   ],
   "support": "Apply the ordinary definition to the τ MASS average with exact hc and propagate the mass uncertainty."
  },
  {
   "claim": "The tau is about 3,477 times as massive as the electron, so its ordinary Compton wavelength is about one 3,477th as long.",
   "citations": [
    1,
    2,
    3
   ],
   "support": "The CODATA tau-to-electron mass ratio and the inverse dependence of ordinary Compton wavelength on rest mass give this relation."
  },
  {
   "claim": "The discovery evidence published in 1975 included electron–positron collisions yielding an electron and muon of opposite charge plus missing energy.",
   "citations": [
    5,
    6
   ],
   "support": "PDG identifies the discovery paper, and the paper's abstract describes the collision signature."
  },
  {
   "claim": "Belle II inferred the tau mass from the edge of a distribution calculated from decay events with three recorded charged pions and an unobserved tau neutrino.",
   "citations": [
    7
   ],
   "support": "The abstract and introduction explain the pseudomass endpoint method and give the specific three-pion decay."
  },
  {
   "claim": "The rate of tau-pair production near threshold is consistent with a pointlike spin-½ particle.",
   "citations": [
    5
   ],
   "support": "PDG's opening paragraph states the threshold behavior and magnitude are consistent with a pointlike spin-½ Dirac particle."
  }
 ],
 "assumptions": [
  "Use h/(mτc) for the catalog and quote ℏ/(mτc) explicitly when discussing the reduced convention.",
  "Use rest mass, or equivalently divide hc by the rest energy mτc². PDG quotes mass in MeV in natural units.",
  "The length is derived from the particle's mass. The associated uncertainty comes from mass measurements, with exact h and c in SI."
 ],
 "interactive_ideas": [
  {
   "idea": "Reveal the three detected pion tracks in a schematic Belle II decay, then show how many such events build a distribution with an upper edge.",
   "shows": "How a statistical endpoint carries mass information when a neutrino escapes detection.",
   "facts": [
    7
   ]
  },
  {
   "idea": "Let readers select collision events by visible tracks and flag those containing an opposite-charge electron and muon with missing energy.",
   "shows": "What made the original discovery signature unusual, using schematic tracks and energy accounting.",
   "facts": [
    5,
    6
   ]
  }
 ],
 "unreachable": []
}
