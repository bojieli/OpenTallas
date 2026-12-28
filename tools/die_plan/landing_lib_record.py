#!/usr/bin/env python3
"""Records for a landing ring whose timing library was derived again after its export (read by landing_lib.py).

    landing_lib_record.py derive RING SRC SIGNOFF TT_LIB FF_LIB OUT --release DIR --ff-bound-ps PS
    landing_lib_record.py tie RING EVIDENCE OUT [--remote "ssh ... user@host"] [--root DIR] [--counted SHA256]
    landing_lib_record.py equal RING EVIDENCE FIRST_ODB COUNTED_ODB KIT OUT --release DIR

derive: SRC holds base/ (6_final.odb, 6_final.v, LEF, route_binding.json and its logs) and kit/ (constraint.sdc, sdc_lint.json, config.mk,
nomcap/); SIGNOFF is the signoff.json clock_contract.json names.  It must name this database and these constraints.  The regular
sign-off (signoff.py run) of the tool release DIR runs again in OUT: it extracts the wire data from the database and writes both
timing models.  They must equal TT_LIB and FF_LIB byte for byte, without exception, and the new verdict must be SIGNED.
OUT gets derivation.json: ring, verdict and the sha256 of libraries, models, database, wire data, constraints, configuration,
signoff.json, release files used, image and this tool.

tie: reads the signed archive (only `cat`, `sha256sum`, `stat`, one file at a time; nothing is written there).  The INDEX.tsv row of
the ring (or the two rows, sign-off and stored database) must name the database and the signoff.json beside it; both files are hashed again; that signoff.json must equal the one in
EVIDENCE (landing_evidence/ of the view).  OUT gets tie.json.  The ring's database and its first sign-off belong together only by this.
Third form, for a ring the archive holds only as a database row (kind t): the row's record must be the sha256 of EVIDENCE/signoff.json,
the signoff.json beside the database must be that file and say SIGNED, and the archived database must be --counted, the full sha256 of
the database in use.  Without --counted, or with any of these different, nothing is written.

equal: only for a ring whose export came from another database (FIRST_ODB, the one tie.json names) than the counted one.  KIT holds config.mk
and rtl/ with the reference RTL for lec.py.  OUT gets the netlist OpenROAD writes from each database; lec.py of the release DIR proves
these two and the export's own netlist (EVIDENCE/netlist.v) against KIT, then the same three with one gate input moved to another net,
which it must refute at a fully matched point.  equivalence.json holds the shas and the counts; anything open, unmatched or black = 1.

A record is evidence for a reader who can run the tool again.  It is not a signature: anyone who can write the tree can write one.
landing_lib.py therefore also needs its sha in landing_lib_accepted.json, which is changed only by a reviewed pull request.
exit 0 = equal / tied, 1 = different or not proved, 2 = could not be done"""
import argparse
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

