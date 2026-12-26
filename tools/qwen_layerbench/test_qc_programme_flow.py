"""the layer programme passes the value check; each instruction class with a wrong or missing command does not"""
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dv_layer as L                # noqa: E402
import dv_lower as D                # noqa: E402
import dv_lower_mat as M            # noqa: E402
import qc_programme_flow as F       # noqa: E402

REC = L.compose(1)


def errors(change=None, match=None, drop=False):
    """errors of the programme after changing (cmd -> cmd) or dropping the first command whose label matches"""
    ev = [dict(e) for e in REC['events']]
    if match:
        i = next(i for i, e in enumerate(ev) if re.search(match, e['label']))
        if drop:
            del ev[i]
        else:
            ev[i]['cmd'] = f"{change(int(ev[i]['cmd'], 16)):029x}"
    return F.check(dict(REC, events=ev))['errors']


def test_programme_is_clean():
    assert errors() == []


def test_landing_addresses_of_the_matrix_bench_are_caught():
    """the fault this check was written for: qkv and gate/up land in the regions of the matrix bench, the SU words read elsewhere"""
    reg, vm = M.vm_regions(D.ownership()), F.V.vm_map_vec(D.ownership())
    ev = [dict(e) for e in REC['events']]
    for e in ev:
        for fam, r in (('qkv', 'QKV'), ('gu', 'GU')):
            c = int(e['cmd'], 16)
            if e['label'].startswith(fam + ':') and D.decode_cmd(c)['sdst'] == F.V.DST_VM:
                e['cmd'] = f"{c + ((reg[r]['base'] - vm[r]['base']) << 26):029x}"
    err = '\n'.join(F.check(dict(REC, events=ev))['errors'])
    for part in ('qk.qkr reads VM QKV: never written', 'silu.gur reads VM GU: never written', 'overwritten before anybody reads it'):
        assert part in err


FIELD = dict(pidx=4, stn_dbase=30, stn_sbase=18, stn_words=7, ar_base=8, dd_base=32, root_rx=40, xc_words=7)


@pytest.mark.parametrize('match, field', [
    ('^SSQ', 'pidx'), ('^qk: q', 'pidx'), ('^attn: XA', 'pidx'), ('^resid1: RES1', 'pidx'), ('^resid2: RES2', 'pidx'), ('^silu: GU', 'pidx'),
    ('^qkv.*fin', 'stn_dbase'), ('^gu.*fin', 'stn_dbase'), ('^o: STN', 'stn_dbase'), ('^down: STN', 'stn_dbase'),
    ('^qkv.*fin', 'stn_sbase'), ('^gu.*fin', 'stn_sbase'), ('^o: STN', 'stn_sbase'), ('^down: STN', 'stn_sbase'),
    ('^gu.*fin', 'stn_words'), ('^o: STN', 'stn_words'), ('^resid1: PORTS.*AR on', 'ar_base'), ('^attn: PORTS.*DD on', 'dd_base'),
    ('^resid1: ROOT', 'root_rx'), ('^resid2: ROOT', 'root_rx'), ('^o: XC', 'xc_words'), ('^down: XC', 'xc_words')])
def test_wrong_field_is_caught(match, field):
    assert errors(lambda c: c + (1 << FIELD[field]), match)


@pytest.mark.parametrize('match', ['^SSQ', '^qkv.*snd', '^qkv.*fin', '^qk: q', '^attn: STREAM', '^attn: PORTS.*DD on', '^attn: PORTS.*DD off',
                                   '^attn: XA', '^o: STN', '^o: XC', '^resid1: STREAM', '^resid1: PORTS.*AR on', '^resid1: PORTS.*AR off',
                                   '^resid1: RES1', '^gu.*fin', '^silu: STREAM', '^silu: GU', '^down: STN', '^down: XC', '^resid2: RES2'])
def test_missing_command_is_caught(match):
    assert errors(match=match, drop=True)
