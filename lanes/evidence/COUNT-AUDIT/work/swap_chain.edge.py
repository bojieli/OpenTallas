#!/usr/bin/env python3
"""swap_chain.py: COUNT-AUDIT dry/apply chain that puts a repaired database of a counted unit into the count.
(results.tsv sweep row + DIE-BOUND pin + DIE-FIT FITS row [+ DIE-OBLIGATION note]).  Run on the workstation with ssh access to the hub (intel2).

  swap_chain.py --die KV --unit U --db FULL64 --record FULL64 --result-json drc_truth_result.json --pins PINS.json[.gz] --ports PORTS.json.gz
                [--oblig-note TEXT] [--need-waiver] [--index-check] [--sweep-peak 54 --sweep-host epyc8] [--out DIR]
      DRY (default): every check, then the exact diffs + .new.tsv per ledger under --out (default ./swap-<unit>); nothing is written anywhere.
  ... --apply --expect DIE-FIT=sha12,DIE-BOUND=sha12,DIE-OBLIGATION=sha12,results=sha12
      APPLY: only with --expect naming the live base sha12 of EVERY ledger the dry run touched, rechecked under the hub copy at write time;
      any mismatch writes NOTHING.  Backups go to hub lanes/evidence/COUNT-AUDIT-BACKUPS-<unit>-<stamp>/ (sha256 listed).  The results.tsv master
      (~/sweep2/results.tsv, flock on results.tsv.lock, the hub copy follows by sync) is written LAST.  Commit is done by hub bin/coord-commit.sh.

Checks (all must pass, else exit 2 and nothing is produced): result json is opentallas.drc_truth.v1 and its odb_sha256 == --db; real_candidates is an integer
(a result with real > 0 is shown and the sweep row is still the TRUE count, the swap is then refused unless the counted database is worse: --allow-real-gt0 is not offered);
tool sha reported; the unit/db are not already in results/DIE-BOUND/DIE-FIT (no duplicates); the pin dump sha equals --db and has no error; die_fit_row.py (rt/current)
verdict is FITS (anything else: refused, a swap needs a FITS row); with --need-waiver the hub SDC-PROVENANCE-WAIVER.tsv has a row for (unit, db); with --index-check
the AGIdock INDEX has a row with this record and db.
"""
import argparse, base64, datetime, difflib, gzip, hashlib, json, os, re, shlex, subprocess, sys, time
from pathlib import Path

HUB = "intel2"
LANES = os.environ.get("SWAP_LANES", "~/coord/lanes")      # test copy of the hub lanes directory (never set in production)
TEST = "SWAP_LANES" in os.environ
RT = "/srv/opentallas-scratch2/claude/rt/current"


def sh(cmd, check=True, inp=None):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, input=inp)
    if check and r.returncode:
        raise SystemExit("command failed (%d): %s\n%s" % (r.returncode, cmd[:200], r.stderr[:400]))
    return r.stdout


def hub(cmd):
    return sh("ssh -o ConnectTimeout=15 %s %s" % (HUB, shlex.quote(cmd)))


def sha12(b):
    return hashlib.sha256(b).hexdigest()[:12]


def hub_file(name):
    data = subprocess.run(["ssh", HUB, "cat %s/%s" % (LANES, name)], capture_output=True, check=True).stdout
    return data


