#!/usr/bin/env python3
"""measure.py (AUTOLOOP/CORE): the failing TT setup endpoints of a kit, from the kit's OWN reports (COORD ruling 12-03:
no redundant STA step, no private CTS).  Read-only on the kit.

    measure.py --kit KIT --out OUT

Source, furthest stage first:
  route  KIT/signoff/tt/ep_tt.tsv (every endpoint + slack) + the worst path per group in signoff/tt/sta.log
  grt    KIT/postcts_paths_TT.tsv (post-CTS gate, GRT RC, propagated clocks) + postcts_paths_TT.rpt
  cts    KIT/tt_paths_cts.tsv (CTS measure, propagated clocks)
  place  KIT/place_setup_stop.json (propagated post-place frame, kits after e5a8d94b255): a number >= -42 is final.
         Endpoint list: KIT/postplace_paths_TT.tsv if present; otherwise (older ideal-clock-frame reports, or a record that
         only names the worst path) ONE read-only STA on the saved 3_place.odb with the kit's own tt_setup_repair.tcl in
         measure mode (the same frame).  Nothing is rebuilt.
Writes OUT/records.json {meta, records:[{pid,end,slack,start?,role?,data?,wire?,cell?,stages?,pts?}]}.  Exit 0 ok, 1 failure.
"""
import argparse
import glob
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
HERE = Path(__file__).resolve().parent
LIMIT = -42.0
ROW = re.compile(r"^\s*(?:[-\d.]+\s+){0,3}?(-?\d+\.\d+)\s+(-?\d+\.\d+)\s+[v^]\s+(\S+)\s+\(([^()\s]+)\)\s*$")


class MeasureError(Exception):
    pass


def clean(n):
    return n.replace("\\", "")


def nonempty(p):
    return Path(p).is_file() and Path(p).stat().st_size > 0


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def find_base(kit):
    b = sorted(glob.glob("%s/run/results/asap7/*/base" % kit))
    return Path(b[0]) if b else None


def parent_kit(kit):
    """eco copy .../<kit>/eco*/x<n> -> <kit> (None when not an eco copy)."""
    g = re.sub(r"/eco[^/]*/x[0-9]+/?$", "", str(kit))
    return Path(g) if g != str(kit).rstrip("/") else None


# ------------------------------------------------------------ report parsers
def parse_rpt(text):
    """OpenSTA report_checks (full format) -> [dict(start, end, role, slack, pts=[{pin, master, d, t}])], setup/recovery only."""
    out, cur, data = [], None, False
    for ln in text.splitlines():
        if ln.startswith("Startpoint: "):
            cur = dict(start=clean(ln.split()[1]), end="", role="setup", slack=None, pts=[], type="max")
            data = True
            continue
        if cur is None:
            continue
        s = ln.strip()
        if s.startswith("Endpoint: "):
            cur["end"] = clean(s.split()[1])
        elif s.startswith("(recovery check"):
            cur["role"] = "recovery"
        elif s.startswith("(removal check"):
            cur["role"] = "removal"
        elif s.startswith("Path Type:"):
            cur["type"] = s.split()[-1]
        elif s.endswith("data arrival time"):
            data = False
        elif re.search(r"\sslack \(", ln):
            cur["slack"] = float(s.split()[0])
            if cur["type"] == "max" and cur["pts"]:
                out.append(cur)
            cur = None
        elif data:
            m = ROW.match(ln)
            if m:
                cur["pts"].append(dict(d=float(m.group(1)), t=float(m.group(2)), pin=clean(m.group(3)), master=m.group(4)))
    for p in out:
        pts = p["pts"]
        si = p["start"]
        first = next((i for i, q in enumerate(pts) if q["pin"] == si or q["pin"].rsplit("/", 1)[0] == si), 0)
        p["pts"] = pts[first:]
        # the report names instances; the endpoint pin is the last data row, the start pin the launching output
        if p["pts"]:
            last = p["pts"][-1]["pin"]
            if last == p["end"] or last.rsplit("/", 1)[0] == p["end"]:
                p["end"] = last
            drv = next((q["pin"] for q in p["pts"][1:] if q["pin"].rsplit("/", 1)[0] == si), None)
            p["start"] = drv or p["pts"][0]["pin"]
    return out


