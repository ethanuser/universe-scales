---
dimension: length
item_name: Proton Radius
summary_short: A proton's charge radius describes the spread of its electric charge, and measuring it sparked the proton-radius puzzle when methods disagreed.
content_status: curated
facts:
  citations:
  - id: 1
    tier: standard
    publisher: CODATA / NIST
    year: 2025
    title: 'CODATA recommended values of the fundamental physical constants: 2022'
    url: https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=20
    locator: §IV.B, Table XVI and comparison (ii), p. 025002-20
    figure: The complete adjustment gives 0.84075(64) fm. Electronic hydrogen and deuterium spectroscopy alone gives 0.8529(43) fm, while the muonic-data adjustment gives 0.84060(66) fm. The report describes a 2.8-standard-deviation difference.
  - id: 2
    tier: standard
    publisher: BIPM
    year: 2026
    title: The International System of Units (SI), 9th edition, version 4.01
    url: https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf/2d2b50bf-f2b4-9661-f402-5f9d66e4b507?download=true&t=1780410776583&version=7.0#page=28
    locator: §3, Table 7, printed p. 138
    figure: The femto prefix means 10⁻¹⁵.
  - id: 3
    tier: primary
    publisher: Nature
    year: 2010
    title: The size of the proton
    url: https://www.agpohl.physik.uni-mainz.de/files/2022/01/Nature_2010_Pohl.pdf#page=1
    locator: Pohl et al., abstract, Eq. (1) and discussion, printed p. 213 (doi:10.1038/nature09250)
    figure: Muonic hydrogen gave 0.84184(67) fm, 5.0 standard deviations below the then-current CODATA value. The authors explain the enhancement of the finite-size effect in muonic S states.
  - id: 4
    tier: primary
    publisher: Physical Review Letters
    year: 2010
    title: High-Precision Determination of the Electric and Magnetic Form Factors of the Proton
    url: https://arxiv.org/pdf/1007.5076#page=1
    locator: Bernauer et al., abstract (Phys. Rev. Lett. 105, 242001)
    figure: Mainz electron scattering gave a charge radius of 0.879 fm with uncertainties of 0.005 statistical, 0.004 systematic, 0.002 model and 0.004 fit-group fm.
  - id: 5
    tier: primary
    publisher: Nature
    year: 2019
    title: A small proton charge radius from an electron–proton scattering experiment
    url: https://uebungen.physik.uni-heidelberg.de/c/image/d/vorlesung/20221/1489/PRAD.pdf#page=1
    locator: Xiong et al. (PRad), abstract and opening discussion, printed p. 147 (doi:10.1038/s41586-019-1721-2)
    figure: PRad reported 0.831 ± 0.007 (statistical) ± 0.012 (systematic) fm, consistent with the smaller radius. The introduction explains the zero-momentum slope method for electron scattering.
  - id: 6
    tier: standard
    publisher: CODATA / NIST
    year: 2021
    title: 'CODATA recommended values of the fundamental physical constants: 2018'
    url: https://physics.nist.gov/cuu/pdf/RevModPhys.93.025010.pdf#page=47
    locator: Table XXXI, proton rms charge radius row, p. 025010-47
    figure: The CODATA 2018 recommendation was 8.414(19) × 10⁻¹⁶ m, equivalent to 0.8414(19) fm.
  - id: 7
    tier: standard
    publisher: CODATA / NIST
    year: 2021
    title: 'CODATA recommended values of the fundamental physical constants: 2018'
    url: https://physics.nist.gov/cuu/pdf/RevModPhys.93.025010.pdf#page=57
    locator: §XXII.B.3, Proton radius and Rydberg constant, continuation, p. 025010-57
    quote: We can conclude that the proton-radius puzzle has largely been resolved.
  - id: 8
    tier: standard
    publisher: CODATA / NIST
    year: 2025
    title: 'CODATA recommended values of the fundamental physical constants: 2022'
    url: https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=21
    locator: §IV.B, Figure 1 caption and text immediately below, p. 025002-21
    figure: The 2018 adjustment was the first to use muonic hydrogen and deuterium Lamb shifts and also included scattering. The 2022 adjustment omitted the scattering inputs.
  - id: 9
    tier: standard
    publisher: CODATA / NIST
    year: 2025
    title: 'CODATA recommended values of the fundamental physical constants: 2022'
    url: https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=4
    locator: §I.B.4, continuation, p. 025002-4
    quote: The proton radius “puzzle” is not yet solved.
  - id: 10
    tier: primary
    publisher: Nature
    year: 2026
    title: Sub-part-per-trillion test of the Standard Model with atomic hydrogen
    url: https://pure.mpg.de/rest/items/item_3694690/component/file_3694691/content#page=6
    locator: Maisenbacher, Wirthl et al., Eq. (9), printed p. 850 (doi:10.1038/s41586-026-10124-3)
    figure: Combining the ordinary-hydrogen 2S–6P measurement with 1S–2S gives 0.8406(15) fm, in agreement with muonic hydrogen.
  derivation:
  - r_p=\bigl(0.84075^{[1]}\pm0.00064^{[1]}\bigr)\,\mathrm{fm}
  - r_p=\bigl(0.84075^{[1]}\pm0.00064^{[1]}\bigr)\,\mathrm{fm}\,\bigl({10^{-15}}^{[2]}\,\mathrm{m/fm}\bigr)=\bigl(8.4075\pm0.0064\bigr)\times10^{-16}\,\mathrm m
  assumptions:
  - Use the rms electric charge radius convention. The scattering form-factor slope defines the same low-momentum quantity targeted by the finite-size terms in spectroscopy.
  - The CODATA entry is the recommended joint 2022 adjustment, with uncertainties expanded to account for input inconsistencies. The historical determinations and the 2026 laser result have their own uncertainty budgets.
  - The 2.8-standard-deviation comparison refers to two spectroscopy-only subsets of the 2022 adjustment. The historical scattering discrepancy is a different comparison.
  interactive: proton-radius-history
  interactive_sources:
  - tier: primary
    publisher: Nature
    year: 2010
    title: The size of the proton
    url: https://web.mit.edu/OLYMPUS/DOCUMENTS/nature09250.pdf#page=1
    locator: Pohl et al., Nature 466, 213–216, paragraph preceding Eq. (1), p. 213
    quote: Effects of the finite size of the proton on the muonic S states are thus enhanced.
  - tier: primary
    publisher: Nature
    year: 2019
    title: A small proton charge radius from an electron–proton scattering experiment
    url: https://indico-tdli.sjtu.edu.cn/event/171/contributions/611/attachments/291/478/ProtonRadiusEPScattering-s41586-019-1721-2.pdf#page=1
    locator: Xiong et al., Nature 575, 147–150, first main-text paragraph, p. 147, and Eq. (1) and the paragraph preceding it, p. 149
    quote: the slope of the extracted proton electric form factor
  measurements:
  - label: CREMA
    year: 2010
    value_fm: 0.84184
    sigma_fm: 0.00067
    method: muonic
    url: https://web.mit.edu/OLYMPUS/DOCUMENTS/nature09250.pdf#page=1
  - label: Mainz A1
    year: 2010
    value_fm: 0.879
    sigma_fm: 0.008
    method: electron
    url: https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.105.242001
  - label: JLab
    year: 2011
    value_fm: 0.875
    sigma_fm: 0.01
    method: electron
    url: https://arxiv.org/pdf/1102.0318#page=2
  - label: CODATA 2010
    year: 2012
    value_fm: 0.8775
    sigma_fm: 0.0051
    method: codata
    url: https://srd.nist.gov/jpcrdreprint/1.4724320.pdf#page=71
  - label: CREMA
    year: 2013
    value_fm: 0.84087
    sigma_fm: 0.00039
    method: muonic
    url: https://www.science.org/doi/10.1126/science.1230016#abstract
  - label: CREMA
    year: 2016
    value_fm: 0.8356
    sigma_fm: 0.002
    method: muonic
    url: https://isidore.co/misc/Physics%20papers%20and%20books/Zotero/storage/DFHZW7G3/Pohl%20et%20al.%20-%202016%20-%20Laser%20spectroscopy%20of%20muonic%20deuterium.pdf#page=4
  - label: CODATA 2014
    year: 2016
    value_fm: 0.8751
    sigma_fm: 0.0061
    method: codata
    url: https://pml.nist.gov/cuu/pdf/CODATA_RMP2016.pdf#page=58
  - label: Beyer
    year: 2017
    value_fm: 0.8335
    sigma_fm: 0.0095
    method: hydrogen
    url: https://www.agpohl.physik.uni-mainz.de/files/2019/04/Science_2017_Beyer.pdf#page=6
  - label: Fleurbaey
    year: 2018
    value_fm: 0.877
    sigma_fm: 0.013
    method: hydrogen
    url: https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.120.183001
  - label: Bezginov
    year: 2019
    value_fm: 0.833
    sigma_fm: 0.01
    method: hydrogen
    url: https://indico.global/event/11231/attachments/47890/90695/1007.full.pdf#page=6
  - label: PRad
    year: 2019
    value_fm: 0.831
    sigma_fm: 0.014
    method: electron
    url: https://indico-tdli.sjtu.edu.cn/event/171/contributions/611/attachments/291/478/ProtonRadiusEPScattering-s41586-019-1721-2.pdf#page=1
  - label: Grinin
    year: 2020
    value_fm: 0.8482
    sigma_fm: 0.0038
    method: hydrogen
    url: https://www.agpohl.physik.uni-mainz.de/files/2022/01/Science_2020_Grinin.pdf#page=1
  - label: Mainz ISR
    year: 2021
    value_fm: 0.878
    sigma_fm: 0.033
    method: electron
    url: https://d-nb.info/1235210189/34#page=1
  - label: CODATA 2018
    year: 2021
    value_fm: 0.8414
    sigma_fm: 0.0019
    method: codata
    url: https://physics.nist.gov/cuu/pdf/RevModPhys.93.025010.pdf#page=47
  - label: Brandt
    year: 2022
    value_fm: 0.8584
    sigma_fm: 0.0051
    method: hydrogen
    url: https://link.aps.org/accepted/10.1103/PhysRevLett.128.023001#page=2
  - label: Pachucki et al.
    year: 2024
    value_fm: 0.8406
    sigma_fm: 0.00039
    method: muonic
    url: https://users.fuw.edu.pl/~krp/papers/muonic_codata.pdf#page=4
  - label: CODATA 2022
    year: 2025
    value_fm: 0.84075
    sigma_fm: 0.00064
    method: codata
    url: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958143#page=47
  - label: Maisenbacher
    year: 2026
    value_fm: 0.8406
    sigma_fm: 0.0015
    method: hydrogen
    url: https://arxiv.org/pdf/2602.14980#page=6
  - label: Bullis
    year: 2026
    value_fm: 0.8433
    sigma_fm: 0.0031
    method: hydrogen
    url: https://journals.aps.org/prl/abstract/10.1103/lgl2-6cb8
---

A proton's charge radius describes the spread of its electric charge,[^1][^5] yet measuring it sparked the [proton-radius puzzle](https://en.wikipedia.org/wiki/Proton_radius_puzzle).[^3][^7][^8] Replacing hydrogen's electron with a muon, a heavier particle more likely to be near the proton, makes atomic energy levels more sensitive to that spread.[^3] In 2010, muon hydrogen gave a smaller radius than the standard value,[^3][^7][^8] while scattering electrons off protons gave a larger one.[^4] Reference tables adopted the smaller radius in 2018,[^6][^7][^8] later scattering supported it,[^3][^5] and despite lingering tension between ordinary and muon atoms,[^1][^9] a 2026 ordinary-hydrogen laser measurement agreed.[^10]
