# 7200 rpm hard drive Spin model

The reference is Seagate Laptop Thin ST500LM021. Sections 2.2–2.4 of its manual give one disk, two heads, 7200 rpm, and a chassis 100.35 mm long × 69.85 mm wide × 6.8 mm high. The model keeps that envelope with the cover removed. It draws only the actuator and upper head for visibility. [Seagate product manual, Rev. H](https://www.seagate.com/files/www-content/product-content/momentus-fam/momentus-thin/en-us/docs/100737930h.pdf)

The internal layout uses the same original cutaway as the 5400 rpm model, with a reference 65 mm × 0.635 mm platter. The 14 mm bore, 16 mm clamp and actuator profile are illustrative. [Drive-media patent](https://patents.google.com/patent/US6490123B1/en), [5400 rpm model notes](spin-hard-drive-5400.md)

Built in millimetres. The disk and clamp rotate together about the case-normal spindle, local +Y. The view looks 24° off that axis. The apparent clockwise sense is a display convention. The spindle completes 120 turns per simulated second. The case and actuator hold still.

Original mesh and materials are CC0-1.0. The manuals and patent were consulted for facts. The builder uses no downloaded media.

Rebuild with the project Python environment via `python scripts/build_spin_models.py --register`. Run `python scripts/build_spin_models.py --check` to verify the GLB and registry.
