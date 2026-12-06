# Current dimension draft

Promoted all 30 requested entries to Draft and added four sourced examples. Current now has 44 display entries, 34 at Draft and 10 at Stub. Observations keep their existing IDs. The label “USB-C default charging current” became “USB-C advertised 3 amp current” because the USB-IF treats the optional 3 A advertisement and Default USB Power as separate modes. The old label is retained as a catalog alias.

The plaques are in `content/descriptions/current/`. The Current raw records store the representative device or specimen, the source-side figure and locator, and the conversion or derivation where applicable. The chart uses magnitudes for signed currents and distinguishes ratings, pulse amplitudes, typical draws, range endpoints, and upper bounds.

## Corrections to existing values

| Entry | Previous | Draft | Basis |
| --- | --- | --- | --- |
| Leakage current of a good capacitor | 1 pA | 166.7 pA upper bound | Divide the 50 V test voltage by the 300 GΩ minimum insulation resistance. This is the specified ceiling for the 63 V FKP 2 after one minute at 20 °C. [WIMA FKP 2 datasheet](https://www.wima.de/wp-content/uploads/media/e_WIMA_FKP_2.pdf) |
| Rod photoreceptor dark current | 2 pA | 14.1 pA | Mean circulating dark current estimated from the saturating light response of 21 wild-type mouse rods. [Fan et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC1474752/) |
| Single ion-channel current | 5 pA | 3 pA | Upper end of the 1–3 pA amplitudes recorded for individual acetylcholine receptor channels in frog muscle. [Neher, Sakmann and Steinbach](https://pubmed.ncbi.nlm.nih.gov/567789/) |
| Neuron action potential membrane current | 1 µA | 4.0 nA | Magnitude of the peak inward sodium current during the rising phase of the recorded mouse Purkinje cell spike in Figure 2B. [Raman and Bean](https://pmc.ncbi.nlm.nih.gov/articles/PMC6782167/) |
| Quartz wristwatch current draw | 2 µA | 0.80 µA | Typical ETA 955.112 movement draw at 1.55 V and 25 °C with the date mechanism out of gear. [ETA technical sheet, mirrored](https://master-watch-parts.com/wp-content/uploads/2026/01/ETA%20955.112.pdf) |
| Pacemaker standby current | 10 µA | 6.00 µA | Background drain of the Biotronik Edora 8 DR, tabulated from manufacturer data and independently modeled. [Longevity modeling study, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12478916/) |
| Hearing aid current draw | 50 µA | 1.2 mA | Battery current for a Phonak Virto P-10 NW O with the P receiver under the manufacturer’s 1.3 V test conditions. [Phonak technical data](https://www.phonak.com/content/dam/celum/phonak/master-assets/en/documents/hearing-instruments/paradise/virto-p/PH_Datasheet_Virto-P-10-NW-O_210x297_EN.pdf.coredownload.inline.pdf) |
| Smartphone fast-charging current | 2.5 A | 2.77 A | Samsung EP-T2510 output limit on its fixed 9 V USB Power Delivery profile. [Samsung power specifications](https://www.samsung.com/us/business/mobile-accessories/25w-pd-power-adapter-white-sku-ep-t2510nwegus/) |
| Hair dryer current | 10 A | 12 A | Manufacturer rating for the Sunbeam 1629-040 at 125 V AC. [Sunbeam specification sheet, mirrored](https://ahscompany.com/assets/images/PDFSPEC/Sunbeam/SNB%201629-040.pdf) |

## Source anchors for the other requested values

| Entry | Reference case and source |
| --- | --- |
| Photodiode dark current | 1 nA typical for the Vishay VEMD4010X01 at 5 V reverse bias and 25 °C with no illumination. [Vishay datasheet](https://www.vishay.com/docs/80134/vemd4010x01.pdf) |
| Op-amp input bias | 10 nA magnitude, from a typical signed current of −10 nA for the LM358B. [TI datasheet](https://www.ti.com/lit/ds/symlink/lm358b.pdf) |
| Microcontroller sleep | 1.0 µA for STM32L0xx Stop mode at 3 V with its real-time clock active. [ST AN4445](https://www.st.com/resource/en/application_note/dm00108286-stm32l0xx-ultralow-power-features-overview-stmicroelectronics.pdf) |
| Cochlear implant | About 300 µA for a MED-EL electrode impedance test pulse. [Impedance telemetry study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12514828/) |
| Deep brain stimulator | 3 mA pulse amplitude tested at subthalamic contacts. [Stimulation programming study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13037577/) |
| LED indicator | 20 mA brightness test point for the Kingbright WP7113ID. [Kingbright datasheet](https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf) |
| USB 2.0 port | 0.5 A for configured high-power operation. [USB-IF power-port definitions](https://www.usb.org/sites/default/files/USB_Upstream_Facing_Port_Powered_Hub_White_Paper_0.9.pdf) |
| Smartphone wall adapter | 2 A at 5 V in normal charging mode for the Samsung EP-TA20. [Samsung power specifications](https://www.samsung.com/za/business/mobile-accessories/fast-travel-adapter-type-c-ep-ta20ebecgww/) |
| USB-C advertised current and USB PD | Optional Type-C 3 A at 5 V and negotiated 5 A USB PD with a suitable marked detachable cable. [USB Type-C specification, §2.3.4 and Table 2-1](https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019_0.pdf) |
| Laptop adapter | 3.25 A at 20 V for the Dell 65 W USB-C adapter. [Dell output ratings](https://www.dell.com/en-ie/shop/dell-65w-usb-c-ac-adapter/apd/450-bffp/pc-accessories) |
| Vacuum cleaner | 8 A input rating for the Bissell CleanView 2488. [Bissell specifications](https://www.bissell.com/en-us/product/cleanview-vacuum-cleaner-2488.html) |
| Toaster | Approximately 8.33 A RMS, using the Breville BTA735's 1,000 W at 120 V and a nearly resistive load. [Breville manual](https://assets.breville.com/BTA735/BTA735_USCM_IB_E24_LR.pdf) |
| Microwave | 12 A input at 120 V for the GE JE1235WW, which has a separate cooking-power rating. [GE ratings](https://www.geappliances.com/appliance/GE-Countertop-Turntable-Microwave-Oven-JE1235WW) |
| Kettle | Approximately 12.5 A RMS, using the Hamilton Beach 40993E-MX's 1,500 W at 120 V and a nearly resistive load. [Hamilton Beach manual](https://useandcares.hamiltonbeach.com/files/840295501.pdf) |
| Space heater | 12.5 A at the high end of the Lasko CU12510's listed range. [Lasko specifications](https://lasko.com/products/lasko-1500w-elite-collection-ceramic-utility-space-heater-with-timer-cu12510-silver-black) |
| Household breakers | 15 A and 20 A nominal ratings for the Square D QO115 and QO120. [Schneider Electric catalog, Table 7.1](https://iportal.se.com/Contents/docs/DIGEST%20SECTION%207%20MINIATURE%20AND%20MOLDED%20CASE%20CIRCUIT%20BREAKERS_CATALOG.PDF) |
| Level 2 EV charging | 32 A continuous AC output ceiling for the Enphase HCS-40. [Enphase datasheet](https://enphase.com/download/clippercreek-hcs-40-data-sheet-0) |
| MIG welding | 120 A continuous arc output on 230 V input for the Power MIG 215 MPi. [Lincoln Electric manual, Rated Output](https://ch-delivery.lincolnelectric.com/api/public/content/cd9fd41ea5dc4a3fa0c8430a27ed6144?v=5b7d76c0) |
| Car starter | Approximately 300 A at the repeated compression peaks in a gasoline-engine cranking trace. [Pico/Mopar diagnostics guide, Test 1](https://mopar.picoauto.com/documents/MOPAR_guide_to_oscilloscope_diagnostics.pdf) |

## Added examples

| Entry | Value | Source |
| --- | --- | --- |
| Single-electron pump current | About 87.3 pA | One electron per cycle at the experimentally validated 545 MHz operating point. [Stein et al.](https://arxiv.org/abs/1506.05965) |
| Low-power voltage regulator quiescent current | 25 nA | Typical TPS7A02 supply draw while enabled with no output load. [TI datasheet](https://www.ti.com/lit/ds/symlink/tps7a02.pdf) |
| GFCI outlet trip threshold | 5 mA nominal | Class A leakage imbalance trip level, with a 4–6 mA tolerance band. [Leviton bulletin](https://leviton.com/content/dam/leviton/commercial-industrial/product_documents/product_bulletin/HG%20AFCI-GFCI%20Receptacle%20PB%20Q-1230.pdf) |
| Electric current near complex sunspots | 3.6 trillion A | Median of regional peaks in total unsigned nonneutralized vertical current for active regions containing delta spots, inferred from SDO magnetic field measurements. [Kontogiannis and Georgoulis](https://arxiv.org/abs/2406.00520) |

## Rebuild and checks

From the worktree root, rebuild Current and refresh the completeness counts.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension current
node scripts/build_status.cjs
```

- The scoped rebuild and its dry-run validation passed. All 44 selected rows match the site YAML in both SQLite copies. The scope check verified all 40 original display IDs, byte-identical frontend/deployment YAML copies, the 10 untouched Current frontend entries, and equality of unrelated JSONL records.
- Node suite passed all 283 tests. Python suite passed 177 tests with one existing skip out of 178.
- `node scripts/build_status.cjs --check`, `python3 scripts/bump_versions.py --check`, `git diff --check`, and `scripts/dataset/verify_dataset.py --skip-determinism` passed.
- The Current prose audit flagged the 10 pre-existing short descriptions outside this job. It flagged none of the 34 new plaques.
- Source and explanatory links were checked against publisher content. Direct command-line requests to Bissell, NINDS, and STMicroelectronics were blocked or timed out in this environment. Indexed copies of those publisher pages and documents were available.
- This job adds text and observation data. There are no model files or model build steps.

## Open questions

- The dataset's source classification uses `official_dataset` for the new primary references. The pipeline currently has no separate classes for peer-reviewed measurements, manufacturer specifications, or standards.
- The upper end still has a large gap between observed solar currents and the theoretical Planck current. Later additions could use explicitly defined astrophysical current estimates if a readable source and clear measurement definition are available.
