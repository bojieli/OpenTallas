#!/usr/bin/env python3
"""AUTOLOOP / S81 svc generator: append stage-depth defines to the die's as-built define list, in the LAUNCH TREE ONLY
(the generalised form of row S10-SVC-PCPIPE6-1203).  The defines are die-wide, so every svc slice (all 16, hi and lo)
gets the same depth -- the only uniform form of these cuts.  The plan is copied byte for byte.

  rows_s81_svc_defines.py IN_PLAN OUT_PLAN REPORT --asbuilt REL --define NAME[=N] [--define ...] [--reproof FILE]
      (cwd = launch tree; row_gate row form "script:<this>::{in} {out} {report} --asbuilt .. --define ..")
  rows_s81_svc_defines.py reprove --src SEALED --asbuilt REL --define .. --work DIR --rt RT [--overlay REL=FILE]
      the official dead_input_reproofs re-proof the bind needs after a define change (tools/die_plan/s81_dead_prove);
      writes DIR/reproof.json.  Needs yosys on PATH.

No --define: nothing is written (byte identical).  A define already present with the same value is kept (idempotent);
with another value the row refuses.  --reproof must be a PASS re-proof whose define list equals the new list.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import types
from pathlib import Path

NAME_RE = re.compile(r'[A-Za-z_]\w*(=[A-Za-z0-9_.]+)?')


class RowError(ValueError):
    pass


def merge_defines(have, add):
    """-> (new list, [defines actually added]); same name with another value is an error"""
    cur = {str(d).partition('=')[0]: str(d) for d in have}
    out, added = list(have), []
    for d in add:
        if not NAME_RE.fullmatch(d):
            raise RowError('bad define %r' % d)
        n = d.partition('=')[0]
        if n in cur:
            if cur[n] != d:
                raise RowError('define %s is already %s in the as-built list (asked %s)' % (n, cur[n], d))
            continue
        cur[n] = d
        out.append(d)
        added.append(d)
    return out, added


def _put(dst, data):
    if os.path.isdir(dst.parent):
        os.chmod(dst.parent, 0o755)
    if dst.is_symlink() or dst.exists():
        dst.unlink()
    dst.write_bytes(data)
    os.chmod(dst, 0o644)


def apply_row(tree, asbuilt_rel, defines, reproof=None):
    """edit tree/asbuilt_rel; -> report dict.  Writes nothing when no define is new."""
    ap = Path(tree) / asbuilt_rel
    raw = ap.read_bytes()
    d = json.loads(raw)
    new, added = merge_defines(d.get('defines', []), defines)
    rep = {'row': 'S81-SVC-DEFINES', 'added': added, 'asbuilt': asbuilt_rel,
           'sha_before': hashlib.sha256(raw).hexdigest()[:12]}
    if not added:
        rep['sha_after'] = rep['sha_before']
        return rep
    d['defines'] = new
    if reproof:
        src = Path(reproof)
        pj = json.loads(src.read_text())
        if pj.get('verdict') != 'PASS' or pj.get('defines') != new:
            raise RowError('re-proof %s is not a PASS of the new define list' % src)
        rel = 'results/token_pass/s81_svc_defines_reprove/%s.json' % hashlib.sha256(src.read_bytes()).hexdigest()[:16]
        q = Path(tree) / rel
        if '/S81-INT-R3/' in os.path.realpath(q.parent.parent):
            raise RowError('refusing to write into a sealed tree: %s' % os.path.realpath(q.parent.parent))
        os.makedirs(q.parent, exist_ok=True)
        _put(q, src.read_bytes())
        d['dead_input_reproofs'] = list(d.get('dead_input_reproofs', [])) + [rel]
        rep['reproof'] = rel
    _put(ap, json.dumps(d, indent=1).encode())
    rep['sha_after'] = hashlib.sha256(ap.read_bytes()).hexdigest()[:12]
    return rep


def reprove(a):
    src, work = Path(a.src), Path(a.work)
    root = work / 'root'
    root.mkdir(parents=True, exist_ok=True)
    for e in os.listdir(src):
        if e != 'rtl' and not (root / e).exists():
            os.symlink(src / e, root / e)
    if not (root / 'rtl').is_dir():
        subprocess.run(['cp', '-rs', str(src / 'rtl'), str(root / 'rtl')], check=True)
        subprocess.run(['find', str(root / 'rtl'), '-type', 'd', '!', '-perm', '-u+w', '-exec', 'chmod', 'u+w', '{}', '+'], check=True)
    for o in a.overlay or []:
        rel, _, f = o.partition('=')
        _put(root / rel, Path(f).read_bytes())
    man = json.loads((src / a.asbuilt).read_text())
    man['defines'], _ = merge_defines(man.get('defines', []), a.define)
    (root / 'asbuilt_probe.json').write_text(json.dumps(man, indent=1))
    sys.path.insert(0, os.path.join(a.rt, 'tools/die_plan'))
    import s81_dead_prove as P
    import dead_inputs
    seal = (src / '.src-manifest.sha256').read_text().split()[0]
    P.subprocess = types.SimpleNamespace(run=subprocess.run, check_output=lambda *x, **k: 'sealed-tree-manifest-' + seal + '\n')
    base = src / man['dead_input_proofs'][0]
    d = str(src / 'results/token_pass/s81_dead_inputs_2148') + '/'
    out = work / 'out'
    P.run(str(root), d + 'instances_j7_cfg7_rdx.json', d + 'blackbox_interfaces.sv', str(out), 'asbuilt_probe.json')
    shutil.copyfile(out / 'proof.json', root / 'reproof_probe.json')
    ok = dead_inputs._reproof_matches(json.load(open(base)), root, 'reproof_probe.json', man)
    shutil.copyfile(out / 'proof.json', work / 'reproof.json')
    print('REPROOF_MATCHES', ok)
    return 0 if ok else 1


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == 'reprove':
        p = argparse.ArgumentParser()
        for k in ('--src', '--asbuilt', '--work', '--rt'):
            p.add_argument(k, required=True)
        p.add_argument('--define', action='append', default=[])
        p.add_argument('--overlay', action='append')
        return reprove(p.parse_args(argv[1:]))
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('plan_in'); p.add_argument('plan_out'); p.add_argument('report')
    p.add_argument('--asbuilt', required=True)
    p.add_argument('--define', action='append', default=[])
    p.add_argument('--reproof')
    a = p.parse_args(argv)
    shutil.copyfile(a.plan_in, a.plan_out)
    try:
        rep = apply_row(os.getcwd(), a.asbuilt, a.define, a.reproof)
    except RowError as e:
        print('rows_s81_svc_defines: %s' % e, file=sys.stderr)
        return 1
    Path(a.report).write_text(json.dumps(rep, indent=1) + '\n')
    print('row S81-SVC-DEFINES added', rep['added'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
