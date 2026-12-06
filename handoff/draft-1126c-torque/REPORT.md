# Torque: remaining machinery stubs

Completed the six remaining displayed machinery stubs from the previous Torque handoff. The three wind records that lacked a distinct, defensible operating point were retained under their original subject keys but hidden from display; one remaining wind record now represents the named NREL 5-MW reference turbine rotor. Added a separately keyed, source-backed aircraft turboprop example because the Torque catalog had no aircraft observation. Existing drafted Torque records were not changed.

## Record ledger

| Raw subject key | Old item/value | New item/value | Source and action |
| --- | --- | --- | --- |
| `scenario:torque:wind-turbine-pitch-actuator` | Wind turbine pitch actuator, 10,000 N m | Hidden; value retained in raw history | No named actuator model and no traceable torque specification supported the old representative value; hidden rather than relabeled. |
| `scenario:torque:excavator` | Excavator, 500,000 N m | Excavator, 82,000 N m maximum swing torque | [Caterpillar 320 specifications](https://www.cat.com/en_US/products/new/equipment/excavators/medium-excavators/126532.html), maximum swing torque. |
| `entity:wind-turbine-shaft-torque` | 3 MW wind turbine shaft, 1,900,000 N m from 3 MW at 15 rpm | NREL 5-MW reference turbine rotor, 4,180,074.36 N m | [NREL reference-turbine report](https://www.nrel.gov/docs/fy08osti/41958.pdf), rated mechanical rotor power 5.296610 MW and rated rotor speed 12.1 rpm; both refer to the low-speed rotor operating point. Calculated with T=P/(2πf). |
| `scenario:torque:wind-turbine-generator` | Wind turbine generator, 4,000,000 N m | Hidden; value retained in raw history | Generic, redundant wind shaft value with no named generator or compatible sourced operating point. |
| `entity:ship-propeller-shaft-torque` | Ship propeller shaft, 10,000,000 N m | MAN B&W marine propulsion engine, 9,840,550.13 N m | [MAN Energy Solutions announcement](https://www.man-es.com/company/press-releases/press-details/2025/05/20/world-s-most-powerful-methanol-engine-announced), rated 82,440 kW at 80 rpm. Calculated at the stated engine output shaft; the record no longer claims a generic ship propeller-shaft value. |
| `entity:wind-turbine-main-shaft-torque` | Wind turbine main shaft, 4,000,000 N m | Hidden; value retained in raw history | Duplicate generic wind-shaft value; the NREL rotor example is the single displayed wind drivetrain point. |

## Added aircraft benchmark

Added `entity:ge-h80-100-aircraft-turboprop-torque`, GE H80-100 aircraft turboprop, at 2,740 N m. The [EASA type certificate](https://www.easa.europa.eu/sites/default/files/dfu/EASA%20TCDS%20E.070%20issue%209_20210621.pdf) states the H80-100 100-percent propeller-shaft torque limit directly. Its 2,080 rpm propeller-shaft speed is reported separately and was not needed to derive the torque.

Four new plaques exceed 200 characters and identify the measured or derived point, shaft/location, and relevant limitation. No curated export, status file, or other dimension was rebuilt or edited.
