---
dimension: energy
item_name: Jet Flight (per passenger)
content_status: curated
facts:
  citations:
    - id: 1
      tier: report
      publisher: ICCT
      year: 2020
      title: "CO2 emissions from commercial aviation: 2013, 2018, and 2019"
      url: https://theicct.org/wp-content/uploads/2021/06/CO2-commercial-aviation-oct2020.pdf
      locator: Table 6 and Methods
      figure: 96 g CO₂ per revenue passenger-km; 3.16 kg CO₂ per kg of jet fuel
    - id: 2
      tier: standard
      publisher: IPCC
      year: 2006
      title: 2006 IPCC Guidelines for National Greenhouse Gas Inventories, Vol. 2, Ch. 1
      url: https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/2_Volume2/V2_1_Ch1_Introduction.pdf
      locator: Table 1.2, jet kerosene
      figure: Net calorific value 44.1 MJ/kg
  derivation:
    - 'm_{\text{fuel}} = \frac{0.096^{[1]}\,\text{kg CO}_2/\text{p·km} \times 4000\,\text{km}}{3.16^{[1]}\,\text{kg CO}_2/\text{kg}} \approx 121.5\,\text{kg}'
    - 'E = 121.5\,\text{kg} \times 44.1^{[2]}\,\text{MJ/kg} \approx 5.36\,\text{GJ} \approx 5.4\,\text{GJ}'
---

One passenger’s share of jet fuel for a 4,000-kilometer trip comes to about 5.4 gigajoules at the average fuel intensity of U.S. domestic passenger flights in 2019.[^1] That is the energy released by burning roughly 120 kilograms of jet fuel.[^2] The amount assigned to each traveler varies with the route, the aircraft, and the number of passengers sharing the flight.
