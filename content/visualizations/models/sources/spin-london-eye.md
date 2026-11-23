# London Eye Spin model

- The operator gives a 120 m wheel diameter, 135 m overall height, 32 capsules and a 30-minute revolution. Its engineering press pack gives 80 spokes and a 23 m spindle. [London Eye history](https://www.londoneye.com/about-us/history/), [operator press pack, p. 5](https://www.londoneye.com/media/1ksm3ac2/coca-cola-london-eye-press-pack.pdf)
- SEMER, responsible for cabin controls, gives an 8 m length and 4 m diameter for the externally fitted capsules. POMA describes the powered leveling. [SEMER](https://www.semer.fr/en/realisation/the-big-wheel-london-eye/), [POMA](https://www.poma.net/en/work/london-eye-capsule-giant-wheel/)
- The view looks from the Thames side, with support feet on the bank behind the wheel. The wheel advances clockwise from that side in normal operation. The opposite sense reported from the Lambeth bank is consistent with that viewpoint. [Reverse-operation footage and reporting](https://www.the-independent.com/tv/news/clocks-go-back-london-eye-backward-spin-video-b2636636.html), [Lambeth-bank observation](https://www.bobandnellasworld.com/NoEurope%202016/London/LondonEye/LondonEye.html)

Built in metres. The rim is 120 m across. Each glazed ellipsoid is 8 × 4 × 4 m with its long axis parallel to the spindle. The capsule centres lie at a representative 63.8 m radius and the model fixes the base 69.2 m below the spindle to give 135 m overall. A 23 m horizontal spindle passes through the hub. The assumed A-frame feet sit 42 m behind the wheel and 21 m off centre on each side, with two backstays extending another 46 m behind them. Member gauges, hub cross section, rest phase, rim lattice and glazing are model choices. Drive rollers and brakes are omitted.

Only the hub, rim, spokes and capsule positions rotate around local Z. Capsules turn by the opposite angle about their own parallel axes, keeping floors horizontal. The viewing angle is an illustrative 16° off the spindle. The angle advances by 2π per 1,800 simulated seconds.

Original mesh and materials are CC0-1.0. Source pages and video remain under their publishers' rights. The builder uses transcribed facts and no downloaded media.

Rebuild with the project Python environment via `python scripts/build_spin_models.py --register`. Run `python scripts/build_spin_models.py --check` to verify the GLB and registry.
