---
dimension: jerk
subject_key: scenario:jerk:drone-punch-out
content_status: curated
---

When a multicopter climbs from a hover, its flight controller can ease in the change in acceleration that begins the climb. In PX4's optional [jerk-limited position mode](https://docs.px4.io/v1.15/en/config_mc/mc_jerk_limited_type_trajectory), this produces an S-shaped speed curve with a gradual start and finish. The value is the software's default ceiling for that kind of planned climb. Actual flight motion depends on the aircraft and conditions.
