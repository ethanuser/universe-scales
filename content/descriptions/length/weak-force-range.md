---
dimension: length
item_name: Weak Force Range
summary_short: This tiny distance is the reach of the charge-changing weak force that starts solar fusion, set by its carrier particle's mass.
content_status: curated
facts:
  citations:
  - id: 1
    tier: reference
    publisher: University of Sheffield
    year: 2026
    title: Fermions, bosons and interactions, MPS328 Particle Physics Lecture Notes
    url: https://sheffield-mps.github.io/MPS328/MPS328_Unit3.html#the-yukawa-potential-and-interaction-range
    locator: Davide Costanzo, §3.2, equation for the static Yukawa potential and Example 3.2
    figure: For a massive mediator the static potential has an exp(−r/R)/r dependence with R = ℏ/(mc). The worked example applies it to W exchange, and the section identifies the neutral Z as another weak mediator.
  - id: 2
    tier: standard
    publisher: CODATA / NIST
    year: 2025
    title: 'CODATA recommended values of the fundamental physical constants: 2022'
    url: https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=45
    locator: Table XXXIII, Universal, ℏc row, p. 025002-45
    figure: ℏc is exact and is printed as 197.326 980 4… MeV fm.
  - id: 3
    tier: review
    publisher: Particle Data Group
    year: 2024
    title: 'Review of Particle Physics: W boson listing'
    url: https://pdg.lbl.gov/2024/listings/rpp2024-list-w-boson.pdf#page=1
    locator: W MASS, commentary item 1, p. 1
    figure: The 2024 review quotes a world-average W mass of 80 369.2 ± 13.3 MeV in natural units.
  - id: 4
    tier: review
    publisher: Particle Data Group
    year: 2026
    title: Mass and Width of the W Boson
    url: https://pdg.lbl.gov/2026/reviews/rpp2026-rev-w-mass.pdf#page=2
    locator: Review §54, May 2026 combination and Figure 54.1, p. 2
    figure: The quoted world average is 80 362.5 ± 7.7 MeV in natural units. The all-input combination has a 0.06% compatibility probability, while removing CDF Run II yields 96.9%. The figure shows the omitted CDF result at 80.4335 ± 0.0094 GeV.
  - id: 5
    tier: standard
    publisher: BIPM
    year: 2026
    title: The International System of Units (SI), 9th edition, version 4.01
    url: https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf/2d2b50bf-f2b4-9661-f402-5f9d66e4b507?download=true&t=1780410776583&version=7.0#page=28
    locator: §3, Table 7, printed p. 138
    figure: The femto prefix means 10⁻¹⁵ and atto means 10⁻¹⁸.
  - id: 6
    tier: review
    publisher: Particle Data Group
    year: 2026
    title: Mass and Width of the W Boson
    url: https://pdg.lbl.gov/2026/reviews/rpp2026-rev-w-mass.pdf#page=1
    locator: Review §54, opening discussion and hadron-collider method, p. 1
    figure: The W was discovered in 1983. At hadron colliders the charged electron or muon and the missing transverse momentum from the neutrino constrain the W mass. The review defines the mass through a Breit–Wigner with mass-dependent width.
  - id: 7
    tier: review
    publisher: Reviews of Modern Physics
    year: 2025
    title: 'Solar fusion III: New data and theory for hydrogen-burning stars'
    url: https://www1.psfc.mit.edu/research/hedp/Papers/Acharya_RMP-2025.pdf#page=15
    locator: Acharya et al., §III and §III.A, the initial pp reaction, p. 035002-15
    figure: The initial pp-chain reaction is p + p → d + e⁺ + νe. The review gives the vector and axial-vector weak couplings in the expression used to calculate the rate.
  derivation:
  - R_W=\frac{\hbar}{m_Wc}=\frac{\hbar c}{m_Wc^2},\qquad \hbar c={197.326\,980\,4\ldots}^{[2]}\,\mathrm{MeV\,fm}
  - R_{W,\mathrm{2024}}\approx \frac{197.326\,980\,4^{[2]}\,\mathrm{MeV\,fm}}{80\,369.2^{[3]}\,\mathrm{MeV}}\bigl({10^{-15}}^{[5]}\,\mathrm{m/fm}\bigr)\approx2.4552562474181655\times10^{-18}\,\mathrm m
  - R_{W,\mathrm{2026}}\approx \frac{197.326\,980\,4^{[2]}\,\mathrm{MeV\,fm}}{80\,362.5^{[4]}\,\mathrm{MeV}}\bigl({10^{-15}}^{[5]}\,\mathrm{m/fm}\bigr)\approx2.45546\times10^{-18}\,\mathrm m
  - u(R_{W,\mathrm{2026}})=R_{W,\mathrm{2026}}\frac{7.7^{[4]}\,\mathrm{MeV}}{80\,362.5^{[4]}\,\mathrm{MeV}}\approx2.4\times10^{-22}\,\mathrm m
  assumptions:
  - Use the charged W exchange scale in a static Yukawa approximation. The exponential tail extends past the e-folding distance.
  - PDG reports masses in MeV in natural units. In the expression with explicit c, use the tabulated number as mWc² in MeV.
  - Use PDG's Breit–Wigner mass convention and propagate its quoted mass uncertainty to first order. ℏc and the metric conversion are exact.
  interactive: weak-yukawa
  interactive_sources:
  - tier: reference
    publisher: University of Sheffield
    year: 2026
    title: Fermions, bosons and interactions, MPS328 Particle Physics Lecture Notes
    url: https://sheffield-mps.github.io/MPS328/MPS328_Unit3.html#the-yukawa-potential-and-interaction-range
    locator: Costanzo, §3.2, static Yukawa solution and massless limit. The overlap for equally normalized curves follows by taking r/R ≪ 1.
    quote: Yukawa form of the potential
  - tier: reference
    publisher: Springer
    year: 2017
    title: Gauge Theories and the Standard Model
    url: https://link.springer.com/chapter/10.1007/978-3-319-51920-3_1
    locator: Altarelli, Eq. (1.5) and accompanying comparison of the charged-current coupling with the QED fine-structure constant
    quote: analogous to the fine-structure constant α of QED
  - tier: reference
    publisher: University of Sheffield
    year: 2026
    title: Weak interactions and invariance principles, MPS328 Particle Physics Lecture Notes
    url: https://sheffield-mps.github.io/MPS328/MPS328_Unit6.html
    locator: Costanzo, following Fig. 6.4, paragraph on the W and the Z
    quote: a weak neutral current, propagated by a third boson, the Z⁰.
---

This tiny length is the reach of the charge-changing weak force that starts the Sun's proton-proton fusion chain.[^1][^7] It acts through the exchange of the W boson, a charged carrier particle discovered in 1983; its mass sets the scale, since heavier carriers give shorter ranges.[^1][^6] The force does not stop abruptly: at this distance, the exponential factor in the [Yukawa potential](https://en.wikipedia.org/wiki/Yukawa_potential), which describes how such forces fade, falls to about 37%.[^1] The neutral Z boson also carries the weak force, with a range set by its own mass.[^1]