def parse_tsv(text, limit=LIMIT):
    """tt_path_dump.tcl E rows -> (records below limit, n per path group, groups filled to n)"""
    recs, n, roles = [], 0, {}
    for ln in text.splitlines():
        if ln.startswith("#tt_path_dump"):
            m = re.search(r"\bn (\d+)", ln)
            n = int(m.group(1)) if m else 0
        elif ln.startswith("E\t"):
            f = ln.split("\t")
            if len(f) < 12:
                continue
            try:
                slack = float(f[2])
            except ValueError:
                continue
            if not slack < limit:
                continue
            role = f[11]
            g = "async" if re.search(r"recovery|removal", role) else "sync"
            roles[g] = roles.get(g, 0) + 1
            recs.append(dict(end=clean(f[1]), slack=slack, start=clean(f[10]), role=role, data=float(f[6]), wire=float(f[7]),
                             cell=float(f[8]), stages=int(f[9])))
    return recs, n, bool(n) and any(v >= n for v in roles.values())


def parse_ep(text, limit=LIMIT):
    """signoff ep_tt.tsv -> records below limit"""
    recs = []
    for ln in text.splitlines()[1:]:
        f = ln.split("\t")
        try:
            slack = float(f[1])
        except (ValueError, IndexError):
            continue
        if slack < limit:
            recs.append(dict(end=clean(f[0]), slack=slack))
    return recs


def attach_paths(records, rpaths, limit=LIMIT):
    """add report paths to their endpoint records (worst per endpoint); report paths of unlisted failing endpoints are added"""
    by = {}
    for r in records:
        by.setdefault(r["end"], r)
    for p in sorted(rpaths, key=lambda p: p["slack"]):
        if not p["slack"] < limit:
            continue
        r = by.get(p["end"])
        if r is None:
            r = by[p["end"]] = dict(end=p["end"], slack=p["slack"])
            records.append(r)
        if "pts" in r or (r.get("start") and r["start"].rsplit("/", 1)[0] != p["start"].rsplit("/", 1)[0]):
            continue
        r.update(start=p["start"], role=p["role"], pts=p["pts"])
    return records


def finish(records):
    records.sort(key=lambda r: (r["slack"], r["end"]))
    for i, r in enumerate(records):
        r["pid"] = str(i)
    return records


# ------------------------------------------------------------ sources
def read(p):
    return Path(p).read_text(errors="replace")


def db_for(kit, stage):
    base = find_base(kit)
    order = {"grt": ("5_1_grt.odb", "4_cts.odb"), "cts": ("4_cts.odb",), "place": ("3_place.odb",)}[stage]
    if base:
        for f in order:
            if nonempty(base / f):
                return base / f
    return None


def route_source(kit):
    so, ep = kit / "signoff/signoff.json", kit / "signoff/tt/ep_tt.tsv"
    if not (so.is_file() and ep.is_file()):
        return None
    inp = json.loads(so.read_text()).get("inputs", {})
    odb = Path(inp.get("odb", ""))
    if not nonempty(odb):
        base = find_base(kit)
        odb = base / "6_final.odb" if base else Path("/nonexistent")
    note = "signoff TT, SPEF, propagated"
    if not nonempty(odb):
        # the netlist pass only needs the instances: an earlier database of the same kit will do (the timing stays the sign-off's)
        base = find_base(kit)
        odb = next((base / f for f in ("5_2_route.odb", "5_1_grt.odb", "4_cts.odb") if base and nonempty(base / f)), None)
        if odb is None:
            raise MeasureError("signoff reports present but no routed / GRT / CTS database is left (%s)" % inp.get("odb"))
        note += "; netlist facts from " + odb.name
    recs = parse_ep(read(ep))
    log = kit / "signoff/tt/sta.log"
    reports = [str(ep)]
    if log.is_file():
        recs = attach_paths(recs, parse_rpt(read(log)))
        reports.append(str(log))
    return dict(stage="route", odb=odb, records=recs, reports=reports, capped=False, frame=note)


