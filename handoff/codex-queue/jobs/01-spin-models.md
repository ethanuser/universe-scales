---
id: spin-models-1123
kind: model
effort: xhigh
claims: dim:angular-velocity-models
---
# Spin explorer: accurate rotating models

The Angular Velocity dimension has a Spin explorer (`js/experiences/motion*.js`,
`angular-*.js`). Only 9 of its 32 items match a registry model (`matches["angular-velocity"]`
in `content/visualizations/models.json`); find how the rest are drawn now (procedural rigs,
photos or nothing).

1. List every item with its current visual and whether it is accurate: correct rotation axis,
   sense of rotation, rate as animated (or a clearly labeled slowed rate), and recognisable,
   measured geometry.
2. Give the weakest items (aim for 6 to 10) a scientifically accurate model: reuse an existing
   Length/Volume model where it is the same object (register a `matches["angular-velocity"]`
   entry), import an open CC0/CC BY model, or build one from sourced dimensions with a saved
   generator (see MODEL RULES). Pulsars, planets, turbines, drives, wheels and molecules each
   need the right axis and tilt.
3. Keep animation honest: if a rate must be slowed to be visible, the UI must say so (check how
   existing Spin items label this and follow it).
4. Add or extend a test that checks each new entry's axis, rate and scale against the catalog.

Report a before/after table of all 32 items.
