#!/usr/bin/env python3
"""Rebuild data/ from the live GreenCalculus API (no key needed, standard library only).

Nothing in data/ is typed by hand. Every value, unit, warming basis, licence and source cell comes from the API
response for its key. A value is written only when the API marks its licence as redistributable; otherwise the row
goes to "not_republished" with the licence and a link to the checked figure.

  python build.py           rebuild the files
  python build.py --check   report what would change (exit 1 if anything would)
"""
import csv, io, json, os, re, sys, time, urllib.request

API = 'https://api.greencalculus.com/v1/factors'
PROOF = 'https://verify.greencalculus.com/'
ROOT = os.path.dirname(os.path.abspath(__file__))
COLS = ['scope', 'category', 'key', 'name', 'factor_value', 'factor_unit', 'gwp_basis', 'source', 'source_cell', 'retrieved', 'licence', 'api_key', 'proof_url']

# short key used in this repo => API key
FUELS = {
    'natural_gas': 'fuels.gbr.natural_gas.kwh_gcv', 'natural_gas_ncv': 'fuels.gbr.natural_gas.kwh_ncv', 'natural_gas_m3': 'fuels.gbr.natural_gas.m3',
    'diesel': 'fuels.gbr.diesel_average_biofuel_blend.litre', 'petrol': 'fuels.gbr.petrol_average_biofuel_blend.litre',
    'lpg_litre': 'fuels.gbr.lpg.litre', 'lpg_tonne': 'fuels.gbr.lpg.tonne', 'coal_industrial': 'fuels.gbr.coal_industrial.tonne',
    'coal_domestic': 'fuels.gbr.coal_domestic.tonne', 'fuel_oil': 'fuels.gbr.fuel_oil.litre', 'kerosene': 'fuels.gbr.burning_oil.litre',
    'wood_chips': 'fuels.gbr.bio.wood_chips.tonne',
}
GRIDS = {'UK': 'grid.gbr.electricity.location_based', 'US_average': 'grid.usa.national.location_based'}
GRIDS.update({n: f'grid.{c}.electricity.location_based' for n, c in {
    'Germany': 'deu', 'France': 'fra', 'Australia': 'aus', 'China': 'chn', 'India': 'ind', 'Singapore': 'sgp', 'Japan': 'jpn',
    'South_Korea': 'kor', 'Canada': 'can', 'Brazil': 'bra', 'South_Africa': 'zaf'}.items()})
GASES = ['CO2', 'CH4_fossil', 'CH4_biogenic', 'N2O', 'HFC_23', 'HFC_32', 'HFC_125', 'HFC_134a', 'HFC_143a', 'HFC_152a', 'HFC_227ea', 'HFC_245fa', 'SF6', 'NF3', 'PFC_CF4', 'PFC_C2F6']
LABELS = {
    'natural_gas': 'Natural gas (gross CV)', 'natural_gas_ncv': 'Natural gas (net CV)', 'natural_gas_m3': 'Natural gas (volume)', 'diesel': 'Diesel, average biofuel blend',
    'petrol': 'Petrol, average biofuel blend', 'lpg_litre': 'LPG (volume)', 'lpg_tonne': 'LPG (mass)', 'coal_industrial': 'Coal, industrial', 'coal_domestic': 'Coal, domestic',
    'fuel_oil': 'Fuel oil', 'kerosene': 'Kerosene (burning oil)', 'wood_chips': 'Wood chips, methane and nitrous oxide only', 'UK': 'United Kingdom', 'US_average': 'United States',
}
SETS = {'ar5': 'AR5 (2013)', 'ar6': 'AR6 (2021, as first printed)', 'ar6e': 'AR6 with the IPCC’s October 2025 corrections'}


def get(query):
    for n in range(4):
        try:
            req = urllib.request.Request(f'{API}?key_prefix={query}&limit=200', headers={'User-Agent': 'Mozilla/5.0 (compatible; factor-build/1.0)'})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception:
            if n == 3:
                raise
            time.sleep(3 * (n + 1))


def row(scope, cat, short, key):
    d = get(key)
    time.sleep(.3)
    f = next((x for x in d['factors'] if x['key'] == key), None)
    if not f:
        raise SystemExit(f'{key}: not in the API any more; fix the key list before publishing')
    basis, unit = f['factor'].get('gwp_set'), f['factor']['unit']
    src = f['citation']['text'][len(f['name']) + 2:].split(', cell ')[0]  # "<row name>. <source title and publisher>, cell ..."
    return {'scope': scope, 'category': cat, 'key': short, 'name': f['name'], 'factor_value': f['factor']['value'], 'factor_unit': unit,
            'gwp_basis': basis.replace('_100', ' GWP-100') if basis else ('not stated' if 'CO2e' in unit else 'CO2 only'),
            'source': src, 'source_cell': f['source'].get('cell_ref'), 'retrieved': f['source'].get('retrieved'),
            'licence': f['licence']['name'], 'api_key': key, 'proof_url': PROOF + key}, f['licence']['redistributable'], d['meta']


