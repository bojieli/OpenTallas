"""A P beat may not read its softmax row before the row is in the P store.

The read has a compiled date (slice-local: PIO + 2 cycles a beat), the row comes with its own valid bit after the scores have
crossed the lanes to the slice.  Too early a read is a fault of the slice only when it runs (dsdv_svc_rs.sv, `missing`), so the
compiler has to refuse the programme.  slack = nominal slack + what the programme adds to PIO - what the lanes add to the row.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE), str(ROOT / 'tools/die_plan')]
import svc_arrival_check as A  # noqa: E402
import svc_cycles  # noqa: E402

RTL = ROOT / 'rtl/dsrom_sys/s81_dv/svc_rs'
# cycles from the write of row 0 to its read without any lane or added date, per slice: measured in the 16-slice bench (T29 lanes, start
# phase 1, the worse one by a cycle) minus what lanes and PIO add there.  Row 0 is the tightest row in every slice.
NOMINAL = {0: 19, 1: 29, 2: 29, 3: 19, 4: 19, 5: 9, 6: 9, 7: 19, 8: 39, 9: 29, 10: 29, 11: 19, 12: 39, 13: 29, 14: 29, 15: 19}
LEAST = 1            # the row count is a register: a row written at edge t can be read from t + 1 on
CORE_ROWS = 6        # the hard softmax cores answer six cycles later than their source; counted always, also when no date was moved for it


def _rom(name, fn):
    t = (RTL / name).read_text()
    t = t[t.index(f'] {fn}('):]
    r = {int(s): int(h, 16) for s, h in re.findall(r"4'd(\d+): *" + fn + r" = \d+'h([0-9a-f]+)", t[:t.index('endfunction')])}
    if sorted(r) != list(range(16)):
        raise ValueError(f'{name}: {fn} has no entry for every slice')
    return r


def row_needs(lanes, slices, start):
    """{slice: cycles its softmax rows come later, counted from the slice's own job counter, than without lanes}"""
    roles = dict(rs=_rom('dsdv_svc_rs_roles.svh', 'rs_role'), sx=_rom('dsdv_svc_sx_roles_h8.svh', 'sx_role'))
    S, zero = range(16), dict.fromkeys(range(16), 0)
    col = lambda k: {s: slices[f'{s:02d}'][k] for s in S}  # noqa: E731
    m = A.Model(roles, lambda k, a, b: lanes[f'{k}_{a:02d}_{b:02d}'], col('cut_d'), col('seam_in'), col('seam_out'), 0,
                start={s: start[f'{s:02d}'] for s in S})
    n = A.Model(roles, lambda k, a, b: 0, zero, zero, zero, 0)
    return {s: (m.tap(s) - m.leaf(s)[0]) - (n.tap(s) - n.leaf(s)[0]) for s in S}


def slack(res, pio_add, core_rows=CORE_ROWS):
    """{slice: cycles between the write of its first row and the read}"""
    need = row_needs(res['lanes'], res['slices'], res['start_offsets'])
    return {s: NOMINAL[s] + pio_add - need[s] - core_rows for s in range(16)}


def check(res, pio_add, core_rows=CORE_ROWS):
    """res = svc_arrival_check record of the bind, pio_add = all cycles the programme's PIO has more than the nominal one"""
    if type(pio_add) is not int or type(core_rows) is not int or core_rows < 0:
        raise ValueError(f'P read: PIO add {pio_add!r} and core registers {core_rows!r} have to be cycle counts')
    have = slack(res, pio_add, core_rows)
    bad = {s: v for s, v in have.items() if v < LEAST}
    if bad:
        raise ValueError('SVC_P_READ_EARLY: a P beat reads its softmax row before it is written: '
                         + ', '.join(f'slice {s:02d} {LEAST - v} cycles too early' for s, v in sorted(bad.items()))
                         + f' (PIO add {pio_add}, at least {pio_add + LEAST - min(bad.values())} needed)')
    return have
