---
dimension: information-rate
item_name: MIDI DIN link
summary_short: A five-pin MIDI link sends serial commands at a nominal 31.25 kbit/s.
content_status: curated
---

The five-pin MIDI cable sends instructions such as which note to play and how hard the key was struck. At 31.25 kilobits per second, a complete three-byte [Note On](https://midi.org/summary-of-midi-1-0-messages) command takes just under a millisecond to cross the wire. A synthesizer makes the sound at the far end, so the cable only needs to carry a small burst of data for each note.