def rejected_cts_repair(kit):
    """The CTS TT setup repair dumps tt_paths_cts.tsv from the REPAIRED database and only then decides keep / restore
    (tt_setup_keep.py).  -> None when that database was kept (or no repair ran), else dict(before_wns_ps, repaired_wns_ps).
    Same rule as tt_setup_keep.py on the same two logs (tt_setup_keep.log does not label its cts / grt lines)."""
    def num(name, tag):
        try:
            m = re.findall(r"OT_TT_SETUP_REPAIR %s TT setup wns (-?[0-9.]+) tns (-?[0-9.]+)" % tag, read(kit / name))
        except OSError:
            return None
        return (float(m[-1][0]), float(m[-1][1])) if m else None
    if not (kit / "tt_setup_measure.log").is_file():
        return None
    b, a = num("tt_setup_repair.log", "before"), num("tt_setup_measure.log", "measure")
    if b and a and not (a[0] < b[0] - 0.01 or a[1] < b[1] - 0.01) and (a[0] > b[0] + 0.01 or a[1] > b[1] + 0.01):
        return None
    return dict(before_wns_ps=b[0] if b else None, repaired_wns_ps=a[0] if a else None)


def tsv_source(kit, stage):
    name = {"grt": "postcts_paths_TT.tsv", "cts": "tt_paths_cts.tsv"}[stage]
    t = kit / name
    odb = db_for(kit, stage)
    if not nonempty(t) or odb is None:
        return None
    frame = {"grt": "post-CTS gate TT, GRT RC, propagated", "cts": "CTS measure TT, propagated"}[stage]
    rej = rejected_cts_repair(kit) if stage == "cts" else None
    if rej and (rej["before_wns_ps"] is None or rej["before_wns_ps"] < LIMIT):
        # no pre-repair path dump exists: report the kept database as stale rather than classify the rejected one
        rej.update(dump=str(t), why="CTS setup repair rejected (RESTORE): the path dump is of a database the kit did not keep")
        return dict(stage=stage, odb=odb, records=[], reports=[], capped=False, frame=frame, stale_paths=rej)
    recs, _n, capped = parse_tsv(read(t))
    reports = [str(t)]
    rpt = kit / "postcts_paths_TT.rpt"
    if stage == "grt" and rpt.is_file():
        recs = attach_paths(recs, parse_rpt(read(rpt)))
        reports.append(str(rpt))
    return dict(stage=stage, odb=odb, records=recs, reports=reports, capped=capped, frame=frame)


def images(kit, forced=""):
    out = [forced] if forced else []
    for f in ("orfs_image.json", "orfs_image"):
        p = Path(kit) / f
        if p.is_file():
            out += re.findall(r"[\w./-]*orfs[\w./-]*:[\w.-]+", p.read_text(errors="replace"))
    out += ["openroad/orfs:asap7lock", "opentallas/orfs:asap7lock-grtoff", "openroad/orfs:asap7lock-ot5"]
    return list(dict.fromkeys(out))


def image_ok(img):
    return subprocess.run(["docker", "image", "inspect", img], capture_output=True).returncode == 0


def docker_cmd(img, mounts, env, argv, label="autoloop"):
    cmd = ["docker", "run", "--rm", "--user", "%d:%d" % (os.getuid(), os.getgid()), "--label", "org.opentallas.stage=" + label]
    for src, dst, mode in mounts:
        cmd += ["-v", "%s:%s:%s" % (src, dst, mode)]
    for k, v in env.items():
        cmd += ["-e", "%s=%s" % (k, v)]
    return cmd + [img, OPENROAD, "-no_init"] + argv


def run_log(cmd, log):
    with open(log, "w") as f:
        return subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL).returncode


def retime_script(kit, repo=None):
    """-> (script path in the container, extra mounts): the kit's own tt_setup_repair.tcl when it has the post-place
    measure with a path dump, else (older kits) the current one shipped with this tool in die_plan/."""
    def able(p):
        t = p.read_text(errors="replace") if p.is_file() else ""
        return "OT_POSTPLACE_WORST" in t and "OT_TT_PATH_DUMP" in t
    if able(kit / "tt_setup_repair.tcl"):
        return "/work/tt_setup_repair.tcl", []
    for d in [Path(repo)] if repo else [HERE / "die_plan", HERE.parent / "die_plan"]:
        if able(d / "tt_setup_repair.tcl") and (d / "tt_path_dump.tcl").is_file():
            return "/aldp/tt_setup_repair.tcl", [(d, "/aldp", "ro")]
    raise MeasureError("no tt_setup_repair.tcl with a post-place measure and path dump; cannot re-time read-only")


