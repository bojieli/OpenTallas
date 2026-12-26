#!/usr/bin/env python3
"""Records for a landing ring whose timing library was derived again after its export (read by landing_lib.py).

    landing_lib_record.py derive RING SRC SIGNOFF TT_LIB FF_LIB OUT --release DIR --ff-bound-ps PS
    landing_lib_record.py tie RING EVIDENCE OUT [--remote "ssh ... user@host"] [--root DIR]

derive: SRC holds base/ (6_final.odb, 6_final.v, LEF, route_binding.json and its logs) and kit/ (constraint.sdc, sdc_lint.json, config.mk,
nomcap/); SIGNOFF is the signoff.json clock_contract.json names.  It must name this database and these constraints.  The regular
sign-off (signoff.py run) of the tool release DIR runs again in OUT: it extracts the wire data from the database and writes both
timing models.  They must equal TT_LIB and FF_LIB byte for byte, without exception, and the new verdict must be SIGNED.
OUT gets derivation.json: ring, verdict and the sha256 of libraries, models, database, wire data, constraints, configuration,
signoff.json, release files used, image and this tool.

tie: reads the signed archive (only `cat`, `sha256sum`, `stat`, one file at a time; nothing is written there).  The INDEX.tsv row of
the ring must name the database and the signoff.json beside it; both files are hashed again; that signoff.json must equal the one in
EVIDENCE (landing_evidence/ of the view).  OUT gets tie.json.  The ring's database and its first sign-off belong together only by this.

A record is evidence for a reader who can run the tool again.  It is not a signature: anyone who can write the tree can write one.
landing_lib.py therefore also needs its sha in landing_lib_accepted.json, which is changed only by a reviewed pull request.
exit 0 = equal / tied, 1 = different, 2 = could not be done"""
import argparse
import hashlib
import json
import os
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

ARCHIVE = '/archive/opentallas-signed-1114'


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


def tie(ring, evidence, out, remote=None, root=ARCHIVE):
    def ask(*cmd):
        line = ' '.join(shlex.quote(str(x)) for x in cmd)
        r = subprocess.run([*shlex.split(remote), line] if remote else list(map(str, cmd)), capture_output=True)
        if r.returncode:
            raise ValueError(f'{line}: rc {r.returncode} {r.stderr.decode(errors="replace").strip()[-200:]}')
        return r.stdout

    index = ask('cat', f'{root}/INDEX.tsv')
    lines = index.decode().splitlines()
    head = lines[0].split('\t')
    rows = [(x, dict(zip(head, x.split('\t')))) for x in lines[1:]]
    rows = [(x, r) for x, r in rows if r.get('element') == ring and r.get('kind') == 'core']
    if len(rows) != 1:
        raise ValueError(f'{len(rows)} rows for {ring} in {root}/INDEX.tsv, not one')
    line, row = rows[0]
    odb, so = row['db'], row['meta']
    if Path(odb).parent != Path(so).parent or Path(odb).name != '6_final.odb' or Path(so).name != 'signoff.json':
        raise ValueError(f'the row names {odb} and {so}, not one folder')
    got = {p: ask('sha256sum', p).decode().split()[0] for p in (odb, so)}
    if got[odb] != row['sha256']:
        raise ValueError(f'the archived database is {got[odb]}, the row says {row["sha256"]}')
    mine = sha(Path(evidence) / 'signoff.json')
    rec = {'schema': 'landing_lib_tie/1', 'ring': ring, 'verdict': 'TIED' if got[so] == mine else 'NOT_TIED', 'database_sha256': got[odb],
           'evidence_signoff_sha256': mine, 'archive_signoff_sha256': got[so], 'archive_database': odb, 'archive_signoff': so,
           'archive_database_mtime': int(ask('stat', '-c', '%Y', odb)), 'archive_signoff_mtime': int(ask('stat', '-c', '%Y', so)),
           'index_row': line, 'index_sha256': hashlib.sha256(index).hexdigest(), 'tool_sha256': sha(__file__)}
    Path(out).mkdir(parents=True, exist_ok=True)
    with open(Path(out) / 'tie.json', 'x') as f:
        f.write(json.dumps(rec, indent=1, sort_keys=True) + '\n')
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
    z = a.parse_args(argv)
    try:
        r = derive(z.ring, z.src, z.signoff, z.tt_lib, z.ff_lib, z.out, z.release, z.ff_bound_ps) if z.cmd == 'derive' else tie(z.ring, z.evidence, z.out, z.remote, z.root)
    except (ValueError, KeyError, OSError) as e:
        print(f'LANDING_LIB_{z.cmd.upper()} NOT DONE {z.ring}: {e}')
        return 2
    print(f'LANDING_LIB_{z.cmd.upper()} {r["verdict"]} {z.ring} database {r["database_sha256"]}')
    return 0 if r['verdict'] in ('EQUAL', 'TIED') else 1


if __name__ == '__main__':
    sys.exit(main())
