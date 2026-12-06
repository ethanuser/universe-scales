You review and write for Universe Scales, a site that places things on scales from the
Planck length to the observable universe. Below is a fact sheet gathered by another model for the
Length item "Proton Radius", and the item's current description.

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
A proton's electric charge is spread over a region characterized by a radius of about 0.84 femtometers. The [proton radius puzzle](https://doi.org/10.1038/nature09250) began when replacing the electron in hydrogen with a much heavier muon produced a smaller radius than earlier measurements. The muon stays much closer to the proton, where the energy required to change levels is more sensitive to the spread of its charge.

FACT SHEET
{
 "item": "Proton Radius",
 "value_check": {
  "stored_value_m": 8.4075e-16,
  "agrees": true,
  "best_value_m": 8.4075e-16,
  "uncertainty": "±6.4 × 10⁻¹⁹ m (2022 CODATA standard uncertainty, including the adjustment's treatment of input tensions [1]).",
  "note": "The stored value is CODATA's recommended proton root-mean-square electric charge radius. It is an adjusted value from spectroscopy and theory. New ordinary-hydrogen spectroscopy published in 2026 supports the small radius."
 },
 "citations": [
  {
   "id": 1,
   "tier": "standard",
   "publisher": "CODATA / NIST",
   "year": 2025,
   "title": "CODATA recommended values of the fundamental physical constants: 2022",
   "url": "https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=20",
   "locator": "§IV.B, Table XVI and comparison (ii), p. 025002-20",
   "figure": "The complete adjustment gives 0.84075(64) fm. Electronic hydrogen and deuterium spectroscopy alone gives 0.8529(43) fm, while the muonic-data adjustment gives 0.84060(66) fm. The report describes a 2.8-standard-deviation difference."
  },
  {
   "id": 2,
   "tier": "standard",
   "publisher": "BIPM",
   "year": 2026,
   "title": "The International System of Units (SI), 9th edition, version 4.01",
   "url": "https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf/2d2b50bf-f2b4-9661-f402-5f9d66e4b507?download=true&t=1780410776583&version=7.0#page=28",
   "locator": "§3, Table 7, printed p. 138",
   "figure": "The femto prefix means 10⁻¹⁵."
  },
  {
   "id": 3,
   "tier": "primary",
   "publisher": "Nature",
   "year": 2010,
   "title": "The size of the proton",
   "url": "https://www.agpohl.physik.uni-mainz.de/files/2022/01/Nature_2010_Pohl.pdf#page=1",
   "locator": "Pohl et al., abstract, Eq. (1) and discussion, printed p. 213 (doi:10.1038/nature09250)",
   "figure": "Muonic hydrogen gave 0.84184(67) fm, 5.0 standard deviations below the then-current CODATA value. The authors explain the enhancement of the finite-size effect in muonic S states."
  },
  {
   "id": 4,
   "tier": "primary",
   "publisher": "Physical Review Letters",
   "year": 2010,
   "title": "High-Precision Determination of the Electric and Magnetic Form Factors of the Proton",
   "url": "https://arxiv.org/pdf/1007.5076#page=1",
   "locator": "Bernauer et al., abstract (Phys. Rev. Lett. 105, 242001)",
   "figure": "Mainz electron scattering gave a charge radius of 0.879 fm with uncertainties of 0.005 statistical, 0.004 systematic, 0.002 model and 0.004 fit-group fm."
  },
  {
   "id": 5,
   "tier": "primary",
   "publisher": "Nature",
   "year": 2019,
   "title": "A small proton charge radius from an electron–proton scattering experiment",
   "url": "https://uebungen.physik.uni-heidelberg.de/c/image/d/vorlesung/20221/1489/PRAD.pdf#page=1",
   "locator": "Xiong et al. (PRad), abstract and opening discussion, printed p. 147 (doi:10.1038/s41586-019-1721-2)",
   "figure": "PRad reported 0.831 ± 0.007 (statistical) ± 0.012 (systematic) fm, consistent with the smaller radius. The introduction explains the zero-momentum slope method for electron scattering."
  },
  {
   "id": 6,
   "tier": "standard",
   "publisher": "CODATA / NIST",
   "year": 2021,
   "title": "CODATA recommended values of the fundamental physical constants: 2018",
   "url": "https://physics.nist.gov/cuu/pdf/RevModPhys.93.025010.pdf#page=47",
   "locator": "Table XXXI, proton rms charge radius row, p. 025010-47",
   "figure": "The CODATA 2018 recommendation was 8.414(19) × 10⁻¹⁶ m, equivalent to 0.8414(19) fm."
  },
  {
   "id": 7,
   "tier": "standard",
   "publisher": "CODATA / NIST",
   "year": 2021,
   "title": "CODATA recommended values of the fundamental physical constants: 2018",
   "url": "https://physics.nist.gov/cuu/pdf/RevModPhys.93.025010.pdf#page=57",
   "locator": "§XXII.B.3, Proton radius and Rydberg constant, continuation, p. 025010-57",
   "quote": "We can conclude that the proton-radius puzzle has largely been resolved."
  },
  {
   "id": 8,
   "tier": "standard",
   "publisher": "CODATA / NIST",
   "year": 2025,
   "title": "CODATA recommended values of the fundamental physical constants: 2022",
   "url": "https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=21",
   "locator": "§IV.B, Figure 1 caption and text immediately below, p. 025002-21",
   "figure": "The 2018 adjustment was the first to use muonic hydrogen and deuterium Lamb shifts and also included scattering. The 2022 adjustment omitted the scattering inputs."
  },
  {
   "id": 9,
   "tier": "standard",
   "publisher": "CODATA / NIST",
   "year": 2025,
   "title": "CODATA recommended values of the fundamental physical constants: 2022",
   "url": "https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=4",
   "locator": "§I.B.4, continuation, p. 025002-4",
   "quote": "The proton radius “puzzle” is not yet solved."
  },
  {
   "id": 10,
   "tier": "primary",
   "publisher": "Nature",
   "year": 2026,
   "title": "Sub-part-per-trillion test of the Standard Model with atomic hydrogen",
   "url": "https://pure.mpg.de/rest/items/item_3694690/component/file_3694691/content#page=6",
   "locator": "Maisenbacher, Wirthl et al., Eq. (9), printed p. 850 (doi:10.1038/s41586-026-10124-3)",
   "figure": "Combining the ordinary-hydrogen 2S–6P measurement with 1S–2S gives 0.8406(15) fm, in agreement with muonic hydrogen."
  }
 ],
 "derivation": [
  "r_p=\\bigl(0.84075^{[1]}\\pm0.00064^{[1]}\\bigr)\\,\\mathrm{fm}",
  "r_p=\\bigl(0.84075^{[1]}\\pm0.00064^{[1]}\\bigr)\\,\\mathrm{fm}\\,\\bigl({10^{-15}}^{[2]}\\,\\mathrm{m/fm}\\bigr)=\\bigl(8.4075\\pm0.0064\\bigr)\\times10^{-16}\\,\\mathrm m"
 ],
 "facts": [
  {
   "claim": "The proton's root-mean-square charge radius describes the spread of its electric charge, and electron scattering can infer it from the slope of the electric form factor at zero squared momentum transfer.",
   "citations": [
    1,
    5
   ],
   "support": "CODATA defines the quantity as the rms charge radius. The PRad introduction explains how the scattering-derived electric form factor yields the radius."
  },
  {
   "claim": "The 2022 CODATA recommendation is 0.84075 ± 0.00064 femtometers, based on ordinary and muonic atom spectroscopy with associated theory.",
   "citations": [
    1,
    8
   ],
   "support": "Table XVI gives the complete adjustment and §IV.B explains its spectroscopy inputs. The text after Figure 1 confirms scattering data were omitted."
  },
  {
   "claim": "In muonic hydrogen, a heavier muon replaces the electron and is more likely to be found close to the proton, making the measured energy splitting more sensitive to the proton’s charge distribution.",
   "citations": [
    3
   ],
   "support": "The text above Eq. (1) compares the Bohr radii and explains the enhanced finite-size shift of the muonic S states."
  },
  {
   "claim": "The proton radius puzzle emerged in 2010 when muonic hydrogen spectroscopy gave 0.84184 ± 0.00067 femtometers, 5.0 standard deviations below the CODATA value in use at the time.",
   "citations": [
    3,
    7,
    8
   ],
   "support": "The original abstract reports the value and discrepancy. The CODATA historical discussions identify the subsequent puzzle."
  },
  {
   "claim": "A high-precision electron–proton scattering experiment at Mainz reported a larger charge radius of 0.879 femtometers in 2010.",
   "citations": [
    4
   ],
   "support": "Bernauer et al.'s abstract reports the Mainz Microtron elastic cross-section study and its electric radius."
  },
  {
   "claim": "The later PRad electron-scattering experiment reported 0.831 femtometers with statistical and systematic uncertainties of 0.007 and 0.012 femtometers, in agreement with the smaller muonic value within uncertainty.",
   "citations": [
    3,
    5
   ],
   "support": "The two abstracts give the radii and uncertainties. PRad’s abstract says its smaller result supports the muonic hydrogen determinations."
  },
  {
   "claim": "The 2018 CODATA adjustment adopted the smaller value of 0.8414 ± 0.0019 femtometers after adding muonic data and considering improved ordinary-hydrogen spectroscopy, and the report described the puzzle as largely resolved.",
   "citations": [
    6,
    7,
    8
   ],
   "support": "The 2018 table gives the value, the 2018 discussion gives its interpretation, and the 2022 Figure 1 discussion confirms the input change."
  },
  {
   "claim": "CODATA 2022 used muonic and ordinary-atom spectroscopy without scattering inputs, after the 2018 adjustment had included scattering.",
   "citations": [
    1,
    8
   ],
   "support": "The 2022 report describes the inputs in §IV.B and states the change beside Figure 1."
  },
  {
   "claim": "CODATA still flagged a 2.8-standard-deviation tension in the 2022 adjustment between results from electronic spectroscopy alone and from muonic spectroscopy alone.",
   "citations": [
    1,
    9
   ],
   "support": "Table XVI gives 0.8529(43) fm and 0.84060(66) fm. Use the electronic-only uncertainty tabulated there. The summary on p. 025002-4 prints 0.8529(13) with an inconsistent relative uncertainty, but both the main discussion and the summary report 2.8 standard deviations."
  },
  {
   "claim": "In 2026, a new ordinary-hydrogen laser measurement yielded 0.8406 ± 0.0015 femtometers from the 2S–6P and 1S–2S transitions, closely agreeing with the muonic result.",
   "citations": [
    10
   ],
   "support": "Eq. (9) and the paragraphs around it state which transitions are combined, give the radius, and compare it with the muonic measurement."
  }
 ],
 "assumptions": [
  "Use the rms electric charge radius convention. The scattering form-factor slope defines the same low-momentum quantity targeted by the finite-size terms in spectroscopy.",
  "The CODATA entry is the recommended joint 2022 adjustment, with uncertainties expanded to account for input inconsistencies. The historical determinations and the 2026 laser result have their own uncertainty budgets.",
  "The 2.8-standard-deviation comparison refers to two spectroscopy-only subsets of the 2022 adjustment. The historical scattering discrepancy is a different comparison."
 ],
 "interactive_ideas": [
  {
   "idea": "Toggle between ordinary and muonic hydrogen on a schematic energy-level diagram. Highlight the finite-charge contribution to the S-state shift and how it changes the measured transition.",
   "shows": "Why changing the orbiting lepton improves sensitivity to the proton's charge distribution.",
   "facts": [
    3,
    10
   ]
  },
  {
   "idea": "Show illustrative form-factor data at nonzero momentum transfer and let readers add forward-angle measurements before fitting the slope at zero.",
   "shows": "Why low-momentum-transfer data and the chosen extrapolation matter for the radius inferred from scattering.",
   "facts": [
    4,
    5
   ]
  }
 ],
 "unreachable": [
  "https://www.nature.com/articles/s41586-019-1721-2 could not be opened by the web reader. The University of Heidelberg copy of the original Nature article supplied the PRad abstract and methods [5].",
  "https://www.nature.com/articles/s41586-026-10124-3.pdf#page=6 could not be opened by the web reader. The Max Planck repository's copy of the published PDF supplied Eq. (9) [10]."
 ]
}
