# Changelog

## 2026.2 (17 December 2026)

The data files are now built from the live API and refreshed weekly. Please stop using the files from 2026.1.

### Figures that were wrong in 2026.1

| Figure | In 2026.1 | Correct |
|---|---|---|
| LPG, per tonne | 2.9387 kg CO₂e, 1,000 times too low | [2,939.36 kg CO₂e](https://verify.greencalculus.com/fuels.gbr.lpg.tonne) in the UK's 2026 factors |
| Warming basis of the UK fuel and electricity factors | AR6 | AR5 |
| Methane, AR5 | 25 (the AR4 value) | [28](https://verify.greencalculus.com/gwp.CH4_fossil.ar5_100) |
| Methane from biogenic sources, AR6 | 27.9 | [27.0](https://verify.greencalculus.com/gwp.CH4_biogenic.ar6_100) |
| SF₆, AR6 | 25,200 | [24,300](https://verify.greencalculus.com/gwp.SF6.ar6_100) |
| HFC-134a, AR5 | 1,430 (AR4) | [1,300](https://verify.greencalculus.com/gwp.HFC_134a.ar5_100) |
| HFC-143a, AR5 | 4,470 (AR4) | [4,800](https://verify.greencalculus.com/gwp.HFC_143a.ar5_100) |
| HFC-152a, AR5 | 124 (AR4) | [138](https://verify.greencalculus.com/gwp.HFC_152a.ar5_100) |
| HFC-245fa, AR5 | 1,030 (AR4) | [858](https://verify.greencalculus.com/gwp.HFC_245fa.ar5_100) |
| GHG Protocol Corporate Standard | "2026 revision" | The 2004 Revised Edition is still current |

The rise in fossil methane's warming potential from AR5 to AR6 was given as 19%. From 28 to 29.8 it is about 6%.

### Changed

- UK fuels and electricity move from the 2024 factors to 2026. Electricity goes from 0.20707 to 0.13096 kg CO₂e per kWh.
- Grid factors credited to the IEA are replaced by figures each country publishes.
- Each row now has its source cell, retrieval date, licence and a link to check it. The CSV columns `source_year` and `notes` are gone, and the JSON is one flat list.
- `gwp-values.json` links to each value and no longer lists them, because the IPCC's terms don't allow its tables to be republished as a data file.
- `METHODOLOGY.md` and the notes in `standards/` are rewritten to match the site.

### Removed

- Values for China, India, Brazil and South Africa: their publishers' terms don't allow it, or we couldn't confirm them. The files link to the figures.
- The EU average and Malaysia, for which the API has no location-based figure.
- `standards/iea-2026.md`.

## 2026.1 (10 May 2026)

First release.
