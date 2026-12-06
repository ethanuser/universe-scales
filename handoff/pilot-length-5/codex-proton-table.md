# Proton radius measurements table (follow-up)

Add a `measurements` array to `facts/proton-radius.json` (keep everything else). One entry per
key determination of the proton charge radius from 2010 to today, plus each CODATA
recommended value (2010, 2014, 2018, 2022):

{ "label": "CREMA", "year": 2010, "value_fm": 0.84184, "sigma_fm": 0.00067,
  "method": "muonic | electron | hydrogen | codata", "cite": <citation id in this sheet> }

- Include at least: the Mainz A1 electron scattering result, CREMA muonic hydrogen 2010 and 2013,
  Beyer et al. 2017 (Garching 2S-4P), Fleurbaey et al. 2018 (Paris 1S-3S), PRad 2019, Bezginov
  et al. 2019 (Toronto Lamb shift), Grinin et al. 2020 (1S-3S), and CODATA 2010/2014/2018/2022.
- Copy each value and total uncertainty from the paper itself (combine stat and syst in
  quadrature only if the paper gives no total; say so in a `note`). Year = publication year.
- Add any new sources to `citations` with exact locators. Never disguise your client to get past
  refusals; list refusals in `unreachable`.
