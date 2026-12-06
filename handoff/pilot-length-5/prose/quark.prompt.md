You review and write for Universe Scales, a site that places things on scales from the
Planck length to the observable universe. Below is a fact sheet gathered by another model for the
Length item "Quark", and the item's current description.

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
Collisions at [HERA](https://www.desy.de/research/facilities__projects/hera/index_eng.html) probed quarks inside protons. In the model used to interpret those collisions, the experiment limited an effective quark radius to about 0.43 attometers, almost two thousand times smaller than a proton's charge radius. That upper bound tells us how finely the collision data tested for signs of a quark’s internal structure.

FACT SHEET
{
 "item": "Quark",
 "value_check": {
  "stored_value_m": 4.3e-19,
  "agrees": true,
  "best_value_m": 4.3e-19,
  "uncertainty": "95% confidence-level upper limit in the ZEUS quark form-factor model [1]. The confidence level describes an exclusion procedure. It supplies no symmetric standard uncertainty on a measured size.",
  "note": "This is the positive-branch upper bound Rq < 0.43 attometers on an effective quark radius from the 2016 ZEUS analysis of combined H1 and ZEUS data. Zero is allowed."
 },
 "citations": [
  {
   "id": 1,
   "tier": "primary",
   "publisher": "Physics Letters B",
   "year": 2016,
   "title": "Limits on the effective quark radius from inclusive ep scattering at HERA",
   "url": "https://arxiv.org/pdf/1604.01280#page=9",
   "locator": "ZEUS Collaboration, §4 end and §5 Results, manuscript p. 4 (Phys. Lett. B 757, 468–472, doi:10.1016/j.physletb.2016.04.007)",
   "figure": "At 95% confidence the fit confines the signed parameter Rq² between −(0.47 × 10⁻¹⁶ cm)² and +(0.43 × 10⁻¹⁶ cm)². The upper endpoint gives the quoted effective-radius bound."
  },
  {
   "id": 2,
   "tier": "primary",
   "publisher": "Physics Letters B",
   "year": 2016,
   "title": "Limits on the effective quark radius from inclusive ep scattering at HERA",
   "url": "https://arxiv.org/pdf/1604.01280#page=6",
   "locator": "ZEUS Collaboration, §1 Introduction, manuscript p. 1",
   "figure": "The analysis used the combined inclusive neutral- and charged-current data from the H1 and ZEUS experiments, covering electron–proton and positron–proton scattering with about 1 fb⁻¹ of integrated luminosity."
  },
  {
   "id": 3,
   "tier": "primary",
   "publisher": "Physics Letters B",
   "year": 2016,
   "title": "Limits on the effective quark radius from inclusive ep scattering at HERA",
   "url": "https://arxiv.org/pdf/1604.01280#page=8",
   "locator": "ZEUS Collaboration, §3 Eq. (2) and §4, manuscript p. 3",
   "quote": "The term “quark radius” is only one possible interpretation of BSM effects parameterised as form factors."
  },
  {
   "id": 4,
   "tier": "primary",
   "publisher": "Physics Letters B",
   "year": 2016,
   "title": "Limits on the effective quark radius from inclusive ep scattering at HERA",
   "url": "https://arxiv.org/pdf/1604.01280#page=10",
   "locator": "ZEUS Collaboration, §5 Results continuation and §6 Conclusions, manuscript p. 5",
   "figure": "Holding the proton parton-distribution parameters fixed would make the limits about 10% too strong. The earlier ZEUS upper limit was 0.85 × 10⁻¹⁶ cm."
  },
  {
   "id": 5,
   "tier": "primary",
   "publisher": "Physics Letters B",
   "year": 2016,
   "title": "Limits on the effective quark radius from inclusive ep scattering at HERA",
   "url": "https://arxiv.org/pdf/1604.01280#page=14",
   "locator": "ZEUS Collaboration, Figure 3, manuscript p. 9",
   "figure": "The neutral-current electron and positron panels plot cross sections divided by the Standard Model prediction versus Q². The lines show the distortions at both exclusion endpoints."
  },
  {
   "id": 6,
   "tier": "standard",
   "publisher": "BIPM",
   "year": 2026,
   "title": "The International System of Units (SI), 9th edition, version 4.01",
   "url": "https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf/2d2b50bf-f2b4-9661-f402-5f9d66e4b507?download=true&t=1780410776583&version=7.0#page=28",
   "locator": "§3, Table 7, printed p. 138",
   "figure": "The centi prefix means 10⁻² and atto means 10⁻¹⁸."
  }
 ],
 "derivation": [
  "R_q^2<\\bigl({0.43\\times10^{-16}}^{[1]}\\,\\mathrm{cm}\\bigr)^2\\qquad\\text{(positive branch, 95\\% CL)}",
  "R_{q,\\mathrm{upper}}=\\bigl({0.43\\times10^{-16}}^{[1]}\\,\\mathrm{cm}\\bigr)\\bigl({10^{-2}}^{[6]}\\,\\mathrm{m/cm}\\bigr)=4.3\\times10^{-19}\\,\\mathrm m=0.43\\,\\mathrm{am}"
 ],
 "facts": [
  {
   "claim": "The quoted quark length is a 95% confidence upper bound of 0.43 attometers on an effective radius in the ZEUS model.",
   "citations": [
    1,
    6
   ],
   "support": "Take the positive square root of the upper endpoint in §5 and convert the paper's centimeters using SI prefixes."
  },
  {
   "claim": "ZEUS inferred the limit using measurements of electrons and positrons scattered from protons at HERA, combining data from the H1 and ZEUS detectors.",
   "citations": [
    2
   ],
   "support": "The second paragraph of §1 identifies the data sets and both lepton charges."
  },
  {
   "claim": "The experiment looked for changes in scattering probabilities at large momentum transfer, where the model predicts a stronger effect from a finite effective radius.",
   "citations": [
    2,
    3,
    5
   ],
   "support": "The search strategy in §1, the Q² dependence of the factor in Eq. (2) in its small-deviation regime, and the endpoint curves in Figure 3."
  },
  {
   "claim": "The ZEUS form-factor model assigned the electron zero radius and represented the proposed quark effect with a single mean-square-radius parameter.",
   "citations": [
    3
   ],
   "support": "The discussion following Eq. (2) sets Re² to zero and introduces Rq² as the additional fit parameter."
  },
  {
   "claim": "The analysis admitted either sign for the effective mean-square parameter, and the resulting interval includes the pointlike value of zero.",
   "citations": [
    1,
    3
   ],
   "support": "The text after Eq. (2) describes the two signs, and §5 gives an interval that straddles zero."
  },
  {
   "claim": "ZEUS varied the effective radius and the proton's parton distributions together because holding the distributions fixed would have made the limits about 10% too strong.",
   "citations": [
    1,
    4
   ],
   "support": "The end of §4 and beginning of §5 describe the simultaneous fit, and the continuation quantifies the fixed-distribution bias."
  },
  {
   "claim": "The combined-data analysis nearly halved the previous ZEUS upper bound.",
   "citations": [
    1,
    4
   ],
   "support": "The Results section compares 0.43 × 10⁻¹⁶ cm with the earlier HERA I result of 0.85 × 10⁻¹⁶ cm."
  },
  {
   "claim": "The team set the confidence limit by fitting many simulated versions of the scattering data generated under specified values of the radius parameter.",
   "citations": [
    1,
    3
   ],
   "support": "§4 describes random cross-section replicas incorporating the quoted uncertainties and the comparison of the fitted result with the real data."
  }
 ],
 "assumptions": [
  "The bound applies to the small-deviation form factor in Eq. (2), with a pointlike electron and one common effective quark-radius parameter in the scattering predictions.",
  "The chart uses the positive square root of the upper endpoint of the signed mean-square parameter. Its negative branch describes a different form-factor distortion, such as one from a sign-changing charge distribution.",
  "The result pertains to compositeness-like departures parameterized by this form factor. Model inputs, the proton parton distributions and the quoted confidence procedure define what the bound means."
 ],
 "interactive_ideas": [
  {
   "idea": "Overlay the pointlike prediction and the two ZEUS exclusion curves from Figure 3 on a normalized scattering plot. Let the reader highlight low or high Q².",
   "shows": "How positive and negative form-factor distortions change scattering in opposite directions and why the high-transfer data help constrain them.",
   "facts": [
    1,
    3,
    5
   ]
  },
  {
   "idea": "For a chosen trial form-factor effect, animate simplified simulated repeats and mark the fitted statistic from the real data. Label the simulation illustrative.",
   "shows": "How a frequentist exclusion compares an observed statistic with the spread expected if a trial effect were true.",
   "facts": [
    1,
    3
   ]
  }
 ],
 "unreachable": []
}
