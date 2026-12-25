#!/usr/bin/env python3
"""One number for the return time of the Engram core E: RTL default, kit and compiler must agree.

    check_return_age.py [--config KIT/config.mk] [--bound-rtl BIND/rtl]

RTL       the default of RETURN_AGE in dsdv_eng_rr_e, dsdv_eng_rr_split and the die master dsdv_eng_rr (boot source and
          generated), under the defines of the kit (without --config: under OT_S81ENG_BOOT_CFG and without it)
kit       RETURN_AGE in VERILOG_TOP_PARAMS of config.mk; a kit that does not name it takes the RTL default
compiler  layer_prog/lower_eng.bound_return_age: the explicit parameter in the bound RTL; it is what the compiler schedules
          with as long as no boot word is sent
Prints ENG_RETURN_AGE PASS / FAIL; rc 1 on any difference.
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MASTERS = [('rtl/dsrom_sys/s81_dv/eng/dsdv_eng_rr_split.sv', 'dsdv_eng_rr_e'), ('rtl/dsrom_sys/s81_dv/eng/dsdv_eng_rr_split.sv', 'dsdv_eng_rr_split'),
           ('physical/die_plan/s81/bind/source_modules/dsdv_eng_rr_boot_source.sv', 'dsdv_eng_rr'),
           ('physical/die_plan/s81/bind/generated/dsdv_eng_rr.sv', 'dsdv_eng_rr')]


def visible(text, defines):
    """the lines a frontend sees (`ifdef / `ifndef / `else / `endif)"""
    out, st = [], []
    for line in text.splitlines():
        m = re.match(r'\s*`(ifdef|ifndef|else|endif)\b\s*(\w*)', line)
        if not m:
            if all(st):
                out.append(line)
        elif m[1] == 'else':
            st[-1] = not st[-1]
        elif m[1] == 'endif':
            st.pop()
        else:
            st.append((m[2] in defines) == (m[1] == 'ifdef'))
    return '\n'.join(out)


def rtl_ages(defines, root=ROOT):
    r = {}
    for f, mod in MASTERS:
        head = re.search(rf'^module {mod}\s*#\((.*?)^\)', visible((Path(root) / f).read_text(), defines), re.S | re.M)
        v = re.findall(r'parameter\s+integer\s+RETURN_AGE\s*=\s*(\d+)', head.group(1)) if head else []
        if len(v) != 1:
            raise ValueError(f'{f}: {mod} has no single RETURN_AGE default')
        r[f'{Path(f).name}:{mod}'] = int(v[0])
    return r


def kit(config):
    t = Path(config).read_text()
    v = {k: x for k, x in re.findall(r'^\s*export\s+(\w+)\s*[:?]?=\s*(.*)$', t, re.M)}
    p = v.get('VERILOG_TOP_PARAMS', '').split()
    return set(re.findall(r'-D\s*(\w+)', v.get('VERILOG_DEFINES', ''))), dict(zip(p[::2], p[1::2])).get('RETURN_AGE')


def check(config=None, bound=None, root=ROOT):
    """(ok, {name: number})"""
    if config is None:
        a, b = rtl_ages({'OT_S81ENG_BOOT_CFG'}, root), rtl_ages(set(), root)
        got = {**{k + ' (boot)': v for k, v in a.items()}, **{k: v for k, v in b.items()}}
        ok = len(set(a.values())) == 1 and len(set(b.values())) == 1
        ref = set(a.values()) | set(b.values())
    else:
        d, p = kit(config)
        got = rtl_ages(d, root)
        got['kit'] = int(p) if p is not None else next(iter(got.values()))
        ref = set(got.values())
        ok = len(ref) == 1
    if bound is not None:
        sys.path.insert(0, str(ROOT / 'tools/s81_dv/layer_prog'))
        import lower_eng
        got['compiler'] = lower_eng.bound_return_age(bound)[0]
        ok = ok and got['compiler'] in ref
    return ok, got


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--config')
    ap.add_argument('--bound-rtl')
    a = ap.parse_args()
    ok, got = check(a.config, a.bound_rtl)
    print('ENG_RETURN_AGE', 'PASS' if ok else 'FAIL', got)
    sys.exit(0 if ok else 1)