def retime_place(kit, out, odb, n=40000):
    """read-only TT STA of the saved placed DB with tt_setup_repair.tcl in measure mode (the kit's post-place frame)."""
    script, extra = retime_script(kit)
    mounts = [(kit, "/work", "ro"), (out, "/out", "rw")] + extra
    env = {"OT_TT_SETUP_MEASURE": "1", "OT_POSTPLACE_WORST": "1", "ODB": "/work/" + str(odb.relative_to(kit)),
           "OT_TT_PATH_DUMP": "/out/postplace_paths_TT.tsv", "OT_TT_PATH_N": str(n), "OT_TT_PATH_REPORT": "/out/postplace_paths_TT.rpt"}
    if (kit / "nomcap").is_dir():
        env["OT_NOMCAP_DIR"] = "/work/nomcap"
    try:
        for k, v in json.loads((kit / "kit_effective_env.json").read_text()).items():
            env.setdefault(k, str(v))
    except (OSError, ValueError, AttributeError):
        pass
    for img in images(kit):
        if not image_ok(img):
            continue
        for stale in ("postplace_paths_TT.tsv", "postplace_paths_TT.rpt"):
            (out / stale).unlink(missing_ok=True)
        cmd = docker_cmd(img, mounts, env, ["-exit", script], "autoloop-retime")
        rc = run_log(cmd, out / "retime.log")
        if nonempty(out / "postplace_paths_TT.tsv"):
            return img, rc, " ".join(map(shlex.quote, cmd))
    raise MeasureError("read-only post-place re-time with %s failed, see %s" % (script, out / "retime.log"))


def place_record(kit):
    try:
        r = json.loads((kit / "place_setup_stop.json").read_text())
        return r if isinstance(r.get("wns"), (int, float)) else None
    except (OSError, ValueError):
        return None


def place_source(kit, out, retime=retime_place):
    odb = db_for(kit, "place")
    rec = place_record(kit)
    if rec is not None and rec["wns"] >= LIMIT and (rec.get("recovery_wns") is None or rec["recovery_wns"] >= LIMIT):
        return dict(stage="place", odb=odb or Path(""), records=[], reports=[str(kit / "place_setup_stop.json")], capped=False,
                    frame="post-place, propagated record", place_wns=rec["wns"])
    if odb is None:
        return None
    tsv, rpt, extra = kit / "postplace_paths_TT.tsv", kit / "postplace_paths_TT.rpt", {}
    if not nonempty(tsv):
        img, rc, cmd = retime(kit, out, odb)
        tsv, rpt = out / "postplace_paths_TT.tsv", out / "postplace_paths_TT.rpt"
        extra = dict(retimed=True, retime_image=img, retime_cmd=cmd)
    recs, _n, capped = parse_tsv(read(tsv))
    if Path(rpt).is_file():
        recs = attach_paths(recs, parse_rpt(read(rpt)))
    return dict(stage="place", odb=odb, records=recs, reports=[str(tsv)], capped=capped,
                frame="post-place TT, port-direct macro clocks propagated (kit measure frame)",
                place_wns=rec["wns"] if rec else None, **extra)


def collect(kit, out, stage="auto"):
    kit, out = Path(kit).resolve(), Path(out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    cands = [kit] + ([parent_kit(kit)] if parent_kit(kit) else [])
    for st in ("route", "grt", "cts", "place"):
        if stage not in ("auto", st):
            continue
        for k in cands:
            if st == "route":
                s = route_source(k)
            elif st == "place":
                s = place_source(k, out)
            else:
                s = tsv_source(k, st)
            if s is None:
                continue
            odb = s.pop("odb")
            records = finish(s.pop("records"))
            rep = next((p for p in s.get("reports", []) if nonempty(p)), None)
            meta = dict(s, kit=str(k), odb=str(odb), odb_sha=sha_file(odb) if nonempty(odb) else "", report_sha=sha_file(rep) if rep else "")
            doc = dict(meta=meta, records=records)
            (out / "records.json").write_text(json.dumps(doc) + "\n")
            return doc
    raise MeasureError("no failing-path report or placed database under %s" % kit)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--kit", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--stage", default="auto", choices=["auto", "route", "grt", "cts", "place"])
    a = ap.parse_args(argv)
    try:
        d = collect(a.kit, a.out, a.stage)
    except MeasureError as e:
        print("MEASURE FAIL %s" % e)
        return 1
    r = d["records"]
    print("MEASURE OK stage=%s endpoints=%d wns=%s reports=%s" % (d["meta"]["stage"], len(r), r[0]["slack"] if r else "-", d["meta"]["reports"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
