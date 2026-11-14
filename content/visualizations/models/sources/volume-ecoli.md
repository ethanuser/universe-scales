# Escherichia coli cell volume (volume-ecoli)

An Escherichia coli cell as the rod it is: a cylinder with rounded ends, 1.4 micrometers wide and 3.0 long overall, the size the catalog records for the lab strain BW25113 growing on glucose at 37 C. Its volume, 3.9 cubic micrometers (3.9 femtoliters), is the listed value. Cells grow longer and divide, and are smaller in poorer media; the flagella and pili are left off.

## Basis

- Volume = pi w^2 (L - w) / 4 + pi w^3 / 6 with width w = 1.4 um and length L = 3.0 um: 3.90 um^3 (catalog qualifiers, from the dataset's cited growth-condition source).

Built by `scripts/build_volume_models.py ecoli` (CC0). The shown volume equals the listed Volume value; nothing is scaled by eye.
