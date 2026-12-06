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
    figure: 'The Planck length is [[1.616255(18)e-35 m]] and the Planck time is [[5.391247(60)e-44 s]]. The table lists G = [[6.67430(15)e-11 m^3 kg^-1 s^-2]], with exact values for h, ℏ and c.'
  - id: 2
    tier: standard
    publisher: BIPM
    year: 2026
    title: The International System of Units (SI), 9th edition, version 4.01
    url: https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf/2d2b50bf-f2b4-9661-f402-5f9d66e4b507?download=true&t=1780410776583&version=7.0#page=14
    locator: §2.2, Table 1, printed p. 124
    figure: 'The SI fixes the speed of light in vacuum at [[299792458 m/s]] and the Planck constant at [[6.62607015e-34 J s]].'
  - id: 3
    tier: primary
    publisher: Annalen der Physik
    year: 1900
    title: Ueber irreversible Strahlungsvorgänge
    url: https://uni-tuebingen.de/fileadmin/Uni_Tuebingen/Fakultaeten/MathePhysik/Institute/IAP/Forschung/MOettel/Geburt_QM/planck_AnnPhys_306_69_1900.pdf#page=54
    locator: Max Planck, §26, Natürliche Maasseinheiten, printed p. 122, university-hosted scan
    figure: 'Planck lists a natural unit of length of [[4.13e-33 cm]] alongside natural units of mass, time and temperature.'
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
  - id: 6
    tier: standard
    publisher: CODATA / NIST
    year: 2024
    title: proton rms charge radius
    url: https://physics.nist.gov/cgi-bin/cuu/Value?rp
    locator: 2022 CODATA recommended value
    figure: 'The proton rms charge radius is [[8.4075(64)e-16 m]].'
  derivation:
  - say: Start with three constants. $\hbar$ ("h-bar") is Planck's constant divided by $2\pi$ and sets the size of quantum effects, $G$ sets the strength of gravity, and $c$ is the speed of light.
    tex: \begin{aligned}\hbar &= 1.054\,571\,817\times10^{-34}\ \mathrm{J\,s}\\ G &= 6.674\,30\times10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}\\ c &= 2.997\,924\,58\times10^{8}\ \mathrm{m\,s^{-1}}\end{aligned}
    cite: [1, 2]
  - say: Multiply $\hbar$ by $G$ and divide by $c^3$. Every unit cancels except meters squared, so the square root is a length.
    tex: \ell_{\mathrm P} = \sqrt{\frac{\hbar\,G}{c^{3}}}
  - say: Put in the numbers. $\hbar G \approx 7.039\times10^{-45}$ and $c^3 \approx 2.694\times10^{25}$ (SI units).
    tex: \begin{aligned}\ell_{\mathrm P} &= \sqrt{\frac{7.039\times10^{-45}}{2.694\times10^{25}}}\ \mathrm m\\ &= \sqrt{2.612\times10^{-70}}\ \mathrm m\\ &\approx 1.616\times10^{-35}\ \mathrm m\end{aligned}
    cite: [1]
  - say: Light crosses that distance in one Planck time.
    tex: \begin{aligned}t_{\mathrm P} &= \frac{\ell_{\mathrm P}}{c}\\ &= \frac{1.616\times10^{-35}\ \mathrm m}{2.998\times10^{8}\ \mathrm{m\,s^{-1}}}\\ &\approx 5.39\times10^{-44}\ \mathrm s\end{aligned}
    cite: [1]
  - say: The figure's black hole. Light whose wave is $\lambda$ long carries energy $E = hc/\lambda$, and a black hole holding that energy has radius $2GE/c^4$. The two lengths meet when they are equal.
    tex: \begin{aligned}\frac{2G}{c^{4}}\cdot\frac{hc}{\lambda} &= \lambda\\ \lambda &= \sqrt{\frac{2hG}{c^{3}}} = \sqrt{4\pi}\;\ell_{\mathrm P}\\ &\approx 5.7\times10^{-35}\ \mathrm m\end{aligned}
  - say: That is about 3.5 Planck lengths. Rough arguments like this give the scale where gravity and quantum effects collide, not an exact boundary.
    cite: [4]
  assumptions:
  - Uses the CODATA 2022 values; $h$ and $c$ are exact in the SI, and $G$ is known to about 2 parts in 100,000.
  - The black hole in the figure is the Schwarzschild radius of the light's energy. This is a thought experiment, not a calculation from a full theory of quantum gravity.
  - The Planck length is a natural unit. Whether it is a physical smallest length depends on quantum-gravity models, which disagree.
  uncertainty:
    standard: 1.8e-40
    cite: 1
  interactive: planck-probe
  interactive_sources:
  - tier: reference
    publisher: Living Reviews in Relativity
    year: 2013
    title: Minimal Length Scale Scenarios for Quantum Gravity
    url: https://link.springer.com/content/pdf/10.12942/lrr-2013-2.pdf#page=13
    locator: Hossenfelder, §3.1.2, inverse-energy focusing argument, p. 13
    for: hole
    quote: better the particle can be focused.
  - tier: reference
    publisher: OpenStax
    year: 2016
    title: University Physics Volume 3
    url: https://openstax.org/books/university-physics-volume-3/pages/6-3-the-compton-effect
    locator: Ling, Sanny and Moebs, §6.3 The Compton Effect, Eq. (6.19)
    for: wave
    quote: E_f = hf = hc/λ.
  - tier: reference
    publisher: Living Reviews in Relativity
    year: 2013
    title: Minimal Length Scale Scenarios for Quantum Gravity
    url: https://link.springer.com/content/pdf/10.12942/lrr-2013-2.pdf#page=67
    locator: Hossenfelder, §5.3, opening discussion of what the arguments imply for spatial resolution, p. 67
    for: planck
    quote: a lower bound on the spatial resolution
  - tier: reference
    publisher: ATLAS Experiment at CERN
    year: 2026
    title: The hunt for quantum black holes ventures into the energy frontier
    url: https://www.atlas.cern/Updates/Briefing/Quantum-Black-Holes-Run3
    locator: Run 3 dataset paragraph, proton–proton collision energy
    for: lhc
    quote: at a record collision energy of 13.6 TeV
---
The Planck length is about [[1.6e-35 m]]. Stretch it to one millimeter and, at the same zoom, a single proton would be about [[11 ly]] across.[^1][^6] Nothing this small has ever been measured.

It comes from three numbers that run the universe: the speed of light, the strength of gravity, and [Planck's constant](https://en.wikipedia.org/wiki/Planck_constant), which sets the size of quantum effects. Combine them so that only a length is left and this is what you get.[^1] Max Planck first wrote down a length like it in 1900.[^3] Light crosses it in about [[5.4e-44 s]], the Planck time.[^1]

Why might it matter? To see something small you need light with a short wave, and the shorter the wave, the more energy it carries. Squeeze enough energy into a small space and it becomes a black hole. Shrink the size you want to see and watch the two meet.[^4]

[^figure]

Near the Planck length, the light you would need to see a distance would hide it inside a black hole. That is why many physicists expect space to stop being smooth somewhere around here. No experiment comes close, though, and theories of [quantum gravity](https://en.wikipedia.org/wiki/Quantum_gravity) disagree about whether a smallest length exists or exactly where it would be.[^5]
