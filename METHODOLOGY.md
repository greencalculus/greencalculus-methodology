# GreenCalculus methodology

**Version:** 2026.2 · **Published:** 17 December 2026 · **Author:** [Jeremiah Say](https://greencalculus.com/about/jeremiah-say/)

The rules shared by GreenCalculus carbon calculators. Formulas, boundaries and sources for each one are on its own page: [greencalculus.com/methodology](https://greencalculus.com/methodology/).

## 1. Standards

| Standard | Edition we use | Our page |
|---|---|---|
| GHG Protocol Corporate Standard | Revised Edition, 2004 (still the current one) | [Corporate Standard](https://greencalculus.com/standards/ghg-protocol-corporate-standard/) |
| GHG Protocol Scope 2 Guidance | 2015 | [Scope 2 Guidance](https://greencalculus.com/standards/ghg-protocol-scope-2-guidance/) |
| GHG Protocol Scope 3 Standard | 2011 | [Scope 3 Standard](https://greencalculus.com/standards/ghg-protocol-scope-3-standard/) |
| GHG Protocol Land Sector and Removals Standard | Version 1.1, June 2026; takes effect 1 January 2027 | [Land Sector and Removals](https://greencalculus.com/standards/ghg-protocol-land-sector-removals-2026/) |
| IPCC Assessment Reports | AR5 and AR6, see section 3 | [IPCC AR6](https://greencalculus.com/standards/ipcc-ar6/) |

## 2. The calculation

```
emissions (kg CO2e) = activity data × emission factor
```

- **Activity data** is what was used: litres, kWh, tonnes, kilometres or money spent.
- **The emission factor** is kg CO₂e for one unit of it. Its unit has to match the activity data, including gross or net calorific value for fuels.
- For a single gas, such as a refrigerant leak, the mass of gas is multiplied by its global warming potential. A factor already in CO₂e is never multiplied by one again.

## 3. Global warming potentials

Two bases are in use, and mixing them without saying so is a common error.

- **A published CO₂e factor keeps the basis its publisher used.** The UK government's 2026 factors use AR5, so ours do too, and the row says so.
- **Where a calculator converts a gas itself**, it names its basis: AR6 for current science, AR5 where the figures have to line up with the UK factors.
- **The IPCC corrected AR6 in October 2025** after a calculation error. The API keeps both the 2021 and the corrected values under their own keys, so an older result can still be reproduced.

| Gas, 100-year GWP | AR5 (2013) | AR6 (2021) | AR6, corrected October 2025 |
|---|---:|---:|---:|
| Methane, fossil | [28](https://verify.greencalculus.com/gwp.CH4_fossil.ar5_100) | [29.8](https://verify.greencalculus.com/gwp.CH4_fossil.ar6_100) | [28.1](https://verify.greencalculus.com/gwp.CH4_fossil.ar6e_100) |
| Methane, biogenic | [28](https://verify.greencalculus.com/gwp.CH4_biogenic.ar5_100) | [27.0](https://verify.greencalculus.com/gwp.CH4_biogenic.ar6_100) | [25.3](https://verify.greencalculus.com/gwp.CH4_biogenic.ar6e_100) |
| Nitrous oxide | [265](https://verify.greencalculus.com/gwp.N2O.ar5_100) | [273](https://verify.greencalculus.com/gwp.N2O.ar6_100) | [267](https://verify.greencalculus.com/gwp.N2O.ar6e_100) |

The AR5 column is without climate-carbon feedback. Some programmes use 30 for fossil methane under AR5, which adds the CO₂ it turns into. Each figure links to its table and page. More gases: [AR6 GWP table](https://greencalculus.com/data/ipcc-ar6-gwp-values/).

## 4. Choosing factors

- **Read from the publisher's own document.** Each value records the publication, the place in it and the date it was read.
- **A country's own agency first for grid electricity**, where it publishes a figure.
- **Location-based and market-based electricity are separate results**, as the Scope 2 Guidance asks.
- **Biogenic CO₂ from burning biomass is kept out of the scope 1 total** and shown on its own. Its methane and nitrous oxide are counted, which is why wood chips show a small figure in the worked set.
- **Upstream (well-to-tank) emissions have their own rows** for scope 3. They are not folded into a combustion factor.

## 5. Versions and corrections

Each data release has a version, such as 2026.341, and every API answer says which one it used. Superseded values stay available by version. Changes are on the [site changelog](https://greencalculus.com/changelog/), and the [correction policy](https://greencalculus.com/governance/#correction-feedback-policy) says how we handle a mistake.
