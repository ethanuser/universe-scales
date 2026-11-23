# 5400 rpm hard drive Spin model

The reference is Seagate BarraCuda ST500LM030. Sections 2.2–2.4 of its manual give one disk, two heads, 5400 rpm, and a chassis 100.35 mm long × 69.85 mm wide × 7.0 mm high. The model keeps that envelope with the cover removed. It draws only the actuator and upper head for visibility. [Seagate product manual, Rev. H](https://www.seagate.com/www-content/product-content/seagate-laptop-fam/barracuda_25/en-us/docs/100807728h.pdf)

The disk is a reference 2.5-inch-class part, 65 mm across and 0.635 mm thick, from an example in US6490123B1. Seagate's manual leaves the exact platter geometry unspecified. The 14 mm bore, 16 mm clamp and actuator profile are illustrative. The blue phase mark and circular surface guides make a nearly symmetric disk legible. [Drive-media patent](https://patents.google.com/patent/US6490123B1/en)

Built in millimetres. The disk and clamp rotate together about the case-normal spindle, local +Y. The view looks 24° off that axis. The apparent clockwise sense is a display convention. The spindle completes 90 turns per simulated second. The case and actuator hold still.

Original mesh and materials are CC0-1.0. The manuals and patent were consulted for facts. The builder uses no downloaded media.

Rebuild with the project Python environment via `python scripts/build_spin_models.py --register`. Run `python scripts/build_spin_models.py --check` to verify the GLB and registry.
