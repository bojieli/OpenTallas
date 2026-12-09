#!/usr/bin/env python3
"""clock_bay_maps_die.py -- the die-clock bay maps of every built partition type of one die, from the signed databases
(DIE-INTEG CLKBAY).  Run on the coordination hub; reads records, never writes next to them.

  clock_bay_maps_die.py run --die qwen_kvsys --plan PLAN.json --work NAME --out DIR [--cache F] [--index F]
                            [--parallel 4] [--mem 120] [--extra TYPE=HOST:/path/6_final.odb ...] [--only T,..]
  clock_bay_maps_die.py list   ...same selection, writes DIR/jobs.json only
  clock_bay_maps_die.py collect --out DIR --work NAME   pull the hosts' maps again (late host jobs) and rewrite MANIFEST.json
  clock_bay_maps_die.py host --jobs J.json --host H --out DIR [--parallel N]        (the per-host worker `run` starts)

run: for every plan type in the die's signed set (release_tree_plan_cache.json): the record's sign-off JSON names its routed
database (inputs.odb); only the database STAGE1-TALLY.tsv counts for the type is mapped (never the newest).  Per host one
`ot-run --hosts H` job maps that host's databases (clock_free_bays --odb; the plan outline must match); maps are copied to
DIR with MANIFEST.json (type, map sha256, source database path + sha256, free fraction, seconds) and the types left out with
the reason.  A map whose source database sha is unchanged is not rebuilt.
"""
import argparse
import concurrent.futures as CF
import hashlib
import json
import os
import shlex
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
HOSTS = ("intel1", "intel2", "epyc2", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3")
ROOT = "/srv/opentallas-scratch2/claude"
STATE = Path.home() / ".local/state/fleet-viz"
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=20"]
PROBE = r"""import hashlib, json, os, sys
for host, t, rec in json.load(sys.stdin):
    try:
        raw = open(rec, "rb").read(); d = json.loads(raw); odb = d["inputs"]["odb"]; s = os.stat(odb)
        sha = d["inputs"].get("odb_sha256")
        if not sha:
            h = hashlib.sha256()
            with open(odb, "rb") as f:
                for block in iter(lambda: f.read(1 << 24), b""):
                    h.update(block)
            sha = h.hexdigest()
        print(json.dumps([host, t, rec, odb, s.st_size, sha, hashlib.sha256(raw).hexdigest()]))
    except Exception as e:
        print(json.dumps([host, t, rec, None, 0, 0, type(e).__name__]))
"""


def sh(host, cmd, data=None, timeout=900, binary=False):
    r = subprocess.run(SSH + [host, cmd], input=data, capture_output=True, text=not binary, timeout=timeout)
    if r.returncode:
        raise RuntimeError(f"{host}: {cmd[:120]}: rc {r.returncode}: {r.stderr[-500:]}")
    return r.stdout


def signed_records(cache, die):
    """{type: [(host, signoff.json path)]} of the die's current-plan signed set, live hosts only"""
    out = {}
    for e in cache["plans"].values():
        if e.get("die") != die:
            continue
        for t, recs in (e.get("signed_types") or {}).items():
            for r in recs:
                host, _, rest = r.partition(":")
                if host in HOSTS and rest.startswith("/"):
                    out.setdefault(t, []).append((host, rest.split()[0]))
                else:
                    out.setdefault(t, [])
    return out


def archived_sizes(index, die):
    out = {}
    lines = (index.get("agidock_index_tsv") or "").splitlines()
    if lines:
        head = lines[0].split("\t")
        for line in lines[1:]:
            row = dict(zip(head, line.split("\t")))
            if row.get("die") == die and str(row.get("size", "")).isdigit():
                out.setdefault(row.get("element"), set()).add(int(row["size"]))
    return out


def choose(candidates, sizes, want):
    """candidates [(host, record, odb, size, odb sha256, record sha256)] and want = (database sha256, record sha256) of the
    counted row -> the candidate that IS that database (the counted record file first), else None: never the newest."""
    odb_sha, rec_sha = want
    pool = [c for c in candidates if c[4] == odb_sha]
    if not pool:
        return None
    best = sorted(pool, key=lambda c: (c[5] != rec_sha, c[3] not in sizes, c[0], c[1]))[0]
    return dict(host=best[0], record=best[1], odb=best[2], bytes=best[3], archived=best[3] in sizes, odb_sha256_counted=odb_sha)


def select(a):
    cache = json.loads(Path(a.cache).read_text())
    index = json.loads(Path(a.index).read_text()) if Path(a.index).is_file() else {}
    plan = json.loads(Path(a.plan).read_text())
    types = plan.get("partition_types") or plan["types"]
    recs = signed_records(cache, a.die)
    want = sorted(t for t in recs if t in types and (not a.only or t in a.only.split(",")))
    probes = {}
    for t in want:
        for host, rec in recs[t]:
            probes.setdefault(host, []).append((host, t, rec))
    cands = {}
    for host, items in probes.items():
        for line in sh(host, "python3 -I -c " + shlex.quote(PROBE), json.dumps(items)).splitlines():
            v = json.loads(line)
            if v[3]:
                cands.setdefault(v[1], []).append((v[0], v[2], v[3], v[4], v[5], v[6]))
    sizes = archived_sizes(index, a.die)
    import counted_db
    rows = counted_db.table(getattr(a, "tally", None))
    jobs, missing = [], {}
    for t in want:
        try:
            counted = counted_db.counted(a.die, t, rows)
        except counted_db.NotCounted as e:
            missing[t] = str(e)
            continue
        j = choose(cands.get(t, []), sizes.get(t, set()), counted)
        if j is None:
            missing[t] = "the counted database %s is not among the %d reachable record(s)" % (counted[0][:12], len(cands.get(t, [])))
            continue
        jobs.append(dict(type=t, outline_um=types[t]["outline_um"], **j))
    for x in a.extra or []:
        t, _, loc = x.partition("=")
        host, _, odb = loc.partition(":")
        jobs = [j for j in jobs if j["type"] != t]
        jobs.append(dict(type=t, outline_um=types[t]["outline_um"], host=host, odb=odb, record=None, bytes=None, archived=False))
    skipped = {t: "not in the die's signed set (unbuilt, or built and not signed: pass --extra for a routed view)"
               for t in sorted(types) if t not in recs}
    return dict(die=a.die, plan=str(a.plan), plan_sha256=hashlib.sha256(Path(a.plan).read_bytes()).hexdigest(), types=len(types),
                jobs=jobs, missing=missing, not_signed=skipped)


def worker(job, out):
    import clock_free_bays as B
    t0 = time.time()
    f, st = out / f"{job['type']}.json.gz", out / f"{job['type']}.status.json"
    rec = dict(type=job["type"], odb=job["odb"], host=job["host"], record=job.get("record"), archived=job.get("archived"))
    try:
        sha = B.sha256_file(job["odb"])
        if job.get("odb_sha256_counted") and sha != job["odb_sha256_counted"]:
            raise ValueError("database on disk %s is not the counted %s (rewritten since its record)" % (sha[:12], job["odb_sha256_counted"][:12]))
        body = int(round(float(job.get("body_um", B.BODY_W / 1000)) * 1000))      # die-cell maps: another footprint
        columns = int(job.get("columns", B.COLUMNS))
        if f.is_file() and (B.load_json(f).get("source") or {}).get("sha256") == sha and \
                B.load_json(f)["body_nm"][0] == body and B.load_json(f)["criterion"]["columns"] == columns and \
                B.load_json(f).get("tool_sha256") == B.sha256_file(B.__file__):
            d = B.load_json(f)
        else:
            d = B.map_odb(job["odb"], job["type"], f, outline_um=job["outline_um"], body_w=body, columns=columns)
        rec.update(verdict="OK", odb_sha256=sha, map_sha256=B.sha256_file(f), free_frac=d["stats"]["free_frac"],
                   obstructions=d["stats"]["obstructions"], seconds=int(time.time() - t0))
    except BaseException as e:  # noqa: BLE001  (SystemExit of the map tool is a per-type failure, recorded)
        rec.update(verdict="FAIL", why=f"{type(e).__name__}: {e}"[:600], seconds=int(time.time() - t0))
    st.write_text(json.dumps(rec) + "\n")
    print(json.dumps(rec), flush=True)
    return rec


def host_main(a):
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    jobs = [j for j in json.loads(Path(a.jobs).read_text())["jobs"] if j["host"] == a.host]
    jobs.sort(key=lambda j: -(j.get("bytes") or 0))
    with CF.ThreadPoolExecutor(max_workers=a.parallel) as ex:      # the work is in docker and numpy child time
        procs = [ex.submit(subprocess.run, [sys.executable, str(Path(__file__).resolve()), "one", "--job", json.dumps(j),
                                            "--out", str(out)]) for j in jobs]
        for p in procs:
            p.result()
    return 0


PULL = "cd {work}/maps 2>/dev/null && ls | grep -E '[.](json[.]gz|status[.]json)$' | tar c -T -"


def pull(host, work, out, runner=None):
    """copy one host's maps and status files into out (an empty host is not an error; a failed copy is)"""
    data = (runner or sh)(host, PULL.format(work=work), binary=True)
    subprocess.run(["tar", "x", "-C", str(out)], input=data, check=True)


def collect(a):
    """re-collect a `run` from its hosts (after a late or manually repeated host job) and rewrite MANIFEST.json"""
    out = Path(a.out)
    sel = json.loads((out / "jobs.json").read_text())
    for host in sorted({j["host"] for j in sel["jobs"]}):
        try:
            pull(host, f"{ROOT}/{a.work}", out)
        except (RuntimeError, subprocess.SubprocessError) as e:
            print(f"collect {host}: {e}", flush=True)
    return manifest(out, sel, {})


def run(a):
    sel = select(a)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "jobs.json").write_text(json.dumps(sel, indent=1) + "\n")
    print(f"{a.die}: {len(sel['jobs'])} databases on {sorted({j['host'] for j in sel['jobs']})}; "
          f"{len(sel['missing'])} signed types without a reachable database", flush=True)
    if a.cmd == "list":
        return 0
    work = f"{ROOT}/{a.work}"
    tools = subprocess.run(["tar", "cz", "-C", str(HERE), "clock_free_bays.py", "clock_bay_maps_die.py"], capture_output=True,
                           check=True).stdout

    def one_host(host):
        sh(host, f"mkdir -p {work}/tool {work}/maps && tar xz -C {work}/tool", tools, binary=True)
        sh(host, f"cat > {work}/jobs.json", json.dumps(sel).encode(), binary=True)
        n = sum(j["host"] == host for j in sel["jobs"])
        par = min(a.parallel, n)
        cmd = ["ot-run", "--mem", str(max(32, a.mem * par // max(1, a.parallel))), "--threads", str(2 * par),
               "--hosts", "localhost" if host == os.uname().nodename or host == a.hub else host, "--dir", work, "--",
               "python3", f"{work}/tool/clock_bay_maps_die.py", "host", "--jobs", f"{work}/jobs.json", "--host", host,
               "--out", f"{work}/maps", "--parallel", str(par)]
        with open(out / f"otrun_{host}.log", "w") as fh:
            rc = subprocess.run(cmd, stdout=fh, stderr=subprocess.STDOUT).returncode
        pull(host, work, out)
        return host, rc
    hosts = sorted({j["host"] for j in sel["jobs"]})
    with CF.ThreadPoolExecutor(max_workers=len(hosts) or 1) as ex:
        results = dict(ex.map(one_host, hosts))
    return manifest(out, sel, results)


def manifest(out, sel, results):
    maps, failed = {}, {}
    for j in sel["jobs"]:
        st = out / f"{j['type']}.status.json"
        r = json.loads(st.read_text()) if st.is_file() else dict(verdict="NOT-RUN", why=f"host job rc {results.get(j['host'])}")
        f = out / f"{j['type']}.json.gz"
        if r["verdict"] == "OK" and f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest() == r["map_sha256"]:
            maps[j["type"]] = r
        else:
            failed[j["type"]] = r
    m = dict(schema="ot_clock_bay_maps_die/1", die=sel["die"], plan=sel["plan"], plan_sha256=sel["plan_sha256"],
             types=sel["types"], maps=maps, failed=failed, missing=sel["missing"], not_signed=len(sel["not_signed"]),
             host_jobs=results)
    (out / "MANIFEST.json").write_text(json.dumps(m, indent=1) + "\n")
    print(f"MANIFEST {out / 'MANIFEST.json'}: {len(maps)} maps, {len(failed)} failed, {len(sel['missing'])} missing")
    return 0 if not failed else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("run", "list"):
        p = sub.add_parser(name)
        p.add_argument("--die", required=True, help="die name of the release cache (qwen_kvsys, qwen_compute, s81, s81_head)")
        p.add_argument("--plan", required=True)
        p.add_argument("--out", required=True)
        p.add_argument("--work", default="DIE-INTEG-1201/CLKBAY/bays", help="work dir under " + ROOT + " on every host")
        p.add_argument("--cache", default=str(STATE / "release_tree_plan_cache.json"))
        p.add_argument("--index", default=str(STATE / "agidock_archive_index.json"))
        p.add_argument("--parallel", type=int, default=4)
        p.add_argument("--mem", type=int, default=120, help="GB of one host job at --parallel databases")
        p.add_argument("--extra", nargs="*", help="TYPE=HOST:/path/6_final.odb (a built view outside the signed set)")
        p.add_argument("--only")
        p.add_argument("--tally", help="count table (default: lanes/STAGE1-TALLY.tsv)")
        p.add_argument("--hub", default="intel2", help="the fleet name ot-run calls localhost on this machine")
    c = sub.add_parser("collect", help="pull the hosts' maps again and rewrite the manifest")
    c.add_argument("--out", required=True)
    c.add_argument("--work", required=True)
    h = sub.add_parser("host")
    h.add_argument("--jobs", required=True)
    h.add_argument("--host", required=True)
    h.add_argument("--out", required=True)
    h.add_argument("--parallel", type=int, default=4)
    o = sub.add_parser("one")
    o.add_argument("--job", required=True)
    o.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "host":
        return host_main(a)
    if a.cmd == "one":
        worker(json.loads(a.job), Path(a.out))
        return 0
    if a.cmd == "collect":
        return collect(a)
    return run(a)


if __name__ == "__main__":
    sys.exit(main())
