You review and write for Universe Scales, a site that places things on scales from the
Planck length to the observable universe. Below is a fact sheet gathered by another model for the
Length item "Weak Force Range", and the item's current description.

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
The weak interaction helps power the Sun by allowing a proton to turn into a neutron during fusion. Its reach is extremely short because the particles that carry it are so heavy. The mass of the [W boson](https://home.cern/science/physics/w-boson-sunshine-and-stardust) gives a characteristic range of about 2.5 attometers, several hundred times smaller than a proton's charge radius.

FACT SHEET
{
 "item": "Weak Force Range",
 "value_check": {
  "stored_value_m": 2.4552562474181655e-18,
  "agrees": true,
  "best_value_m": 2.45546e-18,
  "uncertainty": "±2.4 × 10⁻²² m (standard uncertainty propagated from the PDG 2026 W mass average of 80 362.5 ± 7.7 MeV/c² [4]). The exclusion of the CDF Run-II result is a separate choice of inputs.",
  "note": "The stored digits reproduce the PDG 2024 W-mass central value with the printed digits of ℏc. The 2026-derived central value is about 0.87 current standard uncertainties higher. The stored digits overstate the precision. This is the W-mediated Yukawa e-folding length."
 },
 "citations": [
  {
   "id": 1,
   "tier": "reference",
   "publisher": "University of Sheffield",
   "year": 2026,
   "title": "Fermions, bosons and interactions, MPS328 Particle Physics Lecture Notes",
   "url": "https://sheffield-mps.github.io/MPS328/MPS328_Unit3.html#the-yukawa-potential-and-interaction-range",
   "locator": "Davide Costanzo, §3.2, equation for the static Yukawa potential and Example 3.2",
   "figure": "For a massive mediator the static potential has an exp(−r/R)/r dependence with R = ℏ/(mc). The worked example applies it to W exchange, and the section identifies the neutral Z as another weak mediator."
  },
  {
   "id": 2,
   "tier": "standard",
   "publisher": "CODATA / NIST",
   "year": 2025,
   "title": "CODATA recommended values of the fundamental physical constants: 2022",
   "url": "https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=45",
   "locator": "Table XXXIII, Universal, ℏc row, p. 025002-45",
   "figure": "ℏc is exact and is printed as 197.326 980 4… MeV fm."
  },
  {
   "id": 3,
   "tier": "review",
   "publisher": "Particle Data Group",
   "year": 2024,
   "title": "Review of Particle Physics: W boson listing",
   "url": "https://pdg.lbl.gov/2024/listings/rpp2024-list-w-boson.pdf#page=1",
   "locator": "W MASS, commentary item 1, p. 1",
   "figure": "The 2024 review quotes a world-average W mass of 80 369.2 ± 13.3 MeV in natural units."
  },
  {
   "id": 4,
   "tier": "review",
   "publisher": "Particle Data Group",
   "year": 2026,
   "title": "Mass and Width of the W Boson",
   "url": "https://pdg.lbl.gov/2026/reviews/rpp2026-rev-w-mass.pdf#page=2",
   "locator": "Review §54, May 2026 combination and Figure 54.1, p. 2",
   "figure": "The quoted world average is 80 362.5 ± 7.7 MeV in natural units. The all-input combination has a 0.06% compatibility probability, while removing CDF Run II yields 96.9%. The figure shows the omitted CDF result at 80.4335 ± 0.0094 GeV."
  },
  {
   "id": 5,
   "tier": "standard",
   "publisher": "BIPM",
   "year": 2026,
   "title": "The International System of Units (SI), 9th edition, version 4.01",
   "url": "https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf/2d2b50bf-f2b4-9661-f402-5f9d66e4b507?download=true&t=1780410776583&version=7.0#page=28",
   "locator": "§3, Table 7, printed p. 138",
   "figure": "The femto prefix means 10⁻¹⁵ and atto means 10⁻¹⁸."
  },
  {
   "id": 6,
   "tier": "review",
   "publisher": "Particle Data Group",
   "year": 2026,
   "title": "Mass and Width of the W Boson",
   "url": "https://pdg.lbl.gov/2026/reviews/rpp2026-rev-w-mass.pdf#page=1",
   "locator": "Review §54, opening discussion and hadron-collider method, p. 1",
   "figure": "The W was discovered in 1983. At hadron colliders the charged electron or muon and the missing transverse momentum from the neutrino constrain the W mass. The review defines the mass through a Breit–Wigner with mass-dependent width."
  },
  {
   "id": 7,
   "tier": "review",
   "publisher": "Reviews of Modern Physics",
   "year": 2025,
   "title": "Solar fusion III: New data and theory for hydrogen-burning stars",
   "url": "https://www1.psfc.mit.edu/research/hedp/Papers/Acharya_RMP-2025.pdf#page=15",
   "locator": "Acharya et al., §III and §III.A, the initial pp reaction, p. 035002-15",
   "figure": "The initial pp-chain reaction is p + p → d + e⁺ + νe. The review gives the vector and axial-vector weak couplings in the expression used to calculate the rate."
  }
 ],
 "derivation": [
  "R_W=\\frac{\\hbar}{m_Wc}=\\frac{\\hbar c}{m_Wc^2},\\qquad \\hbar c={197.326\\,980\\,4\\ldots}^{[2]}\\,\\mathrm{MeV\\,fm}",
  "R_{W,\\mathrm{2024}}\\approx \\frac{197.326\\,980\\,4^{[2]}\\,\\mathrm{MeV\\,fm}}{80\\,369.2^{[3]}\\,\\mathrm{MeV}}\\bigl({10^{-15}}^{[5]}\\,\\mathrm{m/fm}\\bigr)\\approx2.4552562474181655\\times10^{-18}\\,\\mathrm m",
  "R_{W,\\mathrm{2026}}\\approx \\frac{197.326\\,980\\,4^{[2]}\\,\\mathrm{MeV\\,fm}}{80\\,362.5^{[4]}\\,\\mathrm{MeV}}\\bigl({10^{-15}}^{[5]}\\,\\mathrm{m/fm}\\bigr)\\approx2.45546\\times10^{-18}\\,\\mathrm m",
  "u(R_{W,\\mathrm{2026}})=R_{W,\\mathrm{2026}}\\frac{7.7^{[4]}\\,\\mathrm{MeV}}{80\\,362.5^{[4]}\\,\\mathrm{MeV}}\\approx2.4\\times10^{-22}\\,\\mathrm m"
 ],
 "facts": [
  {
   "claim": "Exchange of a charged W boson has a characteristic static interaction range equal to its reduced Compton wavelength, ℏ divided by its rest mass and the speed of light.",
   "citations": [
    1
   ],
   "support": "§3.2 derives the Yukawa form for a massive mediator and Example 3.2 applies the expression to the W."
  },
  {
   "claim": "At one characteristic range, the exponential factor in the Yukawa potential has fallen to 1/e, about 37% of its starting value.",
   "citations": [
    1
   ],
   "support": "Set r = R in exp(−r/R). The factor multiplies a separate 1/r dependence."
  },
  {
   "claim": "The 2026 PDG W mass average gives a characteristic range of 2.45546 × 10⁻¹⁸ meters with a standard uncertainty of about 2.4 × 10⁻²² meters.",
   "citations": [
    1,
    2,
    4,
    5
   ],
   "support": "Combine the formula with the PDG W mass and CODATA ℏc, convert femtometers to meters, and propagate the mass uncertainty."
  },
  {
   "claim": "The 2026 Particle Data Group average excludes the higher CDF Run-II mass measurement because the combination including it has a low compatibility probability.",
   "citations": [
    4
   ],
   "support": "The May 2026 combination paragraph reports 0.06% with all measurements and 96.9% with CDF Run II removed. Figure 54.1 shows the difference in central values."
  },
  {
   "claim": "At hadron colliders, physicists use the momentum of a detected electron or muon and the missing transverse momentum from an undetected neutrino to help infer the W mass.",
   "citations": [
    6
   ],
   "support": "The hadron-collider paragraph describes the leptonic decay modes and the transverse variables used in the mass fits."
  },
  {
   "claim": "The neutral Z boson also mediates weak interactions and has its own mass-dependent range.",
   "citations": [
    1
   ],
   "support": "The introduction to §3.2 names both mediators and derives R as inversely proportional to the mass of the mediator."
  },
  {
   "claim": "The first reaction in the Sun's proton–proton fusion chain uses the charged weak interaction to turn two protons into a deuteron, a positron and an electron neutrino.",
   "citations": [
    7
   ],
   "support": "§III gives the reaction. The weak couplings enter the calculation in §III.A, Eq. (5)."
  },
  {
   "claim": "The catalog's stored central value corresponds to the W mass average reported by PDG in 2024.",
   "citations": [
    1,
    2,
    3,
    5
   ],
   "support": "Dividing the CODATA ℏc by 80 369.2 MeV and converting fm to m reproduces the stored value."
  }
 ],
 "assumptions": [
  "Use the charged W exchange scale in a static Yukawa approximation. The exponential tail extends past the e-folding distance.",
  "PDG reports masses in MeV in natural units. In the expression with explicit c, use the tabulated number as mWc² in MeV.",
  "Use PDG's Breit–Wigner mass convention and propagate its quoted mass uncertainty to first order. ℏc and the metric conversion are exact."
 ],
 "interactive_ideas": [
  {
   "idea": "Let readers vary a hypothetical mediator mass and plot just the suppression factor exp(−r/R) at a fixed separation.",
   "shows": "Why a heavier mediator causes faster exponential suppression, and what one e-fold means.",
   "facts": [
    1
   ]
  },
  {
   "idea": "Step through the first solar pp reaction, track charge, and label the deuteron, positron and electron neutrino as they appear.",
   "shows": "How a weak charge-changing reaction starts the proton–proton chain.",
   "facts": [
    7
   ]
  }
 ],
 "unreachable": []
}
