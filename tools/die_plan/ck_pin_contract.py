#!/usr/bin/env python3
"""Per-clock-pin clock_contract.json of a SIGNED multi-clock routed view (S81-FORMG2 11-30).

core_clock_contract refuses a view with several clock pins whose signoff.json carries only the pooled pin-register
mean ("multiple clock pins need measured per-pin means").  The measurement is the stock one on the signed database:
  ck_insertion.py --base BASE --routed --raw-source --all-clocks --image openroad/orfs:asap7lock --output ck.json
(BASE = the signed 6_final.odb + 6_final.spef + a 6_final.sdc declaring each clock on its port).  This writer takes
that record only when it reproduces the signed record: the ODB sha is the signed routed_db_sha256, every liberty
clock pin is measured from the extracted SPEF with source latency 0, and at TT and FF the per-pin register counts
add up to the signed counts (pin registers and all registers) and the count-weighted per-pin means give the signed
pooled means within the 0.1 ps rounding of the measurement.

    ck_pin_contract.py --view VIEWDIR --measurement ck.json --base BASE
writes VIEWDIR/clock_contract.json and VIEWDIR/clock_pin_measurement.json.  Existing files are never overwritten."""
import argparse
import hashlib
import json
from pathlib import Path

import core_clock_contract as CC

TOL_PS = 0.1


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def contract(view, measurement, shas):
    """-> (clock_contract, receipt) for VIEWDIR from the ck_insertion record and the measured inputs' shas."""
    view = Path(view)
    libs = sorted(view.glob('*_tt.lib'))
    if len(libs) != 1:
        raise CC.ContractError(f'{view}: exactly one TT liberty required, found {len(libs)}')
    lib = libs[0]
    signed = view / 'signoff.json'
    record = json.loads(signed.read_text())
    if record.get('verdict') not in CC.SIGNED_VERDICTS:
        raise CC.ContractError(f'{signed}: core is not SIGNED')
    want = json.loads((view / 'PROVENANCE.json').read_text()).get('routed_db_sha256')
    if not want or shas.get('6_final.odb') != want:
        raise CC.ContractError(f"{view}: measured ODB {shas.get('6_final.odb')} is not the signed routed database {want}")
    if not shas.get('6_final.spef') or not shas.get('6_final.sdc'):
        raise CC.ContractError(f'{view}: SPEF and SDC shas required')
    names = sorted(CC.C.lib_clocks(lib))
    measured = measurement.get('clock_measurements') or {}
    if sorted(measured) != names:
        raise CC.ContractError(f'{view}: measured clock pins {sorted(measured)} != liberty clock pins {names}')
    source = (f'ck_insertion.py --routed --raw-source on signed 6_final.odb sha256 {want} + 6_final.spef sha256 '
              f"{shas['6_final.spef']}; receipt clock_pin_measurement.json")
    pins = {pin: {} for pin in names}
    census = {}
    for corner in ('tt', 'ff'):
        c = record.get('corners', {}).get(corner, {})
        if sorted(c.get('clock_ports') or []) != names:
            raise CC.ContractError(f"{signed}:{corner}: signed clock ports {c.get('clock_ports')} != {names}")
        for pin in names:
            m = measured[pin]
            if m.get('parasitics') != 'spef' or m.get('raw_source') is not True or m.get('db') != '6_final.odb':
                raise CC.ContractError(f'{pin}: raw extracted measurement of the routed database required')
            if m.get(corner, {}).get('errors') or not (m.get(corner, {}).get('boundary') or {}).get('n'):
                raise CC.ContractError(f'{pin}:{corner}: incomplete measurement')
        for group, key in (('boundary', 'insertion_pinflops'), ('all', 'insertion_all')):
            ref = c.get(key) or {}
            n = sum(measured[p][corner][group]['n'] for p in names)
            mean = sum(measured[p][corner][group]['n'] * measured[p][corner][group]['mean'] for p in names) / n
            if n != ref.get('n') or abs(mean - ref.get('mean', -1e9)) > TOL_PS:
                raise CC.ContractError(f'{view}:{corner}:{key}: per-pin census n {n} mean {mean:.3f} does not '
                                       f"reproduce the signed n {ref.get('n')} mean {ref.get('mean')}")
            census[f'{corner}.{key}'] = dict(n=n, mean_ps=round(mean, 3), signed_n=ref['n'], signed_mean_ps=ref['mean'])
        for pin in names:
            b = measured[pin][corner]['boundary']
            pins[pin][corner] = dict(mean_ps=float(b['mean']), n=int(b['n']), min_ps=b['min'], max_ps=b['max'],
                                     basis='pin_register_mean', source=f'{source}; clock pin {pin}, corner {corner}')
    out = dict(schema=CC.SCHEMA, view_lib_sha256=sha(lib), signed=True, signoff_verdict=record['verdict'],
               signoff_source=f'signoff.json sha256 {sha(signed)}', pins=pins)
    CC._validate(out, lib, names, view / 'clock_contract.json', True)
    receipt = dict(schema='opentallas.core_clock_pin_measurement.v1', inputs_sha256=shas,
                   signed_census_check=census, measurement=measurement)
    return out, receipt


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--view', required=True, type=Path)
    ap.add_argument('--measurement', required=True, type=Path)
    ap.add_argument('--base', required=True, type=Path, help='directory holding the measured 6_final.odb/.spef/.sdc')
    a = ap.parse_args()
    targets = [a.view / 'clock_contract.json', a.view / 'clock_pin_measurement.json']
    if any(t.exists() for t in targets):
        raise SystemExit(f'refusing to overwrite {targets}')
    shas = {f: sha(a.base / f) for f in ('6_final.odb', '6_final.spef', '6_final.sdc')}
    out, receipt = contract(a.view, json.loads(a.measurement.read_text()), shas)
    receipt['sdc_text'] = (a.base / '6_final.sdc').read_text()
    for path, doc in zip(targets, (out, receipt)):
        path.write_text(json.dumps(doc, indent=1) + '\n')
    print(json.dumps({p: {c: (v['n'], v['mean_ps']) for c, v in d.items()} for p, d in out['pins'].items()}))


if __name__ == '__main__':
    main()