def sanity(rows):
    """Stop a unit slip: a tonne of fuel is thousands of kg CO2e, a litre is 1 to 4, a kWh is under 1.5."""
    bounds = {'tonne': (1000, 4000), 'litre': (1, 4), 'm3': (1.5, 2.5), 'cubic metre': (1.5, 2.5), 'kWh': (.005, 1.5)}
    for r in rows:
        lo, hi = (10, 100) if r['key'] == 'wood_chips' else bounds[r['factor_unit'].split(' per ')[1].split(' (')[0]]  # biomass: CH4 and N2O only
        if not lo <= float(r['factor_value']) <= hi:
            raise SystemExit(f"{r['api_key']} = {r['factor_value']} {r['factor_unit']}: outside {lo} to {hi}, not published")


def build():
    rows, held, meta = [], [], None
    for scope, cat, keys in (('Scope 1', 'Stationary combustion', FUELS), ('Scope 2', 'Electricity (location-based)', GRIDS)):
        for short, key in keys.items():
            r, ok, meta = row(scope, cat, short, key)
            if ok:
                rows.append(r)
            else:
                held.append({k: r[k] for k in ('scope', 'category', 'key', 'name', 'source', 'licence', 'api_key', 'proof_url')})
    have, cur = set(), ''
    while cur is not None:
        d = get('gwp.' + (f'&cursor={cur}' if cur else ''))
        have |= {f['key'] for f in d['factors']}
        cur = d['meta'].get('next_cursor') or None
        time.sleep(.3)
    gases = {g: {s: {'api_key': f'gwp.{g}.{s}_100', 'proof_url': f'{PROOF}gwp.{g}.{s}_100'} for s in SETS if f'gwp.{g}.{s}_100' in have} for g in GASES}
    missing = [g for g, v in gases.items() if 'ar6' not in v]
    if missing:
        raise SystemExit('No AR6 row for ' + ', '.join(missing))
    sanity(rows)
    head = {'data_version': meta['gc_version'], 'data_updated': meta['gc_updated'], 'generated_from': API}
    buf = io.StringIO()
    w = csv.DictWriter(buf, COLS, lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    dump = lambda o: json.dumps(o, ensure_ascii=False, indent=2) + '\n'
    files = {
        'data/emission-factors.csv': buf.getvalue(),
        'data/emission-factors.json': dump({'_meta': {'title': 'GreenCalculus methodology: worked factor set', **head,
            'licence': 'Each value is under its own publisher’s licence, named on its row. The arrangement is MIT.',
            'note': 'A small set that illustrates the method. The full corpus is in the API.'}, 'factors': rows, 'not_republished': held}),
        'data/gwp-values.json': dump({'_meta': {'title': 'Where to read each GWP-100 value', **head, 'sets': SETS,
            'note': 'No values here: the IPCC’s terms don’t allow its tables to be republished as a data file. Each link opens the value with its table and page.'}, 'gases': gases}),
    }
    return files, rows, held, head


def table(rows, held):
    link = lambda r: f"[{LABELS.get(r['key'], r['key'].replace('_', ' '))}]({r['proof_url']})"
    t = []
    for scope, title in (('Scope 1', 'Fuels burned in the UK (scope 1)'), ('Scope 2', 'Grid electricity, location-based (scope 2)')):
        t.append(f'**{title}**\n\n| | Value | Unit | Warming basis | Publisher |\n|---|---:|---|---|---|\n' + '\n'.join(
            f"| {link(r)} | {r['factor_value']} | {r['factor_unit']} | {r['gwp_basis']} | {r['source'].split(' — ')[-1]} |" for r in rows if r['scope'] == scope))
    if held:
        t.append(f"Linked but not republished, because the publisher’s terms don’t allow it or we couldn’t confirm them: {', '.join(map(link, held))}.")
    return '\n\n'.join(t)


def main():
    files, rows, held, head = build()
    readme = open(os.path.join(ROOT, 'README.md'), encoding='utf-8').read()
    block = f"<!-- factors:start -->\nData version {head['data_version']}, updated {head['data_updated']}.\n\n{table(rows, held)}\n<!-- factors:end -->"
    files['README.md'], n = re.subn(r'<!-- factors:start -->.*?<!-- factors:end -->', lambda m: block, readme, flags=re.S)
    if n != 1:
        raise SystemExit('README.md: the factors markers are missing')
    changed = []
    for name, text in files.items():
        path = os.path.join(ROOT, name)
        old = open(path, encoding='utf-8').read() if os.path.exists(path) else ''
        if old != text:
            changed.append(name)
            if '--check' not in sys.argv:
                with open(path, 'w', encoding='utf-8') as fh:
                    fh.write(text)
    print(f'{len(rows)} values, {len(held)} linked only; changed:', ', '.join(changed) or 'nothing')
    if '--check' in sys.argv and changed:
        sys.exit(1)


if __name__ == '__main__':
    main()
