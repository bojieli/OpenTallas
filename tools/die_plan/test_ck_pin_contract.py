"""ck_pin_contract: per-pin means are accepted only when they reproduce the signed pooled census."""
import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ck_pin_contract as K  # noqa: E402
import core_clock_contract as CC  # noqa: E402

LIB = 'library (x) { cell ("m") {\n%s\n} }' % '\n'.join(
    f'pin("{p}") {{\n direction : input;\n clock : true;\n }}' for p in ('ck_k', 'ck_n'))


def _case(tmp_path):
    corner = dict(clock_ports=['ck_k', 'ck_n'], insertion_pinflops=dict(n=4, mean=261.0),
                  insertion_all=dict(n=8, mean=260.0))
    (tmp_path / 'signoff.json').write_text(json.dumps(dict(verdict='SIGNED', corners=dict(tt=corner, ff=corner))))
    (tmp_path / 'PROVENANCE.json').write_text(json.dumps(dict(routed_db_sha256='a' * 64)))
    (tmp_path / 'm_tt.lib').write_text(LIB)
    rec = {p: dict(parasitics='spef', raw_source=True, db='6_final.odb',
                   **{c: dict(errors=[], boundary=dict(n=2, mean=b, min=b, max=b),
                              all=dict(n=4, mean=a, min=a, max=a)) for c in ('tt', 'ff')})
           for p, b, a in (('ck_k', 260.0, 259.0), ('ck_n', 262.0, 261.0))}
    shas = {'6_final.odb': 'a' * 64, '6_final.spef': 'b' * 64, '6_final.sdc': 'c' * 64}
    return dict(clock_measurements=rec), shas


def test_contract_loads(tmp_path):
    m, shas = _case(tmp_path)
    out, receipt = K.contract(tmp_path, m, shas)
    (tmp_path / 'clock_contract.json').write_text(json.dumps(out))
    got = CC.load(dict(inst='u', lib=str(tmp_path / 'm_tt.lib')))
    assert got['ck_k']['corners']['tt']['mean_ps'] == 260.0 and got['ck_n']['corners']['ff']['mean_ps'] == 262.0
    assert got['ck_n']['signed'] and receipt['signed_census_check']['tt.insertion_pinflops']['n'] == 4


@pytest.mark.parametrize('mutate', ['count', 'mean', 'odb', 'placement', 'missing_pin'])
def test_contract_refuses(tmp_path, mutate):
    m, shas = _case(tmp_path)
    m = copy.deepcopy(m)
    r = m['clock_measurements']
    if mutate == 'count':
        r['ck_k']['tt']['boundary']['n'] = 3
    elif mutate == 'mean':
        r['ck_n']['ff']['boundary']['mean'] = 263.0
    elif mutate == 'odb':
        shas['6_final.odb'] = 'd' * 64
    elif mutate == 'placement':
        r['ck_k']['parasitics'] = 'placement-estimated'
    else:
        del r['ck_n']
    with pytest.raises(CC.ContractError):
        K.contract(tmp_path, m, shas)
