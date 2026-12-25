"""How far the calendar launches an FP8 phase ahead, read from the bound column netlists.

A q element built with GO_BOUNDARY=1 registers go once more than its data; without one edge of lead it loses the first beats of
every phase.  The value comes from each instance's own parameter or, where the netlist gives none, from the default of the
module that is instantiated.  One calendar serves every column, so columns or elements that differ are a fault, not a guess."""
import re
from pathlib import Path

ELEM = 'ot_v41_rom_elem_q_qxpq_w10'                      # and its _gb / _gb_split / _gb_he / _gb_hw forms
INST = re.compile(r'^\s*(' + ELEM + r'\w*)\s*(#\s*\(.*?\)\s*)?(u_\w+)\s*\(', re.M | re.S)
ROOT = Path(__file__).resolve().parents[3]


def _code(text):
    return re.sub(r'//[^\n]*|/\*.*?\*/', '', text, flags=re.S)


def defaults(dirs):
    """{module: GO_BOUNDARY default}; a module without the parameter has no such register (0)"""
    out = {}
    for d in dirs:
        for f in sorted(Path(d).glob('*.sv')) + sorted(Path(d).glob('*.v')):
            text = f.read_text(errors='replace')
            if ELEM not in text:
                continue
            for m in re.finditer(r'^\s*module\s+(' + ELEM + r'\w*)\b(.*?)\)\s*;', _code(text), re.M | re.S):
                p = re.search(r'\bGO_BOUNDARY\s*=\s*([^,)\s]+)', m.group(2))
                v = 0 if p is None else int(p.group(1)) if p.group(1).isdigit() else None
                if out.setdefault(m.group(1), v) != v:
                    raise ValueError(f'{m.group(1)}: two sources with GO_BOUNDARY {out[m.group(1)]} and {v}')
    return out


SKEW = 1          # one more edge: the plan's stages bring some words up to 4 edges before go (frame_schedule_asb.q_bank_check)


def calendar_lead(bound_rtl, sources=None):
    """edges the FP8 launch goes ahead on a bound die; elements without the go register keep 0 (no bound column has them)"""
    v = lead(bound_rtl, sources)
    return v + SKEW if v else 0


def lead(bound_rtl, sources=None):
    """0 or 1 edge for the whole die"""
    base = defaults([bound_rtl] if sources is None else sources)
    if sources is None:
        base = {**defaults([ROOT / 'rtl/v41rom']), **base}               # the bind's own copy of a module wins
    got = {}
    for f in sorted(Path(bound_rtl).glob('col_*.sv')) + sorted(Path(bound_rtl).glob('col_*.v')):
        for master, params, inst in INST.findall(_code(f.read_text(errors='replace'))):
            p = re.search(r'\.GO_BOUNDARY\s*\(\s*([^)]*?)\s*\)', params)
            v = (int(p.group(1)) if p.group(1).isdigit() else None) if p else base.get(master)
            if v not in (0, 1):
                raise ValueError(f'{f.name} {inst} ({master}): GO_BOUNDARY is not known')
            got.setdefault(v, []).append(f'{f.name}:{inst}')
    if not got:
        raise ValueError(f'no {ELEM}* element in the bound columns {bound_rtl}')
    if len(got) > 1:
        raise ValueError('q elements with and without GO_BOUNDARY in one die: ' + '; '.join(f'{k}: {len(v)}, first {v[0]}' for k, v in sorted(got.items())))
    return next(iter(got))
