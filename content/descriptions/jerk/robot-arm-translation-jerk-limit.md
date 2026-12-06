---
dimension: jerk
subject_key: scenario:jerk:robot-arm-pick-and-place
content_status: curated
---

Franka's Research 3 robot specifies a maximum commanded Cartesian translation jerk of 4,500 m/s³ at the end effector. This is a controller limit for linear motion through space, not a typical pick-and-place trace; the robot lists separate bounds for rotation and each joint. A motion generator can be asked to move quickly, but its trajectory must stay within the interface's allowed envelope or the controller may alter or abort it.