def fail(msg):
    print("REFUSED: " + msg, file=sys.stderr)
    sys.exit(2)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--die", required=True); ap.add_argument("--unit", required=True)
    ap.add_argument("--db", required=True); ap.add_argument("--record", required=True)
    ap.add_argument("--result-json", required=True); ap.add_argument("--pins", required=True); ap.add_argument("--ports", required=True)
    ap.add_argument("--oblig-note"); ap.add_argument("--need-waiver", action="store_true"); ap.add_argument("--index-check", action="store_true")
    ap.add_argument("--sweep-peak", default="54"); ap.add_argument("--sweep-host", default="-"); ap.add_argument("--out")
    ap.add_argument("--evidence-note", default="", help="free text for the DIE-BOUND evidence column (what was measured)")
    ap.add_argument("--replace-bound", action="store_true", help="drop the existing DIE-BOUND row of this (die, unit) before appending"); ap.add_argument("--oblig-replace", action="store_true", help="replace the unit DIE-OBLIGATION row text instead of appending"); ap.add_argument("--apply", action="store_true"); ap.add_argument("--expect", default="")
    ap.add_argument("--edge-verdict", help="SEAM-REVIEW verdict.json that dismisses the real_candidates of this db as window-edge ARTEFACTs (OWNER 12-23); needed (and only then accepted) when real_candidates > 0")
    ap.add_argument("--edge-seam-ref", help="host:path text for the seam_verdict column of the DRC-EDGE-WAIVER row (default: this host and the --edge-verdict path)")
    a = ap.parse_args()
    for v, n in ((a.db, "--db"), (a.record, "--record")):
        if not re.fullmatch(r"[0-9a-f]{64}", v):
            fail("%s must be 64 lowercase hex" % n)
    out = Path(a.out or "swap-%s" % a.unit); out.mkdir(parents=True, exist_ok=True)

    # 1. result file
    res = json.loads(Path(a.result_json).read_text())
    if res.get("schema") != "opentallas.drc_truth.v1": fail("result json schema is not opentallas.drc_truth.v1")
    if res.get("odb_sha256") != a.db: fail("result json odb_sha256 %s != --db" % str(res.get("odb_sha256"))[:12])
    real, markers = res.get("real_candidates"), res.get("report_markers")
    if not isinstance(real, int) or not isinstance(markers, int): fail("real_candidates / report_markers not integers")
    tool = str(res.get("tool_sha256") or "")
    if not tool: fail("result json has no tool_sha256")
    classes = {k: v for k, v in res.items() if k.startswith("class_")}
    print("CHECK result: real %d of %d markers, tool %s, %s" % (real, markers, tool[:12], classes))
    if real != 0:
        print("NOTE: real %d > 0: the sweep row is still the true count; a swap onto a database with real > 0 is refused" % real)
        if not a.edge_verdict:
            fail("real_candidates %d > 0: not a repair that proves DRC 0" % real)
        print("NOTE: --edge-verdict given: accepted only if the simulated lanes copy (results row + DRC-EDGE-WAIVER row + verdict copy) makes tally_marks.drc_state 'proven' with the dismissed count EXACTLY %d" % real)
    elif a.edge_verdict:
        fail("--edge-verdict given but real_candidates is 0: nothing to dismiss")
    # 2. pins
    pj = Path(a.pins); pins = json.loads((gzip.open if pj.suffix == ".gz" else open)(pj, "rt").read())
    if pins.get("sha") != a.db: fail("pin dump sha %s != --db" % str(pins.get("sha"))[:12])
    if pins.get("error"): fail("pin dump has an error: %s" % pins["error"])
    print("CHECK pins: %d pins, bbox %s, dump sha ok" % (len(pins["pins"]), pins.get("bbox")))
    # 3. live ledgers
    led = {"results": "evidence/SIGNED-DRC-SWEEP2/results.tsv", "DIE-BOUND": "DIE-BOUND.tsv", "DIE-FIT": "DIE-FIT.tsv", "DIE-OBLIGATION": "DIE-OBLIGATION.tsv"}
    _MASTER = Path(os.environ.get("SWAP_RESULTS_MASTER") or Path.home() / "sweep2" / "results.tsv")
    if a.edge_verdict: led["DRC-EDGE-WAIVER"] = "DRC-EDGE-WAIVER.tsv"
    live = {k: hub_file(v) for k, v in led.items() if k != "results"}
    live["results"] = _MASTER.read_bytes()          # the MASTER is the base of the results row (the hub copy follows by sync and may lag)
    base = {k: sha12(v) for k, v in live.items()}
    print("LIVE BASES:", base)
    if (a.unit.encode() + b"\t" + a.db.encode()) in live["results"]: fail("results.tsv already has a row for this unit and database")
    if a.db.encode() in live["DIE-BOUND"]: fail("DIE-BOUND already names this database")
    if any(l.startswith(("%s\t%s\t" % (a.die, a.unit))) and "\t%s\t" % a.db[:12] in l for l in live["DIE-FIT"].decode().splitlines()):
        fail("DIE-FIT already has a row for this unit and database")
    if a.need_waiver:
        w = hub_file("SDC-PROVENANCE-WAIVER.tsv").decode()
        if not any(l.startswith(a.unit + "\t" + a.db + "\t") for l in w.splitlines()): fail("no SDC-PROVENANCE-WAIVER row for (unit, db)")
        print("CHECK waiver row present")
    if a.index_check:
        idx = sh("ssh %s %s" % (HUB, shlex.quote("ssh -o ConnectTimeout=10 agidock 'grep %s /archive/opentallas-signed-1114/INDEX.tsv'" % a.record[:12])), check=False)
        if not any(a.db in l and a.record in l for l in idx.splitlines()): fail("no INDEX row with this record and database")
        print("CHECK INDEX row present")
    # 4. FIT via die_fit_row.py (dry, private candidates row so it knows the db before the tally does)
    tmp = out / "work"; tmp.mkdir(exist_ok=True)
    for n, f in (("tally", "STAGE1-TALLY.tsv"), ("fit", "DIE-FIT.tsv"), ("slot", "SLOT-OUTLINES.tsv")):
        (tmp / n).write_bytes(live["DIE-FIT"] if n == "fit" else hub_file(f))
    rowt = [l.split("\t") for l in (tmp / "tally").read_text().splitlines() if not l.startswith("#")]
    cur = [r for r in rowt if len(r) > 8 and r[0] == a.die and r[1] == a.unit]
    if not cur: fail("unit not in the live tally")
    cand = "\t".join([a.die, a.unit, cur[0][7], a.record, a.db, "timing=yes drc=yes", datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%S+00:00")]) + "\n"
    (tmp / "cand").write_text(cand)
    sh("rm -f %s/die_fit_row.py; scp -q epyc7:%s/tools/die_plan/die_fit_row.py %s/die_fit_row.py" % (tmp, RT, tmp))
    fitout = sh("python3 -I %s/die_fit_row.py %s %s %s --ports %s --pins %s --tally %s --candidates %s --slot-outlines %s --file %s 2>&1" % (
        tmp, a.die, a.unit, a.db, a.ports, a.pins, tmp / "tally", tmp / "cand", tmp / "slot", tmp / "fit"), check=False)
    m = [l for l in fitout.splitlines() if l.startswith(a.die + "\t" + a.unit + "\t")]
    if not m: fail("die_fit_row.py gave no row:\n" + fitout[:600])
    fr = m[0].split("\t")
    if fr[5] != "FITS": fail("die_fit_row verdict %s (a swap needs FITS): %s" % (fr[5], m[0][:300]))
    fr[2], fr[3] = cur[0][3], cur[0][5]
    fit_row = "\t".join(fr[:9] + ["plan ports vs pin dump (die_fit_row.py rt/current, swap_chain.py); record %s; dump sha %s; %d pins, bbox %s; %s" % (a.record[:12], a.db[:12], len(pins["pins"]), pins.get("bbox"), a.evidence_note)]) + "\n"
    print("CHECK die_fit_row: FITS 0/0/0 (%s)" % fr[6:9])
    # 5. rows
    ts = datetime.datetime.fromtimestamp(Path(a.result_json).stat().st_mtime).astimezone().isoformat(timespec="seconds")
    res_row = "\t".join([a.unit, a.db, "OK", str(real), str(markers), ts, "1", "64", "final", a.sweep_peak, a.sweep_host]) + "\n"
    bound_row = "\t".join([a.die, a.unit, a.db, "COUNT-AUDIT %s (swap_chain.py): repaired database of record %s; judged sweep real %d of %d (tool %s); %s; old pin: %s %s counted %s" % (
        time.strftime("%m-%d"), a.record[:12], real, markers, tool[:12], a.evidence_note, a.die, a.unit, cur[0][8][:12])]) + "\n"
    new = {"results": live["results"].decode() + res_row, "DIE-BOUND": ("".join(l for l in live["DIE-BOUND"].decode().splitlines(True) if not l.startswith("%s\t%s\t" % (a.die, a.unit))) if a.replace_bound else live["DIE-BOUND"].decode()) + bound_row, "DIE-FIT": live["DIE-FIT"].decode() + fit_row}
    if a.oblig_note:
        lines = live["DIE-OBLIGATION"].decode().splitlines(True)
        idx = [i for i, l in enumerate(lines) if l.startswith("%s\t%s\t" % (a.die, a.unit))]
        if len(idx) > 1: fail("DIE-OBLIGATION has %d rows for the unit" % len(idx))
        if idx and a.oblig_replace: lines[idx[0]] = "\t".join([a.die, a.unit, a.oblig_note]) + "\n"
        elif idx: lines[idx[0]] = lines[idx[0]].rstrip("\n") + " | " + a.oblig_note + "\n"
        else: lines.append("\t".join([a.die, a.unit, a.oblig_note]) + "\n")
        new["DIE-OBLIGATION"] = "".join(lines)
    edge_files = {}
    if a.edge_verdict:
        vb = Path(a.edge_verdict).read_bytes(); vj = json.loads(vb)
        if not (isinstance(vj.get("markers"), list) and vj["markers"] and vj["markers"][0] == markers): fail("verdict first-pass markers %s != drc_truth report_markers %d" % (str(vj.get("markers"))[:60], markers))
        vsha = hashlib.sha256(vb).hexdigest()
        wrow = "\t".join([a.die, a.unit, a.db, str(real), str(markers), "results.tsv %s sweep (this swap)" % time.strftime("%Y-%m-%d"), a.edge_seam_ref or "%s:%s" % (os.uname().nodename, os.path.realpath(a.edge_verdict)), vsha,
                          str(markers), "0", "0", "0", "OWNER 12-23: window-edge-only errors dismissed"]) + "\n"
        lw = live["DRC-EDGE-WAIVER"].decode()
        if a.db in lw: fail("DRC-EDGE-WAIVER already names this database")
        if not lw.endswith("\n"): fail("DRC-EDGE-WAIVER has no trailing newline")
        new["DRC-EDGE-WAIVER"] = lw + wrow
        edge_files["evidence/EDGE-WAIVER/%s.json" % a.db] = vb
        sim = dict(lanes=LANES, die=a.die, unit=a.unit, db=a.db, real=real, results=new["results"], waiver=new["DRC-EDGE-WAIVER"], verdict=base64.b64encode(vb).decode(),
                   oblig=(new.get("DIE-OBLIGATION") or live["DIE-OBLIGATION"].decode()), rt=RT)
        simcode = (
            "import sys,os,json,csv,shutil,tempfile,base64\n"
            "d=json.load(sys.stdin);csv.field_size_limit(10**9)\n"
            "sys.path.insert(0,d['rt']+'/tools/autopilot');import tally_marks as T\n"
            "L=os.path.expanduser(d['lanes']);t=tempfile.mkdtemp(prefix='swapsim');os.makedirs(t+'/evidence/EDGE-WAIVER');os.makedirs(t+'/evidence/SIGNED-DRC-SWEEP2')\n"
            "for f in os.listdir(L):\n"
            "    if f not in ('DRC-EDGE-WAIVER.tsv','evidence'): os.symlink(L+'/'+f,t+'/'+f)\n"
            "for f in os.listdir(L+'/evidence'):\n"
            "    if f not in ('EDGE-WAIVER','SIGNED-DRC-SWEEP2'): os.symlink(L+'/evidence/'+f,t+'/evidence/'+f)\n"
            "for f in os.listdir(L+'/evidence/SIGNED-DRC-SWEEP2'):\n"
            "    if f!='results.tsv': os.symlink(L+'/evidence/SIGNED-DRC-SWEEP2/'+f,t+'/evidence/SIGNED-DRC-SWEEP2/'+f)\n"
            "for f in os.listdir(L+'/evidence/EDGE-WAIVER'): os.symlink(L+'/evidence/EDGE-WAIVER/'+f,t+'/evidence/EDGE-WAIVER/'+f)\n"
            "open(t+'/evidence/SIGNED-DRC-SWEEP2/results.tsv','w').write(d['results']);open(t+'/DRC-EDGE-WAIVER.tsv','w').write(d['waiver'])\n"
            "open(t+'/evidence/EDGE-WAIVER/'+d['db']+'.json','wb').write(base64.b64decode(d['verdict']))\n"
            "rows=list(csv.DictReader((l for l in open(L+'/STAGE1-TALLY.tsv') if not l.startswith('#')),delimiter='\\t',quoting=csv.QUOTE_NONE))\n"
            "r=[x for x in rows if x['die']==d['die'] and x['unit']==d['unit']][0];r['odb_sha256']=d['db'];r['drc_router']='0';r['trim_spacing']=''\n"
            "ob=[l.split('\\t',2)[2].rstrip('\\n') for l in d['oblig'].splitlines(True) if l.startswith(d['die']+'\\t'+d['unit']+'\\t')];r['die_obligation']=ob[0] if ob else ''\n"
            "T.set_sweep(t+'/',[r])\n"
            "print(json.dumps(dict(state=T.drc_state(r),bad=[list(x) for x in T._EDGE_BAD],edge=T._EDGE.get(d['db']),sweep_after=T._SWEEP.get(d['db']),real=d['real'])))\n"
            "shutil.rmtree(t,ignore_errors=True)\n")
        rs = subprocess.run(["ssh", HUB, "python3 -I -c %s" % shlex.quote(simcode)], input=json.dumps(sim), capture_output=True, text=True, timeout=300)
        try: sr = json.loads(rs.stdout.strip().splitlines()[-1])
        except Exception: fail("edge simulation gave no result (rc %d): %s" % (rs.returncode, (rs.stdout + rs.stderr)[-400:]))
        print("SIM edge:", sr)
        if sr["state"] != "proven" or sr["bad"] or sr["edge"] != real or sr["sweep_after"] != 0: fail("edge simulation not clean (state proven, _EDGE_BAD empty, dismissed == real %d, sweep after 0 required): %s" % (real, sr))
    # forbidden strings in any text that lands in a mark column (die_obligation)
    if a.oblig_note:
        for s in ("DRC FAIL:", "DRC FAIL MARK DROPPED", "counter source unverified", "DIE-PAD-HITS", "alternative witness: no", "plan row owed"):
            if s in a.oblig_note: fail("obligation note contains the counter keyword %r" % s)
    for k, txt in new.items():
        (out / ("%s.new.tsv" % k)).write_text(txt)
        d = "".join(difflib.unified_diff(live[k].decode().splitlines(True), txt.splitlines(True), "%s (live, base sha %s)" % (led[k], base[k]), "%s (dry)" % led[k], n=0))
        (out / ("%s.diff" % k)).write_text(d)
        print("DIFF %-15s base %s  +%d line(s)" % (k, base[k], sum(1 for l in d.splitlines() if l.startswith("+") and not l.startswith("+++"))))
    if not a.apply:
        print("DRY RUN: nothing written. Files in %s" % out)
        return
    # APPLY: ALL-OR-NOTHING (COORD 12-22): the master lock is taken first and held to the end; the three hub ledgers are re-read, checked against the expected
    # bases and replaced inside ONE remote process (tmp + rename, rollback on any error); the master row is appended last under the same lock, its base was checked first.
    import fcntl, shutil
    exp = dict(x.split("=") for x in a.expect.split(",") if x)
    sw = _MASTER
    hubk = [k for k in ("DIE-FIT", "DIE-BOUND", "DIE-OBLIGATION", "DRC-EDGE-WAIVER") if k in new]
    for k in hubk + ["results"]:
        if exp.get(k) != base[k]: fail("--expect %s=%s but the live base is %s: nothing written" % (k, exp.get(k), base[k]))
    stamp = time.strftime("%Y%m%d-%H%M%S"); bk = "evidence/COUNT-AUDIT-BACKUPS-%s-%s" % (a.unit, stamp)
    with open(str(sw) + ".lock", "a") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        cur_b = sw.read_bytes()
        if sha12(cur_b) != exp["results"]: fail("results master is at %s, --expect results=%s: nothing written" % (sha12(cur_b), exp["results"]))
        if cur_b[-1:] != b"\n": fail("results master has no trailing newline: nothing written")
        payload = {k: dict(file=led[k], base=base[k], new=base64.b64encode(new[k].encode()).decode()) for k in hubk}
        payload["__create__"] = {p: base64.b64encode(b).decode() for p, b in edge_files.items()}
        remote = (
            "import json,sys,os,hashlib,shutil\n"
            "d=json.load(sys.stdin);L=os.path.expanduser(sys.argv[1]);bk=os.path.join(L,sys.argv[2]);import base64\n"
            "cr=d.pop('__create__',{})\n"
            "for p in cr:\n"
            "    if os.path.exists(os.path.join(L,p)): print('EXISTS',p);sys.exit(9)\n"
            "cur={k:open(os.path.join(L,v['file']),'rb').read() for k,v in d.items()}\n"
            "for k,v in d.items():\n"
            "    h=hashlib.sha256(cur[k]).hexdigest()[:12]\n"
            "    if h!=v['base']: print('BASE-MOVED',k,h,v['base']);sys.exit(7)\n"
            "os.makedirs(bk,exist_ok=True);sums=[]\n"
            "for k,v in d.items():\n"
            "    n=os.path.basename(v['file']);open(os.path.join(bk,n),'wb').write(cur[k]);sums.append(hashlib.sha256(cur[k]).hexdigest()+'  '+n)\n"
            "open(os.path.join(bk,'SHA256SUMS'),'a').write('\\n'.join(sums)+'\\n')\n"
            "done=[];made=[]\n"
            "try:\n"
            "    for k,v in d.items():\n"
            "        p=os.path.join(L,v['file']);t=p+'.swapchain.tmp';open(t,'wb').write(base64.b64decode(v['new']));os.chmod(t,0o664);os.replace(t,p);done.append(k)\n"
            "    for p,b in cr.items():\n"
            "        q=os.path.join(L,p);open(q,'xb').write(base64.b64decode(b));os.chmod(q,0o664);made.append(q)\n"
            "except BaseException as e:\n"
            "    for q in made: os.remove(q)\n"
            "    for k in done:\n"
            "        p=os.path.join(L,d[k]['file']);t=p+'.swapchain.tmp';open(t,'wb').write(cur[k]);os.replace(t,p)\n"
            "    print('ROLLED-BACK',repr(e));sys.exit(8)\n"
            "print('HUB-WRITTEN',' '.join(done),' '.join(os.path.basename(m) for m in made))\n")
        r = subprocess.run(["ssh", HUB, "python3 -I -c %s %s %s" % (shlex.quote(remote), shlex.quote(LANES), shlex.quote(bk))], input=json.dumps(payload), capture_output=True, text=True, timeout=300)
        print(r.stdout.strip(), r.stderr.strip()[-300:])
        if r.returncode: fail("hub write refused/rolled back (rc %d): nothing written to the results master either" % r.returncode)
        shutil.copy2(sw, str(sw) + ".bak-%s-%s" % (a.unit, stamp))
        with open(sw, "ab") as f: f.write(res_row.encode())
        print("results master written: %s -> %s (hub copy follows by sync)" % (exp["results"], sha12(sw.read_bytes())))
    files = " ".join("lanes/%s" % p for p in edge_files) + " " + " ".join("lanes/%s" % led[k] for k in hubk) + " " + " ".join("lanes/%s/%s" % (bk, Path(led[k]).name) for k in hubk) + " lanes/%s/SHA256SUMS" % bk
    if TEST: print("TEST copy: commit skipped")
    else: print(hub("cd ~/coord; bin/coord-commit.sh 'COUNT-AUDIT %s swap chain via swap_chain.py (COORD write now; backups %s)' %s 2>&1 | tail -1" % (a.unit, bk, files)).strip())


if __name__ == "__main__":
    main()
