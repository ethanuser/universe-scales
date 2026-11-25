# Specific Heat Draft pass

Promoted all 26 requested items to Draft and added two sourced gap examples, bringing the dimension to 28 displayed Draft items. Xenon sits between mercury and silver and shows why gas phase alone tells little about heat capacity per kilogram. Deuterium sits between helium and ordinary hydrogen and shows how changing molecular mass shifts the scale. All original display names and IDs are preserved. The previously unselected Aluminum and Ice entity records remain queryable and are now explicitly hidden as duplicates of the displayed scenario records.

The dimension introduction explains constant-pressure gas values and distinguishes heating within a phase from latent heat. Source traces record the phase, temperature, pressure where relevant, material grade or sample, original units and calculation basis.

## Value audit

All catalog values are in J/(kg K). Fifteen existing display values changed. One formerly unselected Ice value was also revised so the duplicates agree. The remaining values were checked and retained at their representative rounding. The element calculations use the abridged standard atomic weights, interpreted as molar masses in g/mol. Ethanol uses the WebBook molar mass, and dry air uses the mass in the original equation-of-state paper. [CIAAW abridged standard atomic weights](https://www.ciaaw.org/abridged-atomic-weights.htm)

| Entry | Previous | Draft | Source figure and unit | Source and locator |
| --- | ---: | ---: | --- | --- |
| Lead | 128 | 130 | 26.836 J/(mol*K) | [NIST-JANAF Thermochemical Tables, 298.15 K row, Cp° column](https://janaf.nist.gov/tables/Pb-002.html) |
| Gold | 129 | 129 | 25.42 J/(mol*K) | [Furukawa et al., NSRDS-NBS 18, Table 6, 298.15 K row, Cp column](https://nvlpubs.nist.gov/nistpubs/Legacy/NSRDS/nbsnsrds18.pdf) |
| Mercury | 140 | 139.5 | 27.978 J/(mol*K) | [NIST-JANAF Thermochemical Tables, 298.15 K row, Cp° column](https://janaf.nist.gov/tables/Hg-002.html) |
| Silver | 235 | 235 | 25.35 J/(mol*K) | [Furukawa et al., NSRDS-NBS 18, Table 4, 298.15 K row, Cp column](https://nvlpubs.nist.gov/nistpubs/Legacy/NSRDS/nbsnsrds18.pdf) |
| Copper | 385 | 385 | 24.442 J/(mol*K) | [NIST-JANAF Thermochemical Tables, 298.15 K row, Cp° column](https://janaf.nist.gov/tables/Cu-002.html) |
| Iron | 449 | 449 | 25.094 J/(mol*K) | [NIST-JANAF Thermochemical Tables, 298.15 K row, Cp° column](https://janaf.nist.gov/tables/Fe-004.html) |
| Steel | 490 | 500 | 500 J/(kg*K) | [Outokumpu Core range datasheet, Table 7, Core 304/4301 row](https://www.outokumpu.com/en/products/product-ranges/-/media/files/products/core/outokumpu-core-range-datasheet.pdf?modified=20251117111909&revision=025e9931-a1d5-4c8f-8ff5-f881d38916da) |
| Silicon | 700 | 712 | 20.000 J/(mol*K) | [NIST-JANAF Thermochemical Tables, 298.15 K row, Cp° column](https://janaf.nist.gov/tables/Si-002.html) |
| Granite | 790 | 706 | 0.706 J/(g*K) | [Wang et al., section 3.3.1 and Figure 7a](https://link.springer.com/article/10.1007/s11440-020-00926-8) |
| Sand | 830 | 750 | 750 J/(kg*K) | [Vergnano et al., Table 2, virgin silica dry sand, specific heat capacity row](https://www.mdpi.com/2075-1702/12/6/414) |
| Glass | 840 | 880 | 0.88 kJ/(kg*K) | [Pilkington Technical Bulletin ATS-129, Physical and Mechanical Properties](https://www.pilkington.com/-/media/pilkingtonredesign/downloads/usa/architectural/technical-bulletins/ats-129---properties-of-soda-lime-silica-float-glass.pdf) |
| Concrete | 880 | 920 | 0.22 cal/(g*°C) | [U.S. Bureau of Reclamation DSO-2017-05, Basic Heat of Hydration Calculation, discussion following Equation 1](https://www.usbr.gov/ssle/damsafety/TechDev/DSOTechDev/DSO-2017-05.pdf) |
| Aluminum (hidden entity record) | 897 | 897 | 24.209 J/(mol*K) | [NIST-JANAF Thermochemical Tables, 298.15 K row, Cp° column](https://janaf.nist.gov/tables/Al-002.html) |
| Aluminum (displayed scenario record) | 900 | 897 | 24.209 J/(mol*K) | [NIST-JANAF Thermochemical Tables, 298.15 K row, Cp° column](https://janaf.nist.gov/tables/Al-002.html) |
| Air | 1005 | 1007 | 29.15 J/(mol*K) | [Lemmon et al., Table A2, 0.101325 MPa isobar, 300 K row, Cp column. Molar mass in Table 1.](https://trc.nist.gov/refprop/Documents/Air.pdf) |
| Wood | 1700 | 1700 | 1.7 kJ/(kg*K) | [USDA Forest Products Laboratory Wood Handbook, Chapter 4, Table 4–8, 300 K and 12% moisture column](https://research.fs.usda.gov/treesearch/62243) |
| Olive oil | 1970 | 1746 | 1.746 kJ/(kg*K) | [Fasina and Colley, Table 6, 35 °C row, olive oil column](https://www.tandfonline.com/doi/pdf/10.1080/10942910701586273) |
| Vegetable oil | 1970 | 1675 | 1.675 kJ/(kg*K) | [Fasina and Colley, Table 6, 35 °C row, soybean oil column](https://www.tandfonline.com/doi/pdf/10.1080/10942910701586273) |
| Steam | 2000 | 2044 | 2.04373 J/(g*K) | [NIST Chemistry WebBook, Isobaric Properties, Cp column](https://webbook.nist.gov/cgi/fluid.cgi?Action=Load&ID=C7732185&Type=IsoBar&Digits=6&TLow=110&THigh=110&TInc=1&P=101.325&RefState=DEF&TUnit=C&PUnit=kPa&DUnit=kg%2Fm3&HUnit=kJ%2Fkg&WUnit=m%2Fs&VisUnit=uPa%2As&STUnit=N%2Fm) |
| Ice (hidden entity record) | 2090 | 2100 | 2096.71391024 J/(kg*K) | [IAPWS R10-06(2009), Table 6, normal-pressure melting point column, Cp row](https://iapws.org/technical-guidance/release/Ice-2009) |
| Ice (displayed scenario record) | 2100 | 2100 | 2096.71391024 J/(kg*K) | [IAPWS R10-06(2009), Table 6, normal-pressure melting point column, Cp row](https://iapws.org/technical-guidance/release/Ice-2009) |
| Snow | 2100 | 2100 | 2100 J/(kg*K) | [Essery et al., section 4.4 and Table 2, JIM snow model constant ci](https://www.pure.ed.ac.uk/ws/portalfiles/portal/8522311/PDF_Esseryetal2013.pdf) |
| Ethanol | 2440 | 2440 | 112.4 J/(mol*K) | [NIST Chemistry WebBook, Constant pressure heat capacity of liquid, Petrov et al. row](https://webbook.nist.gov/cgi/cbook.cgi?Name=ethanol&cTC=on) |
| Lithium | 3580 | 3550 | 24.623 J/(mol*K) | [NIST-JANAF Thermochemical Tables, 298.15 K row, Cp° column](https://janaf.nist.gov/tables/Li-002.html) |
| Water | 4184 | 4184 | 4.18405 J/(g*K) | [NIST Chemistry WebBook, Isobaric Properties, Cp column](https://webbook.nist.gov/cgi/fluid.cgi?Action=Load&ID=C7732185&Type=IsoBar&Digits=6&TLow=20&THigh=20&TInc=1&P=101.325&RefState=DEF&TUnit=C&PUnit=kPa&DUnit=kg%2Fm3&HUnit=kJ%2Fkg&WUnit=m%2Fs&VisUnit=uPa%2As&STUnit=N%2Fm) |
| Ammonia | 4700 | 4780 | 4.77746 J/(g*K) | [NIST Chemistry WebBook, Isobaric Properties, Cp column](https://webbook.nist.gov/cgi/fluid.cgi?Action=Load&ID=C7664417&Type=IsoBar&Digits=6&TLow=25&THigh=25&TInc=1&P=1200&RefState=DEF&TUnit=C&PUnit=kPa&DUnit=kg%2Fm3&HUnit=kJ%2Fkg&WUnit=m%2Fs&VisUnit=uPa%2As&STUnit=N%2Fm) |
| Helium | 5190 | 5190 | 5.19320 J/(g*K) | [NIST Chemistry WebBook, Isobaric Properties, Cp column](https://webbook.nist.gov/cgi/fluid.cgi?Action=Load&ID=C7440597&Type=IsoBar&Digits=6&TLow=25&THigh=25&TInc=1&P=101.325&RefState=DEF&TUnit=C&PUnit=kPa&DUnit=kg%2Fm3&HUnit=kJ%2Fkg&WUnit=m%2Fs&VisUnit=uPa%2As&STUnit=N%2Fm) |
| Hydrogen | 14300 | 14300 | 14.3063 J/(g*K) | [NIST Chemistry WebBook, Isobaric Properties, Cp column](https://webbook.nist.gov/cgi/fluid.cgi?Action=Load&ID=C1333740&Type=IsoBar&Digits=6&TLow=25&THigh=25&TInc=1&P=101.325&RefState=DEF&TUnit=C&PUnit=kPa&DUnit=kg%2Fm3&HUnit=kJ%2Fkg&WUnit=m%2Fs&VisUnit=uPa%2As&STUnit=N%2Fm) |
| Xenon | New | 160 | 0.160088 J/(g*K) | [NIST Chemistry WebBook, Isobaric Properties, Cp column](https://webbook.nist.gov/cgi/fluid.cgi?Action=Load&ID=C7440633&Type=IsoBar&Digits=6&TLow=25&THigh=25&TInc=1&P=101.325&RefState=DEF&TUnit=C&PUnit=kPa&DUnit=kg%2Fm3&HUnit=kJ%2Fkg&WUnit=m%2Fs&VisUnit=uPa%2As&STUnit=N%2Fm) |
| Deuterium | New | 7250 | 7.24752 J/(g*K) | [NIST Chemistry WebBook, Isobaric Properties, Cp column](https://webbook.nist.gov/cgi/fluid.cgi?Action=Load&ID=C7782390&Type=IsoBar&Digits=6&TLow=25&THigh=25&TInc=1&P=101.325&RefState=DEF&TUnit=C&PUnit=kPa&DUnit=kg%2Fm3&HUnit=kJ%2Fkg&WUnit=m%2Fs&VisUnit=uPa%2As&STUnit=N%2Fm) |

## Rebuild and checks

Only Specific Heat was rebuilt. This draft updates data and descriptions and has no model or image changes.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension specific-heat
node scripts/build_status.cjs
```

- All 285 Node tests passed. Python ran 189 tests with one existing skip and emitted resource warnings from existing database and model tests.
- Dataset verification passed with `--skip-determinism`. The determinism option would rebuild the full corpus.
- The Specific Heat content audit checked all 30 observations, including the two hidden duplicates, and found zero issues. The status check, cache-version check and `git diff --check` passed.
- A scope check reproduced all 30 stored values from their source figures and rounding, confirmed all 26 original display IDs and both new entries, and matched the JSON bundle with both frontend YAML copies. Both SQLite copies were identical and passed integrity and foreign-key checks. Unrelated rows in the shared JSON and SQLite exports matched the starting revision.

## Open questions

- Display names stay broad for familiar materials. The records identify 304 stainless steel, Eibenstock granite, virgin dry silica foundry sand, soda-lime silica float glass and the specific olive and soybean oil samples. A different grade, sample or temperature can give a different result.
- The concrete point uses the Bureau of Reclamation's reference assumption for normal-weight mass concrete. A future pass could choose a named cured mix with a measured room-temperature value. The snow point likewise uses an ice-grain approximation for dry snow. Actual snowpack conditions include grain temperature, density and liquid water content. [Bureau of Reclamation](https://www.usbr.gov/ssle/damsafety/TechDev/DSOTechDev/DSO-2017-05.pdf), [Essery et al.](https://doi.org/10.1016/j.advwatres.2012.07.013)
