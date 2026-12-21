<div align="center">

<img src="https://raw.githubusercontent.com/greencalculus/.github/main/profile/assets/greencalculus-logo.png" width="72" height="72" alt="GreenCalculus logo" />

# GreenCalculus methodology

### How a GreenCalculus figure is worked out, and where each number in it comes from.

[Methodology pages](https://greencalculus.com/methodology/) · [How we check data](https://greencalculus.com/governance/) · [API](https://greencalculus.com/developers/) · [Changelog](CHANGELOG.md)

</div>

---

[**`METHODOLOGY.md`**](METHODOLOGY.md) sets out the rules behind our carbon calculators: the standards we follow, which global warming potentials apply when, how factors are chosen and how a change is recorded. The files in `data/` are a small worked set, rebuilt every week from the [live API](https://greencalculus.com/developers/), so they carry the same figures as the site.

> **Used version 2026.1?** Please replace it. Several of its figures were wrong, including LPG per tonne, which was 1,000 times too low. The [changelog](CHANGELOG.md) lists them.

## The worked set

Open any row to see the publisher, the exact cell or page it was read from and its licence.

<!-- factors:start -->
Data version 2026.352, updated 2026-12-20.

**Fuels burned in the UK (scope 1)**

| | Value | Unit | Warming basis | Publisher |
|---|---:|---|---|---|
| [Natural gas (gross CV)](https://verify.greencalculus.com/fuels.gbr.natural_gas.kwh_gcv) | 0.18231 | kg CO2e per kWh | AR5 GWP-100 | Department for Energy Security and Net Zero (DESNZ) |
| [Natural gas (net CV)](https://verify.greencalculus.com/fuels.gbr.natural_gas.kwh_ncv) | 0.20199 | kg CO2e per kWh | AR5 GWP-100 | Department for Energy Security and Net Zero (DESNZ) |
| [Natural gas (volume)](https://verify.greencalculus.com/fuels.gbr.natural_gas.m3) | 2.02633 | kg CO2e per m3 | AR5 GWP-100 | Department for Energy Security and Net Zero (DESNZ) |
| [Diesel, average biofuel blend](https://verify.greencalculus.com/fuels.gbr.diesel_average_biofuel_blend.litre) | 2.58354 | kg CO2e per litre | AR5 GWP-100 | Department for Energy Security and Net Zero (DESNZ) |
| [Petrol, average biofuel blend](https://verify.greencalculus.com/fuels.gbr.petrol_average_biofuel_blend.litre) | 2.075 | kg CO2e per litre | AR5 GWP-100 | Department for Energy Security and Net Zero (DESNZ) |
| [LPG (volume)](https://verify.greencalculus.com/fuels.gbr.lpg.litre) | 1.55713 | kg CO2e per litre | AR5 GWP-100 | Department for Energy Security and Net Zero (DESNZ) |
| [LPG (mass)](https://verify.greencalculus.com/fuels.gbr.lpg.tonne) | 2939.36095 | kg CO2e per tonne | AR5 GWP-100 | Department for Energy Security and Net Zero (DESNZ) |
| [Coal, industrial](https://verify.greencalculus.com/fuels.gbr.coal_industrial.tonne) | 2415.03994 | kg CO2e per tonne | AR5 GWP-100 | Department for Energy Security and Net Zero (DESNZ) |
| [Coal, domestic](https://verify.greencalculus.com/fuels.gbr.coal_domestic.tonne) | 2904.95234 | kg CO2e per tonne | AR5 GWP-100 | Department for Energy Security and Net Zero (DESNZ) |
| [Fuel oil](https://verify.greencalculus.com/fuels.gbr.fuel_oil.litre) | 3.17492 | kg CO2e per litre | AR5 GWP-100 | Department for Energy Security and Net Zero (DESNZ) |
| [Kerosene (burning oil)](https://verify.greencalculus.com/fuels.gbr.burning_oil.litre) | 2.54016 | kg CO2e per litre | AR5 GWP-100 | Department for Energy Security and Net Zero (DESNZ) |
| [Wood chips, methane and nitrous oxide only](https://verify.greencalculus.com/fuels.gbr.bio.wood_chips.tonne) | 45.05983 | kg CO2e per tonne | AR5 GWP-100 | Department for Energy Security and Net Zero (DESNZ) |

**Grid electricity, location-based (scope 2)**

| | Value | Unit | Warming basis | Publisher |
|---|---:|---|---|---|
| [United Kingdom](https://verify.greencalculus.com/grid.gbr.electricity.location_based) | 0.13096 | kg CO2e per kWh | AR5 GWP-100 | Department for Energy Security and Net Zero (DESNZ) |
| [United States](https://verify.greencalculus.com/grid.usa.national.location_based) | 0.349667 | kg CO2e per kWh | AR5 GWP-100 | US Environmental Protection Agency (EPA) |
| [Germany](https://verify.greencalculus.com/grid.deu.electricity.location_based) | 0.353 | kg CO2 per kWh | CO2 only | Umweltbundesamt (UBA, German Environment Agency) |
| [France](https://verify.greencalculus.com/grid.fra.electricity.location_based) | 0.035 | kg CO2e per kWh | not stated | Agence de la transition écologique (ADEME) |
| [Australia](https://verify.greencalculus.com/grid.aus.electricity.location_based) | 0.59 | kg CO2e per kWh | AR5 GWP-100 | Department of Climate Change, Energy, the Environment and Water (DCCEEW), Australian Government |
| [Singapore](https://verify.greencalculus.com/grid.sgp.electricity.location_based) | 0.404 | kg CO2 per kWh | CO2 only | Energy Market Authority of Singapore (EMA) |
| [Japan](https://verify.greencalculus.com/grid.jpn.electricity.location_based) | 0.423 | kg CO2 per kWh | CO2 only | Agency for Natural Resources and Energy (資源エネルギー庁), Ministry of Economy, Trade and Industry (METI), with the Ministry of the Environment |
| [South Korea](https://verify.greencalculus.com/grid.kor.electricity.location_based) | 0.4173 | kg CO2e per kWh | not stated | Ministry of Climate, Energy and Environment of Korea (기후에너지환경부), with the Greenhouse Gas Inventory and Research Center (GIR); approved by the National GHG Statistics Management Committee |
| [Canada](https://verify.greencalculus.com/grid.can.electricity.location_based) | 0.110554 | kg CO2e per kWh | AR5 GWP-100 | Environment and Climate Change Canada (ECCC) |

Linked but not republished, because the publisher’s terms don’t allow it or we couldn’t confirm them: [China](https://verify.greencalculus.com/grid.chn.electricity.location_based), [India](https://verify.greencalculus.com/grid.ind.electricity.location_based), [Brazil](https://verify.greencalculus.com/grid.bra.electricity.location_based), [South Africa](https://verify.greencalculus.com/grid.zaf.electricity.location_based).
<!-- factors:end -->

Some countries publish CO₂ only and others CO₂e. We keep what the publisher printed, so check the unit before comparing two countries.

## Use it

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/greencalculus/greencalculus-methodology/main/data/emission-factors.csv")
```

For any other factor, ask the API. Looking one up needs no key:

```bash
curl "https://api.greencalculus.com/v1/factors?key_prefix=grid.sgp.electricity.location_based&limit=1"
```

| File | What it holds |
|---|---|
| [`data/emission-factors.csv`](data/emission-factors.csv) · [`.json`](data/emission-factors.json) | The worked set, with the source, cell, licence and a link to check each value |
| [`data/gwp-values.json`](data/gwp-values.json) | Where to read each GWP-100 value for 16 gases: AR5, AR6 and AR6 as corrected. Links, not values |
| [`standards/`](standards) | How we apply each standard, with a link to the full page |
| [`schema-examples/`](schema-examples) | JSON-LD templates for calculator, dataset and guide pages |
| [`build.py`](build.py) | Rebuilds `data/`. It stops if a value falls outside the range its unit allows |

## Cite it

Use "Cite this repository" in the sidebar. For a single factor, cite its own page (the links in the table), which names the publisher and the data version.

## Licence

Code and text: [MIT](LICENSE). Each factor stays under its publisher's licence, named on its row in the data files.

## Who maintains this

[Jeremiah Say](https://greencalculus.com/about/jeremiah-say/) builds and maintains [GreenCalculus](https://greencalculus.com). Found a wrong figure? [Open an issue](https://github.com/greencalculus/greencalculus-methodology/issues) with a link to the source, or use the [contact page](https://greencalculus.com/contact/).

GreenCalculus is independent. It is not affiliated with WRI, WBCSD, the IPCC or any publisher named here.