ARCHIVE = '/archive/opentallas-signed-1114'
OPENROAD = '/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad'


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def derive(ring, src, signoff, tt_lib, ff_lib, out, release, ff_bound_ps, docker='docker'):
    src, signoff, out, release = (Path(x).resolve() for x in (src, signoff, out, release))
    libs = {'tt': Path(tt_lib).resolve(), 'ff': Path(ff_lib).resolve()}
    so = json.loads(signoff.read_text())
    odb = sha(src / 'base/6_final.odb')
    if so.get('name') != ring or so.get('verdict') != 'SIGNED':
        raise ValueError(f'{signoff} is {so.get("name")} {so.get("verdict")}, not {ring} SIGNED')
    if so['inputs'].get('odb_sha256') != odb:
        raise ValueError(f'the database {odb} is not the one the sign-off names')
    if so['sdc_file']['sha256'] != sha(src / 'kit/constraint.sdc'):
        raise ValueError('the constraints are not the ones the sign-off names')
    if out.exists():
        raise ValueError(f'{out} exists')
    out.mkdir(parents=True)
    for x in ('base', 'kit'):
        shutil.copytree(src / x, out / x)
    kit, tool = out / 'kit', release / 'tools/die_plan/signoff.py'
    cmd = [sys.executable, '-I', str(tool), 'run', '--base', out / 'base', '--sdc', kit / 'constraint.sdc', '--kit', kit, '--name', ring,
           '--corners', 'tt,ff', '--margin-policy', 'nominal', '--ff-vclk', 'bound-ff', '--ff-bound-ps', ff_bound_ps,
           '--ff-vclk-contract', f'declared core FF insertion {ff_bound_ps} ps = recipe insertion_ff_ps, kit context {kit}/sdc_lint.json',
           '--image', 'openroad/orfs:latest', '--docker', docker, '--out', out / 'so']
    with open(out / 'signoff.log', 'w') as log:
        rc = subprocess.run(list(map(str, cmd)), stdout=log, stderr=subprocess.STDOUT, env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1', 'OT_AUTO_EXPORT': '0'}).returncode
    if rc:
        raise ValueError(f'the sign-off ended with rc {rc}, see {out}/signoff.log')
    again = json.loads((out / 'so/signoff.json').read_text())
    model = {c: sha(out / f'so/{ring}_{c}.lib') for c in libs}
    want = {c: sha(p) for c, p in libs.items()}
    if sha(out / 'base/6_final.odb') != odb or again['inputs'].get('odb_sha256') != odb:
        raise ValueError('the sign-off did not run on this database')
    row = {'schema': 'landing_lib_derivation/1', 'ring': ring, 'verdict': 'EQUAL' if model == want and again.get('verdict') == 'SIGNED' else 'DIFFERENT',
           'library_sha256': want['tt'], 'model_sha256': model['tt'], 'ff_library_sha256': want['ff'], 'ff_model_sha256': model['ff'],
           'signoff_again': again.get('verdict'), 'database_sha256': odb, 'wire_data_sha256': {c: sha(out / f'so/{c}/rcx.spef') for c in libs},
           'constraints_sha256': so['sdc_file']['sha256'], 'config_sha256': sha(kit / 'config.mk'), 'signoff_sha256': sha(signoff),
           'ff_bound_ps': float(ff_bound_ps), 'release': release.name, 'release_signoff_py_sha256': sha(tool), 'image': again['orfs_image'], 'tool_sha256': sha(__file__)}
    (out / 'derivation.json').write_text(json.dumps(row, indent=1, sort_keys=True) + '\n')
    return row


def tie(ring, evidence, out, remote=None, root=ARCHIVE, counted=None):
    def ask(*cmd):
        line = ' '.join(shlex.quote(str(x)) for x in cmd)
        r = subprocess.run([*shlex.split(remote), line] if remote else list(map(str, cmd)), capture_output=True)
        if r.returncode:
            raise ValueError(f'{line}: rc {r.returncode} {r.stderr.decode(errors="replace").strip()[-200:]}')
        return r.stdout

    index = ask('cat', f'{root}/INDEX.tsv')
    lines = index.decode().splitlines()
    head = lines[0].split('\t')
    named = [(x, r) for x, r in ((x, dict(zip(head, x.split('\t')))) for x in lines[1:]) if r.get('element') == ring]
    mine = sha(Path(evidence) / 'signoff.json')
    rows = [(x, r) for x, r in named if r.get('kind') == 'core']
    if not rows:   # later exports: a sign-off row (kind c, record = sha256 of signoff.json) and a row (kind t) of the database stored beside it, both with its sha256
        for x, r in named:
            if r.get('kind') == 'c' and r.get('record') == mine:
                odb = str(Path(r['meta']).parent / '6_final.odb')
                rows += [(f'{x}\n{y}', dict(r, db=odb)) for y, q in named if q.get('kind') == 't' and q['db'] == odb and q['sha256'] == r['sha256']]
    alone = False
    if not rows:   # only a database row (kind t) whose record is the sha256 of the evidence's signoff.json: see the module text for what it needs
        rows = [(x, dict(r, db=str(Path(r['meta']).parent / '6_final.odb'))) for x, r in named if r.get('kind') == 't' and r.get('record') == mine]
        alone = bool(rows)
        if alone and not re.fullmatch('[0-9a-f]{64}', counted or ''):
            raise ValueError('a database row alone needs --counted, the full sha256 of the database in use')
    if len(rows) != 1:
        raise ValueError(f'{len(rows)} rows for {ring} in {root}/INDEX.tsv, not one')
    line, row = rows[0]
    odb, so = row['db'], row['meta']
    if Path(odb).parent != Path(so).parent or Path(odb).name != '6_final.odb' or Path(so).name != 'signoff.json':
        raise ValueError(f'the row names {odb} and {so}, not one folder')
    got = {p: ask('sha256sum', p).decode().split()[0] for p in (odb, so)}
    if got[odb] != row['sha256']:
        raise ValueError(f'the archived database is {got[odb]}, the row says {row["sha256"]}')
    if alone:
        if got[odb] != counted:
            raise ValueError(f'the archived database is {got[odb]}, not the counted {counted}')
        if got[so] != mine:
            raise ValueError(f"the archived signoff.json is {got[so]}, not the evidence's {mine}")
        text = ask('cat', so)
        if hashlib.sha256(text).hexdigest() != mine or json.loads(text).get('verdict') != 'SIGNED':
            raise ValueError(f'{so} is not the SIGNED sign-off of the evidence')
    rec = {'schema': 'landing_lib_tie/1', 'ring': ring, 'verdict': 'TIED' if got[so] == mine else 'NOT_TIED', 'database_sha256': got[odb],
           'evidence_signoff_sha256': mine, 'archive_signoff_sha256': got[so], 'archive_database': odb, 'archive_signoff': so,
           'archive_database_mtime': int(ask('stat', '-c', '%Y', odb)), 'archive_signoff_mtime': int(ask('stat', '-c', '%Y', so)),
           'index_row': line, 'index_sha256': hashlib.sha256(index).hexdigest(), 'tool_sha256': sha(__file__)}
    if alone:
        rec.update(row_kind='t', counted_database_sha256=counted)
    Path(out).mkdir(parents=True, exist_ok=True)
    with open(Path(out) / 'tie.json', 'x') as f:
        f.write(json.dumps(rec, indent=1, sort_keys=True) + '\n')
    return rec


def write_netlist(odb, out, docker='docker'):
    """the netlist OpenROAD writes from a database, no other step"""
    out = Path(out)
    out.mkdir(parents=True)
    (out / 'write.tcl').write_text('read_db /db/6_final.odb\nwrite_verilog /out/netlist.v\nexit\n')
    with open(out / 'write.log', 'w') as log:
        rc = subprocess.run([docker, 'run', '--rm', '--network', 'none', '-u', f'{os.getuid()}:{os.getgid()}', '-e', 'HOME=/tmp', '-v', f'{Path(odb).parent}:/db:ro',
                             '-v', f'{out}:/out', 'openroad/orfs:latest', OPENROAD, '-no_init', '-exit', '/out/write.tcl'], stdout=log, stderr=subprocess.STDOUT).returncode
    if rc or not (out / 'netlist.v').is_file():
        raise ValueError(f'no netlist from {odb}, see {out}/write.log')
    return out / 'netlist.v'


def plant(text):
    """one gate input moved to the net of another gate -> (text, what was changed)"""
    gates = list(re.finditer(r'(?m)^ *(?:AO22x1|AO21x1|OA21x2|NAND2x\w+|AOI22xp\w+|AOI21xp\w+)_ASAP7_75t_\w+ [^;]*;', text))
    if len(gates) < 8:
        raise ValueError(f'{len(gates)} gates to plant an error in')
    a, b = gates[len(gates) // 4], gates[3 * len(gates) // 4]
    p, q = (re.search(r'\.(A1?)\s*\(([^()]*)\)', g[0]) for g in (a, b))
    if not p or not q or p[2].strip() == q[2].strip():
        raise ValueError('no error could be planted')
    return text[:a.start() + p.start(2)] + q[2] + text[a.start() + p.end(2):], f'{a[0].split("(")[0].strip()} .{p[1]}: {p[2].strip()} -> {q[2].strip()}'


def equal(ring, evidence, first, counted, kit, out, release, docker='docker'):
    evidence, kit, out, release = (Path(x).resolve() for x in (evidence, kit, out, release))
    first, counted = Path(first).resolve(), Path(counted).resolve()
    dbs = {'first': sha(first), 'counted': sha(counted)}
    if dbs['first'] == dbs['counted']:
        raise ValueError('one database: tie is the record for it')
    if out.exists():
        raise ValueError(f'{out} exists')
    files = sorted(p for p in [kit / 'config.mk', *(kit / 'rtl').rglob('*')] if p.is_file())
    listing = {str(p.relative_to(kit)): sha(p) for p in files}
    reference = hashlib.sha256(json.dumps(listing, sort_keys=True).encode()).hexdigest()
    out.mkdir(parents=True)
    work = out / 'kit'
    for p in files:
        (work / p.relative_to(kit)).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(p, work / p.relative_to(kit))
    net = {'export': evidence / 'netlist.v', 'first': write_netlist(first, out / 'first', docker), 'counted': write_netlist(counted, out / 'counted', docker)}
    tool = release / 'tools/die_plan/lec.py'

    def lec(name, text):
        v = work / f'{name}.v'
        v.write_text(text)
        with open(out / f'{name}.log', 'w') as log:
            rc = subprocess.run([sys.executable, '-I', str(tool), str(work), '--netlist', str(v), '--out', str(work / f'lec_{name}'), '--image', 'openroad/orfs:latest',
                                 '--mem', '18', '--jobs', '4'], stdout=log, stderr=subprocess.STDOUT, env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'}).returncode
        r = json.loads((work / f'lec_{name}/lec.json').read_text())
        if r['netlist_sha256'] != sha(v) or r['top'] != ring:
            raise ValueError(f'lec.py judged another netlist or top than {name}')
        return rc, r

    row, good = {}, True
    for name, v in net.items():
        text = v.read_text()
        rc, r = lec(name, text)
        n, m = r['counts'], r['mapping']['counts']
        z = dict(netlist_sha256=sha(v), reference_sha256=reference, points=n['compare_points'], proved=n['proved'], open=n['differs'] + n['undecided'],
                 unmatched=sum(m[k] for k in ('unmapped_gold', 'unmapped_gate', 'unmapped_gate_anon')) + r['kept_registers']['missing']['n'],
                 black_boxes=len(r['black_boxes']), registers={k: v['n'] if isinstance(v, dict) else v for k, v in r['kept_registers'].items() if isinstance(v, int) or isinstance(v, dict) and 'n' in v})
        good &= rc == 0 and r['verdict'] == 'EQUIVALENT' and 0 < z['points'] == z['proved'] and not (z['open'] or z['unmatched'] or z['black_boxes'])
        broken, z['planted_change'] = plant(text)
        rc, r = lec(name + '_planted', broken)
        found = [x for x in r['failing'] if x['status'] == 'differs' and not x['cone_unmatched']]
        z['planted'] = 'REFUTED' if rc == 1 and r['verdict'] == 'NOT EQUIVALENT' and found and len(found) == len(r['failing']) else f'{r["verdict"]} rc {rc}'
        z['planted_points'] = [x['point'] for x in r['failing']]
        good &= z['planted'] == 'REFUTED'
        if name in dbs:
            z['database_sha256'] = dbs[name]
        row[name] = z
    if (sha(first), sha(counted)) != (dbs['first'], dbs['counted']):
        raise ValueError('a database changed during the run')
    rec = {'schema': 'landing_lib_equivalence/1', 'ring': ring, 'verdict': 'EQUIVALENT' if good else 'NOT_PROVED', 'reference_sha256': reference, 'reference_files': listing,
           **row, 'release': release.name, 'lec_py_sha256': sha(tool), 'image': 'openroad/orfs:latest', 'tool_sha256': sha(__file__)}
    (out / 'equivalence.json').write_text(json.dumps(rec, indent=1, sort_keys=True) + '\n')
    return rec


def main(argv=None):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = a.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('derive')
    for x in ('ring', 'src', 'signoff', 'tt_lib', 'ff_lib', 'out'):
        s.add_argument(x)
    s.add_argument('--release', required=True)
    s.add_argument('--ff-bound-ps', required=True)
    s = sub.add_parser('tie')
    for x in ('ring', 'evidence', 'out'):
        s.add_argument(x)
    s.add_argument('--remote')
    s.add_argument('--root', default=ARCHIVE)
    s.add_argument('--counted')
    s = sub.add_parser('equal')
    for x in ('ring', 'evidence', 'first', 'counted', 'kit', 'out'):
        s.add_argument(x)
    s.add_argument('--release', required=True)
    z = a.parse_args(argv)
    try:
        if z.cmd == 'derive':
            r = derive(z.ring, z.src, z.signoff, z.tt_lib, z.ff_lib, z.out, z.release, z.ff_bound_ps)
        elif z.cmd == 'tie':
            r = tie(z.ring, z.evidence, z.out, z.remote, z.root, z.counted)
        else:
            r = equal(z.ring, z.evidence, z.first, z.counted, z.kit, z.out, z.release)
    except (ValueError, KeyError, OSError) as e:
        print(f'LANDING_LIB_{z.cmd.upper()} NOT DONE {z.ring}: {e}')
        return 2
    print(f'LANDING_LIB_{z.cmd.upper()} {r["verdict"]} {z.ring} database {(r.get("counted") or r)["database_sha256"]}')
    return 0 if r['verdict'] in ('EQUAL', 'TIED', 'EQUIVALENT') else 1


if __name__ == '__main__':
    sys.exit(main())
