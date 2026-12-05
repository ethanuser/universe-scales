---
dimension: length
item_name: Tau Compton Wavelength
summary_short: The tau's Compton wavelength is a quantum length set by the particle's mass, roughly one 3,477th of the electron's.
content_status: curated
facts:
  citations:
  - id: 1
    tier: standard
    publisher: CODATA / NIST
    year: 2025
    title: 'CODATA recommended values of the fundamental physical constants: 2022'
    url: https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=47
    locator: Table XXXIII, ordinary and reduced tau Compton wavelength rows, p. 025002-47
    figure: The ordinary wavelength is 6.977 71(47) × 10⁻¹⁶ m and the reduced wavelength is 1.110 538(75) × 10⁻¹⁶ m. Each has a relative standard uncertainty of 6.8 × 10⁻⁵.
  - id: 2
    tier: standard
    publisher: CODATA / NIST
    year: 2025
    title: 'CODATA recommended values of the fundamental physical constants: 2022'
    url: https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=46
    locator: Table XXXIII, Tau, p. 025002-46
    figure: The tau rest energy is 1 776.86(12) MeV and the tau-to-electron mass ratio is 3 477.23(23) in the CODATA compilation.
  - id: 3
    tier: standard
    publisher: CODATA / NIST
    year: 2025
    title: 'CODATA recommended values of the fundamental physical constants: 2022'
    url: https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=45
    locator: Table XXXIII, Universal, h, ℏ and ℏc rows, p. 025002-45
    figure: The derived exact ℏc is printed as 197.326 980 4… MeV fm. The h and ℏ rows also give the SI constants.
  - id: 4
    tier: standard
    publisher: BIPM
    year: 2026
    title: The International System of Units (SI), 9th edition, version 4.01
    url: https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf/2d2b50bf-f2b4-9661-f402-5f9d66e4b507?download=true&t=1780410776583&version=7.0#page=28
    locator: §3, Table 7, printed p. 138
    figure: A femtometer is exactly 10⁻¹⁵ meters.
  - id: 5
    tier: review
    publisher: Particle Data Group
    year: 2026
    title: 'Review of Particle Physics: τ listing'
    url: https://pdgweb.lbl.gov/2026/listings/rpp2026-list-tau.pdf#page=1
    locator: τ heading, τ MASS table and footnote 3, p. 1
    figure: PDG averages the mass to 1 776.93 ± 0.09 MeV in natural units. It identifies Perl et al. (1975) as the discovery paper and describes tau-pair production near threshold as consistent with a pointlike spin-½ particle.
  - id: 6
    tier: primary
    publisher: Physical Review Letters
    year: 1975
    title: Evidence for Anomalous Lepton Production in e⁺–e⁻ Annihilation
    url: https://www.slac.stanford.edu/pubs/slacreports/reports01/ssi92-034.pdf#page=5
    locator: Perl et al., abstract, printed p. 1489, original article reprinted in the SLAC proceedings
    figure: The paper reports opposite-charge electron–muon pairs with missing energy in electron–positron collisions, with no other charged particles or photons detected.
  - id: 7
    tier: primary
    publisher: Physical Review D
    year: 2023
    title: Measurement of the τ-lepton mass with the Belle II experiment
    url: https://arxiv.org/pdf/2305.19116#page=2
    locator: Belle II Collaboration, abstract and introduction, manuscript p. 2 (Phys. Rev. D 108, 032006)
    figure: Belle II extracted the mass from the upper edge of a pseudomass distribution constructed for tau decays to three charged pions and a neutrino. The result is 1 777.09 ± 0.08 (statistical) ± 0.11 (systematic) MeV/c².
  derivation:
  - \lambda_{C,\tau}=\frac{h}{m_\tau c}=\frac{2\pi\hbar c}{m_\tau c^2},\qquad \bar\lambda_{C,\tau}=\frac{\lambda_{C,\tau}}{2\pi}
  - \hbar c={197.326\,980\,4\ldots}^{[3]}\,\mathrm{MeV\,fm},\qquad 1\,\mathrm{fm}={10^{-15}}^{[4]}\,\mathrm m
  - \lambda_{C,\tau}^{\mathrm{CODATA}}\approx \frac{2\pi(197.326\,980\,4^{[3]}\,\mathrm{MeV\,fm})}{1\,776.86^{[2]}\,\mathrm{MeV}}\bigl({10^{-15}}^{[4]}\,\mathrm{m/fm}\bigr)\approx6.97771\times10^{-16}\,\mathrm m
  - u(\lambda_{C,\tau}^{\mathrm{CODATA}})\approx\lambda_{C,\tau}^{\mathrm{CODATA}}\frac{0.12^{[2]}}{1\,776.86^{[2]}}\approx4.7\times10^{-20}\,\mathrm m
  - \lambda_{C,\tau}^{\mathrm{PDG\,2026}}\approx\frac{2\pi(197.326\,980\,4^{[3]}\,\mathrm{MeV\,fm})}{1\,776.93^{[5]}\,\mathrm{MeV}}\bigl({10^{-15}}^{[4]}\,\mathrm{m/fm}\bigr)\approx6.97744\times10^{-16}\,\mathrm m
  - u(\lambda_{C,\tau}^{\mathrm{PDG\,2026}})\approx\lambda_{C,\tau}^{\mathrm{PDG\,2026}}\frac{0.09^{[5]}}{1\,776.93^{[5]}}\approx3.5\times10^{-20}\,\mathrm m
  assumptions:
  - Use h/(mτc) for the catalog and quote ℏ/(mτc) explicitly when discussing the reduced convention.
  - Use rest mass, or equivalently divide hc by the rest energy mτc². PDG quotes mass in MeV in natural units.
  - The length is derived from the particle's mass. The associated uncertainty comes from mass measurements, with exact h and c in SI.
  interactive: tau-squeeze
  interactive_sources:
  - tier: reference
    publisher: Cambridge University Press
    year: 2008
    title: 'Modern Quantum Field Theory: A Concise Introduction'
    url: https://api.pageplace.de/preview/DT0400.9780511426711_A24403879/preview-9780511426711_A24403879.pdf#page=16
    locator: Tom Banks, §1.2 Why quantum field theory?, pp. 4–6, especially the localization and pair-production paragraph on p. 6
    quote: To localize a particle more precisely we would have to probe it with higher momenta.
  - tier: standard
    publisher: CODATA / NIST
    year: 2025
    title: 'CODATA recommended values of the fundamental physical constants: 2022'
    url: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958143#page=47
    locator: Table XXXIII, tau Compton wavelength and reduced tau Compton wavelength rows, p. 025002-47
    quote: 6.977 71(47) × 10⁻¹⁶ m
---

The tau's [Compton wavelength](https://en.wikipedia.org/wiki/Compton_wavelength) is a quantum length roughly one 3,477th of the electron's, because the tau is a particle about 3,477 times as massive.[^1][^2][^3] It is found by dividing Planck's constant by the particle's mass at rest and the speed of light.[^1][^2][^3] Yet collisions with just enough energy to create pairs of taus produce them at a rate consistent with a pointlike particle.[^5] Evidence for the tau emerged in 1975 from collisions that left an electron and another particle of opposite charge, plus missing energy.[^5][^6]
