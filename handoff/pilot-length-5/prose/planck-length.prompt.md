You review and write for Universe Scales, a site that places things on scales from the
Planck length to the observable universe. Below is a fact sheet gathered by another model for the
Length item "Planck Length", and the item's current description.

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
The Planck length combines the constants of quantum mechanics, gravity and relativity. It is about twenty orders of magnitude smaller than a proton's charge radius. At such distances, our familiar theories give no complete account of how gravity and quantum effects work together. The number provides a benchmark for research into [quantum gravity](https://www.einstein-online.info/en/spotlight/quantum_gravity/).

FACT SHEET
{
 "item": "Planck Length",
 "value_check": {
  "stored_value_m": 1.616255e-35,
  "agrees": true,
  "best_value_m": 1.616255e-35,
  "uncertainty": "±1.8 × 10⁻⁴⁰ m (standard uncertainty, relative uncertainty 1.1 × 10⁻⁵, 2022 CODATA [1]).",
  "note": "The stored value matches the 2022 CODATA Planck length, √(ℏG/c³). This is a derived natural unit. A physical minimum length remains a hypothesis."
 },
 "citations": [
  {
   "id": 1,
   "tier": "standard",
   "publisher": "CODATA / NIST",
   "year": 2025,
   "title": "CODATA recommended values of the fundamental physical constants: 2022",
   "url": "https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=45",
   "locator": "Table XXXIII, Universal, p. 025002-45",
   "figure": "The Planck length is 1.616 255(18) × 10⁻³⁵ m and the Planck time is 5.391 247(60) × 10⁻⁴⁴ s. The table lists G = 6.674 30(15) × 10⁻¹¹ m³ kg⁻¹ s⁻², with exact values for h, ℏ and c."
  },
  {
   "id": 2,
   "tier": "standard",
   "publisher": "BIPM",
   "year": 2026,
   "title": "The International System of Units (SI), 9th edition, version 4.01",
   "url": "https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf/2d2b50bf-f2b4-9661-f402-5f9d66e4b507?download=true&t=1780410776583&version=7.0#page=14",
   "locator": "§2.2, Table 1, printed p. 124",
   "figure": "The SI fixes the speed of light in vacuum at 299 792 458 m/s and the Planck constant at 6.626 070 15 × 10⁻³⁴ J s."
  },
  {
   "id": 3,
   "tier": "primary",
   "publisher": "Annalen der Physik",
   "year": 1900,
   "title": "Ueber irreversible Strahlungsvorgänge",
   "url": "https://uni-tuebingen.de/fileadmin/Uni_Tuebingen/Fakultaeten/MathePhysik/Institute/IAP/Forschung/MOettel/Geburt_QM/planck_AnnPhys_306_69_1900.pdf#page=54",
   "locator": "Max Planck, §26, Natürliche Maasseinheiten, printed p. 122, university-hosted scan",
   "figure": "Planck lists a natural unit of length of 4.13 × 10⁻³³ cm alongside natural units of mass, time and temperature."
  },
  {
   "id": 4,
   "tier": "review",
   "publisher": "Living Reviews in Relativity",
   "year": 2013,
   "title": "Minimal Length Scale Scenarios for Quantum Gravity",
   "url": "https://link.springer.com/content/pdf/10.12942/lrr-2013-2.pdf#page=10",
   "locator": "Sabine Hossenfelder, §2, A Minimal History, final paragraphs, p. 10",
   "figure": "The author discusses the Planck length as a scale appearing in short-distance gravity arguments and in proposed quantum theories of gravity."
  },
  {
   "id": 5,
   "tier": "review",
   "publisher": "Living Reviews in Relativity",
   "year": 2013,
   "title": "Minimal Length Scale Scenarios for Quantum Gravity",
   "url": "https://link.springer.com/content/pdf/10.12942/lrr-2013-2.pdf#page=66",
   "locator": "Sabine Hossenfelder, §6, Summary, p. 66",
   "quote": "We have also seen that the minimal length scale is not necessarily the Planck length."
  }
 ],
 "derivation": [
  "h={6.626\\,070\\,15\\times10^{-34}}^{[2]}\\,\\mathrm{J\\,s},\\quad \\hbar=\\frac{h}{2\\pi},\\quad c=299\\,792\\,458^{[2]}\\,\\mathrm{m\\,s^{-1}}",
  "G={6.674\\,30(15)\\times10^{-11}}^{[1]}\\,\\mathrm{m^3\\,kg^{-1}\\,s^{-2}}",
  "\\ell_{\\mathrm P}=\\sqrt{\\frac{\\hbar G}{c^3}}=\\sqrt{\\frac{hG}{2\\pi c^3}}\\approx1.616255\\times10^{-35}\\,\\mathrm m",
  "\\left[\\frac{\\hbar G}{c^3}\\right]=\\frac{(\\mathrm{kg\\,m^2\\,s^{-1}})(\\mathrm{m^3\\,kg^{-1}\\,s^{-2}})}{\\mathrm{m^3\\,s^{-3}}}=\\mathrm{m^2}",
  "\\frac{u(\\ell_{\\mathrm P})}{\\ell_{\\mathrm P}}=\\frac{u(G)}{2G}\\approx1.1\\times10^{-5},\\qquad u(\\ell_{\\mathrm P})\\approx1.8\\times10^{-40}\\,\\mathrm m"
 ],
 "facts": [
  {
   "claim": "The Planck length is a natural unit formed from the reduced Planck constant, Newton's gravitational constant and the speed of light in vacuum.",
   "citations": [
    1
   ],
   "support": "Table XXXIII defines it as the square root of ℏG/c³."
  },
  {
   "claim": "The 2022 CODATA recommended value is 1.616255 × 10⁻³⁵ meters, with a standard uncertainty of 1.8 × 10⁻⁴⁰ meters.",
   "citations": [
    1
   ],
   "support": "The Planck length row gives 1.616 255(18) × 10⁻³⁵ m."
  },
  {
   "claim": "The uncertainty comes from the measured gravitational constant, since the SI fixes the Planck constant and the speed of light in vacuum exactly.",
   "citations": [
    1,
    2
   ],
   "support": "CODATA marks ℏ and c exact and gives G a nonzero uncertainty. BIPM §2.2 explains the exact defining constants."
  },
  {
   "claim": "A small fractional change in the gravitational constant produces about half as large a fractional change in the calculated Planck length.",
   "citations": [
    1
   ],
   "support": "Follows from the square-root dependence on G in Table XXXIII. Its relative uncertainties for G and the Planck length are 2.2 × 10⁻⁵ and 1.1 × 10⁻⁵."
  },
  {
   "claim": "In 1900, Max Planck published a natural unit of length alongside natural units of mass, time and temperature.",
   "citations": [
    3
   ],
   "support": "The last page of Planck's article lists numerical values for all four natural units."
  },
  {
   "claim": "Light traveling in vacuum covers one Planck length in one Planck time.",
   "citations": [
    1
   ],
   "support": "Table XXXIII defines Planck time as Planck length divided by c."
  },
  {
   "claim": "Physicists use the Planck length as a benchmark for theories that bring quantum mechanics and gravity together at short distances.",
   "citations": [
    4
   ],
   "support": "The end of §2 describes the scale's role in several approaches to quantum gravity."
  },
  {
   "claim": "Whether nature has a minimum measurable distance remains open, and models that propose one can give different scales.",
   "citations": [
    4,
    5
   ],
   "support": "The review distinguishes theoretical proposals and gives examples where the proposed minimum depends on other model parameters, including string theory."
  }
 ],
 "assumptions": [
  "Use the modern CODATA convention ℏ = h/(2π), with the SI speed of light in vacuum.",
  "Propagate the standard uncertainty in G through the square root to first order. h and c are exact in SI.",
  "The numerical value defines a natural unit. Statements about a physical limit on resolution depend on proposed quantum-gravity models."
 ],
 "interactive_ideas": [
  {
   "idea": "Let readers assemble the units of ℏ, G and c³, then reveal which units cancel before the square root.",
   "shows": "How three physical constants combine to produce a quantity with the dimension of length.",
   "facts": [
    1,
    2
   ]
  },
  {
   "idea": "Vary the input G within its quoted uncertainty and plot the fractional change in the derived quantity.",
   "shows": "Why the uncertainty of one measured constant sets the precision of the derived unit.",
   "facts": [
    1,
    2
   ]
  }
 ],
 "unreachable": []
}
