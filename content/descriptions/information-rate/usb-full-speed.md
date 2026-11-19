---
dimension: information-rate
item_name: USB full-speed
summary_short: USB full-speed uses a nominal line rate of 12 Mbit/s.
content_status: curated
---

USB full-speed sends 12 megabits per second on the wire, eight times the low-speed rate. Its host schedules transfers in one-millisecond frames, which can reserve recurring time for an [audio stream](https://www.usb.org/sites/default/files/audio10.pdf). That regular schedule helps keep the sound playing while other devices on the bus wait their turn. Packets share the available time with control traffic and framing.
