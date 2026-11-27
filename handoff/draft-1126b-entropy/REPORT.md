# Entropy Draft Pass

## Coverage

- Applied `js/item-status.js:itemLevel` to `exports/json/dimensions/entropy.json`, then checked the 19 actual displayed stubs against the curated source. There are 41 displayed items in total; 22 were already past Stub.
- Added 14 displayed drafts with 55-100-word plaques and a source-backed derivation or measurement trace. Four displayed observations remain stubs; the list is below.
- No IDs or displayed names changed. One near-exact display duplicate, `Pot of water evaporating away`, is now suppressed because its 1 kg, 100 °C vaporization case is the same process and amount as `Full kettle boiling`.

## Corrections and Conventions

- `Equal ideal-gas mixing` was overstated by a factor of two: its stated one mole total means 0.5 mol of each species and gives R ln 2 = 5.76 J/K, not 2R ln 2. `Nitrogen and oxygen mixing` retains 1 mol of each gas, 2 mol total, and approximately 11.53 J/K. These are overlapping but distinct sample sizes.
- `Pot of water evaporating away` was corrected from 6,000 to 6,050 J/K for 1 kg at 373.15 K using IAPWS-IF97 saturated liquid/vapor enthalpies and ΔS = m(h_g-h_f)/T; it is hidden as a duplicate of the kettle case.
- `Kettle warming` is now a named 1 kg water scenario from 20 to 30 °C. Its value is corrected from 136 to 140.27 J/K using NISTIR 5078 Table 3 liquid-water specific entropy at 0.1 MPa. The fridge example retains approximately 235 J/K using a constant heat-capacity approximation within the 0.1 MPa reference correlation's temperature range.
- Freezing and condensation have negative selected-system ΔS; melting, vaporization and warming have positive selected-system ΔS. Where the plot value is a magnitude, `qualifiers` and `derivation_note` preserve the system sign and indicate the opposite reversible surroundings sign. These paired processes remain separate because their direction teaches different thermodynamics.
- The 20 g cube, 240 g tray, 250 g mug and 1 kg kettle values are dimensionally consistent with latent entropy at their phase temperatures. No sample sizes were transferred between these entries.
- Kept `value_base` positive for logarithmic magnitude plotting. Trace fields identify whether a magnitude belongs to the selected system or to the environment; no claim is made that energy divided by body temperature alone gives the full entropy production of metabolism or combustion.

## Remaining Displayed Stubs

The following four displayed entries remain stubs because the current figure or scenario lacks an identifiable measured quantity, complete conditions, or a sufficiently traceable numerical derivation:

`Protein folding of one mole of protein`; `Salt dissolving into water`; `Daily human metabolism`; `Gasoline combustion`.

Additional review concerns: the one-gram legacy subject keys for the 20 g ice cube and 250 g mug records conflict with their explicit current sample descriptions; keys were preserved as requested. Other non-stub catalog items still have weaker traces: `Household ice tray freezing/melting` imply about 1 kg of water from their magnitudes but state no mass, and `Sublime a block of dry ice` has no block mass. Salt dissolution needs an amount, concentration, temperature, and defined system boundary. The combustion/metabolism estimates lack enough heat-flow and environmental conditions to interpret as full process entropy changes.

## Validation

JSON duplicate-key validation, source/item-level counts, and `git diff --check` pass. No exports were rebuilt; concurrent edits in other dimensions were left untouched.
