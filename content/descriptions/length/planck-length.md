---
dimension: length
item_name: Planck Length
summary_short: Built from three fundamental physical constants, the Planck length is a benchmark for theories that bring quantum mechanics and gravity together.
content_status: curated
facts:
  citations:
  - id: 1
    tier: standard
    publisher: CODATA / NIST
    year: 2025
    title: 'CODATA recommended values of the fundamental physical constants: 2022'
    url: https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=45
    locator: Table XXXIII, Universal, p. 025002-45
    figure: The Planck length is 1.616 255(18) × 10⁻³⁵ m and the Planck time is 5.391 247(60) × 10⁻⁴⁴ s. The table lists G = 6.674 30(15) × 10⁻¹¹ m³ kg⁻¹ s⁻², with exact values for h, ℏ and c.
  - id: 2
    tier: standard
    publisher: BIPM
    year: 2026
    title: The International System of Units (SI), 9th edition, version 4.01
    url: https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf/2d2b50bf-f2b4-9661-f402-5f9d66e4b507?download=true&t=1780410776583&version=7.0#page=14
    locator: §2.2, Table 1, printed p. 124
    figure: The SI fixes the speed of light in vacuum at 299 792 458 m/s and the Planck constant at 6.626 070 15 × 10⁻³⁴ J s.
  - id: 3
    tier: primary
    publisher: Annalen der Physik
    year: 1900
    title: Ueber irreversible Strahlungsvorgänge
    url: https://uni-tuebingen.de/fileadmin/Uni_Tuebingen/Fakultaeten/MathePhysik/Institute/IAP/Forschung/MOettel/Geburt_QM/planck_AnnPhys_306_69_1900.pdf#page=54
    locator: Max Planck, §26, Natürliche Maasseinheiten, printed p. 122, university-hosted scan
    figure: Planck lists a natural unit of length of 4.13 × 10⁻³³ cm alongside natural units of mass, time and temperature.
  - id: 4
    tier: review
    publisher: Living Reviews in Relativity
    year: 2013
    title: Minimal Length Scale Scenarios for Quantum Gravity
    url: https://link.springer.com/content/pdf/10.12942/lrr-2013-2.pdf#page=10
    locator: Sabine Hossenfelder, §2, A Minimal History, final paragraphs, p. 10
    figure: The author discusses the Planck length as a scale appearing in short-distance gravity arguments and in proposed quantum theories of gravity.
  - id: 5
    tier: review
    publisher: Living Reviews in Relativity
    year: 2013
    title: Minimal Length Scale Scenarios for Quantum Gravity
    url: https://link.springer.com/content/pdf/10.12942/lrr-2013-2.pdf#page=66
    locator: Sabine Hossenfelder, §6, Summary, p. 66
    quote: We have also seen that the minimal length scale is not necessarily the Planck length.
  derivation:
  - h={6.626\,070\,15\times10^{-34}}^{[2]}\,\mathrm{J\,s},\quad \hbar=\frac{h}{2\pi},\quad c=299\,792\,458^{[2]}\,\mathrm{m\,s^{-1}}
  - G={6.674\,30(15)\times10^{-11}}^{[1]}\,\mathrm{m^3\,kg^{-1}\,s^{-2}}
  - \ell_{\mathrm P}=\sqrt{\frac{\hbar G}{c^3}}=\sqrt{\frac{hG}{2\pi c^3}}\approx1.616255\times10^{-35}\,\mathrm m
  - \left[\frac{\hbar G}{c^3}\right]=\frac{(\mathrm{kg\,m^2\,s^{-1}})(\mathrm{m^3\,kg^{-1}\,s^{-2}})}{\mathrm{m^3\,s^{-3}}}=\mathrm{m^2}
  - \frac{u(\ell_{\mathrm P})}{\ell_{\mathrm P}}=\frac{u(G)}{2G}\approx1.1\times10^{-5},\qquad u(\ell_{\mathrm P})\approx1.8\times10^{-40}\,\mathrm m
  assumptions:
  - Use the modern CODATA convention ℏ = h/(2π), with the SI speed of light in vacuum.
  - Propagate the standard uncertainty in G through the square root to first order. h and c are exact in SI.
  - The numerical value defines a natural unit. Statements about a physical limit on resolution depend on proposed quantum-gravity models.
  interactive: planck-probe
  interactive_sources:
  - tier: reference
    publisher: Living Reviews in Relativity
    year: 2013
    title: Minimal Length Scale Scenarios for Quantum Gravity
    url: https://link.springer.com/content/pdf/10.12942/lrr-2013-2.pdf#page=13
    locator: Hossenfelder, §3.1.2, inverse-energy focusing argument, p. 13
    quote: better the particle can be focused.
  - tier: reference
    publisher: OpenStax
    year: 2016
    title: University Physics Volume 3
    url: https://openstax.org/books/university-physics-volume-3/pages/6-3-the-compton-effect
    locator: Ling, Sanny and Moebs, §6.3 The Compton Effect, Eq. (6.19)
    quote: E_f = hf = hc/λ.
  - tier: reference
    publisher: Living Reviews in Relativity
    year: 2013
    title: Minimal Length Scale Scenarios for Quantum Gravity
    url: https://link.springer.com/content/pdf/10.12942/lrr-2013-2.pdf#page=67
    locator: Hossenfelder, §5.3, opening discussion of what the arguments imply for spatial resolution, p. 67
    quote: a lower bound on the spatial resolution
  - tier: reference
    publisher: ATLAS Experiment at CERN
    year: 2026
    title: The hunt for quantum black holes ventures into the energy frontier
    url: https://www.atlas.cern/Updates/Briefing/Quantum-Black-Holes-Run3
    locator: Run 3 dataset paragraph, proton–proton collision energy
    quote: at a record collision energy of 13.6 TeV
---

The Planck length is a benchmark for [quantum gravity](https://en.wikipedia.org/wiki/Quantum_gravity), theories that bring quantum mechanics and gravity together at short distances.[^4] Built from three fundamental physical constants, this natural unit is how far light travels through empty space in about 5.39 × 10⁻⁴⁴ seconds, a span called the Planck time.[^1] In 1900, Max Planck published natural units of length, mass, time, and temperature.[^3] Whether nature has a smallest measurable distance remains an open question, and models that propose one can give different scales.[^4][^5]
