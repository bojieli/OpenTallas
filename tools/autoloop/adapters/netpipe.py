#!/usr/bin/env python3
"""AUTOLOOP adapter of NETPIPE, the generic netlist-level register inserter (any die; no generator knob, no RTL edit).

  netpipe.py probe --type T                      -> JSON support table
  netpipe.py apply --request R --out DIR         -> DIR/cut_response.json (+ cut_request.json); exit 0, 3 when any REFUSED
  netpipe.py rebuild --apply DIR [--dry]         the response's rebuild.spec, run on the hub from the driver tree root

The insertion happens in the kit flow (tools/netpipe/netpipe_kit.py): rebuild = a PRIVATE copy of the failing kit on its host,
opted in with OT_NETPIPE=1 and NP_REQUEST, run with goal route = sign-off.  ONE insertion per kit (the driver is the only iterator;
for a CTS / GRT / route request the failing stage DB is the tool's report); the kit stops before detailed route until hub lanes/GEOM-REVIEW.md has a verdict naming the placed DB (netpipe_odb=<sha>, written by an
independent reviewer, never by this tool); rebuild then says HOLD: WAIT-VISUAL, and runs the same kit again once the verdict is in.
Nothing here claims equivalence: EQUIVALENCE_PENDING.json in the kit.
Lag in the response is the ASK (x_predicted); the built lag is KIT/netpipe_lag.json.  Stdlib only; idempotent.
"""
import argparse
import hashlib
import json
import os
import shlex
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(HERE)), "netpipe"))
import cutreq as C  # noqa: E402
import netpipe_kit as NK  # noqa: E402

TREE = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
KITS = os.environ.get("NETPIPE_KITS", "/srv/opentallas-scratch2/claude/NETPIPE/kits")
OTRUN = os.path.expanduser("~/.local/bin/ot-run")
CUTS = ("FF", "PORT", "RESEAT")
REPORT_DB = {"cts": "4_cts.odb", "grt": "5_1_grt.odb", "route": "5_route.odb"}
MIN_FREE_GB = 150
Q = shlex.quote


def answer(q):
    """one request -> one result"""
    fam, cons = q["family"], q["construct"]
    if fam not in CUTS:
        why = {"LOOP": "a net inside a register loop is never cut", "MACRO": "a single macro / core access arc is never cut",
               "RESET": "reset synchroniser internals are never registered"}[fam]
        return {"id": q["id"], "status": "REFUSED", "reason": "NOT-MY-FAMILY: NETPIPE: " + why}
    if cons != "stage":
        return {"id": q["id"], "status": "REFUSED", "reason": "NO-GENERATOR-KNOB: NETPIPE inserts register stages only, not " + cons}
    stages, b = q["ask"]["stages"], q["bundle"]
    return {"id": q["id"], "status": "APPLIED", "reason": "stages inserted on the placed netlist by the kit step; count measured there",
            "generator": {"tool": "tools/netpipe/netpipe_kit_hook.sh", "args": ["enable", "--mode", "post"]},
            "cut": {"bundles": [{"name": b["name"], "bits": b["bits"]}], "instances": "all instances of the type"},
            "lag": [{"scope": b["name"], "delta_cycles": stages, "rate": 1, "access_cycles": 1, "x_predicted": True}],
            "price": {"tok_s_pct": 0.0, "basis": "NOT-COMPUTED"},
            "x_action": "stage",
            "x_equivalence": {"status": "PENDING", "missing_consumers": ["die lag consumer of KIT/netpipe_lag.json"]}}


def response(req, apply_dir_rel):
    results = [answer(q) for q in req["requests"]]
    changed = any(r["status"] == "APPLIED" for r in results)
    return {"schema": C.RESPONSE_SCHEMA, "die": req["die"], "type": req["type"], "iter": req["iter"], "request_sha": C.request_sha(req),
            "results": results, "outputs": [], "new_plan": req["plan"], "exact": {},
            "rebuild": {"types": [req["type"]], "spec": "python3 tools/autoloop/adapters/netpipe.py rebuild --apply " + Q(apply_dir_rel)}
            if changed else {},
            "x_netpipe": {"lag": "measured only after the build: KIT/netpipe_lag.json", "equivalence": "PENDING"}}


def cmd_probe(a):
    no = "NO: never cut"
    stage = "YES: register stages on the placed netlist (post-place, before CTS)"
    print(json.dumps({"type": a.type, "adapter": "netpipe", "support": {
        "FF": stage, "PORT": stage + "; die lag consumer PENDING", "RESEAT": stage, "LOOP": no, "MACRO": no, "RESET": no}}, indent=1))
    return 0


def cmd_apply(a):
    req = C.load_request(a.request)
    os.makedirs(a.out, exist_ok=True)
    resp = response(req, os.path.relpath(os.path.abspath(a.out), TREE))
    C.write_json(req, os.path.join(a.out, "cut_request.json"))
    C.write_json(resp, os.path.join(a.out, "cut_response.json"))
    bad = sum(r["status"] == "REFUSED" for r in resp["results"])
    print("netpipe adapter: %d request(s), %d refused" % (len(resp["results"]), bad))
    return 3 if bad else 0


# ------------------------------------------------------------------------------------------------ rebuild
def plan_rebuild(req, mem=32, threads=8, disk=40, kits=KITS):
    """pure: names and commands of the rebuild"""
    host, kit = req["kit"]["host"], req["kit"]["dir"].rstrip("/")
    tag = "%s_np_%s" % (req["type"], C.request_sha(req)[:8])
    root = "%s/%s" % (kits, tag)
    new = "%s/%s" % (root, os.path.basename(kit))
    unit = "netpipe-%s" % tag.replace("_", "-")
    prepare = " && ".join([
        "set -e",
        "test -f %s/config.mk" % Q(kit), "test -f %s/../run_kit.sh || test -f %s/../run_kit.orig.sh" % (Q(kit), Q(kit)),
        "mkdir -p %s" % Q(kits),
        "{ [ $(df -BG --output=avail %s | tail -1 | tr -dc 0-9) -ge %d ] || { echo 'NO-HOST: kit host below the disk floor'; exit 3; }; }" % (Q(kits), MIN_FREE_GB),
        "mkdir -p %s/tool" % Q(root)])
    # the copy's earlier verdicts and post-place stages move aside (kept); a placed DB is reused: stage resume from CTS.  A
    # request from CTS or later keeps that stage's DB as the tool's report; the earlier cuts' state stays in netpipe/np.
    stage, report = req["kit"].get("stage", "place"), ""
    if stage in REPORT_DB:
        name = os.path.basename(req["kit"].get("db") or "") or REPORT_DB[stage]
        report = " --report netpipe/prior/%s" % Q(name)
    finish = "\n".join([
        "set -e",
        "[ -f %(r)s/ready ] && exit 0" % {"r": Q(root)},
        # a copy an earlier call left half prepared is set aside, never reused
        "[ ! -e %s ] || mv %s %s.old.$$" % (Q(new), Q(new), Q(new)),
        "cp -a --reflink=auto %s %s" % (Q(kit), Q(new)),
        "if [ -f %s/../run_kit.orig.sh ]; then cp %s/../run_kit.orig.sh %s/run_kit.orig.sh; else cp %s/../run_kit.sh %s/run_kit.orig.sh; fi"
        % (Q(kit), Q(kit), Q(root), Q(kit), Q(root)),
        "cd %s" % Q(new),
        "[ ! -d netpipe/prior ] || mv netpipe/prior netpipe/prior.$$",
        "mkdir -p netpipe/prior",
        "rm -f netpipe/report_done netpipe/post_nogain WAIT-VISUAL-NETPIPE",
        "for f in FAIL_* PROBE* signoff signoff_* place_setup_stop.json netpipe_iters.tsv resume.json "
        "run/results/asap7/*/base/[456]_*; do [ ! -e \"$f\" ] || mv \"$f\" netpipe/prior/; done",
        "if ls run/results/asap7/*/base/3_place.odb >/dev/null 2>&1; then printf "
        "'{\"start\":\"cts\",\"reused_steps\":[\"synth\",\"floorplan\",\"place\"],\"source\":{\"host\":\"%s\",\"kit\":\"%s\"}}\\n' > resume.json; fi"
        % (host, kit),
        "%s/tool/netpipe/netpipe_kit_hook.sh enable %s %s/run_kit.orig.sh --mode post --prior-fail --request %s/cut_request.json "
        "--iter %d%s" % (Q(root), Q(new), Q(root), Q(root), req.get("iter", 0), report),
        "touch %s/ready" % Q(root)])

    def launch(goal):
        return ["systemd-run", "--user", "--collect", "--unit", "%s-%s" % (unit, goal), OTRUN, "--mem", str(mem), "--threads", str(threads),
                "--disk", str(disk), "--hosts", host, "--dir", root, "--no-spill", "--", "bash", new + "/run_kit_netpipe.sh", new, goal,
                str(mem), str(threads)]
    return {"host": host, "kit": kit, "root": root, "new": new, "unit": unit, "prepare": prepare, "finish": finish, "launch": launch}


class Remote:
    def run(self, argv, **kw):
        return subprocess.run(argv, capture_output=True, text=True, timeout=kw.pop("timeout", 3600), **kw)

    def ssh(self, host, script):
        return self.run(["ssh", "-o", "ControlPath=none", host, "bash -s"], input=script)

    def verdict(self, sha):
        return NK.review_verdict(sha)

    def post(self, line):
        path = os.path.join(os.environ.get("OT_COORD", os.path.expanduser("~/coord")), "lanes", "posts", "DIECOMP.md")
        if os.path.isfile(path):
            with open(path, "a") as f:
                f.write("- %s PST %s\n" % (time.strftime("%Y-%m-%d %H:%M"), line))


def refuse(msg):
    print(msg)
    return 3


def rebuild(req, world, tree=TREE, dry=False):
    p = plan_rebuild(req)
    host, root, new = p["host"], p["root"], p["new"]
    if dry:
        print(p["prepare"], p["finish"], " ".join(map(Q, p["launch"]("route"))), sep="\n")
        return 0

    def has(path):
        return world.ssh(host, "test -e %s" % Q(path)).returncode == 0

    def launch():
        r = world.run(p["launch"]("route"))
        if r.returncode:
            return refuse("TOOL-ERROR: launch failed: " + r.stderr.strip()[-200:])
        world.ssh(host, "touch %s/launched" % Q(root))
        return refuse("LIVE-JOB: netpipe kit launched on %s:%s" % (host, new))
    if _fd_host(p["unit"] + "-route") or world.run(["systemctl", "--user", "is-active", "--quiet", p["unit"] + "-route"]).returncode == 0:
        return refuse("LIVE-JOB: %s-route is running" % p["unit"])
    if not has(root + "/launched"):
        r = world.ssh(host, p["prepare"])
        if r.returncode:
            return refuse((r.stdout.strip().splitlines() or ["TOOL-ERROR: prepare failed on " + host])[-1])
        files = os.path.join(tree, "tools")
        r = world.run(["bash", "-c", "set -o pipefail; cd %s && tar --exclude=__pycache__ -cf - netpipe die_plan/autoclose* die_plan/tt_setup_repair.tcl "
                       "die_plan/tt_path_dump.tcl die_plan/loop_strip.tcl die_plan/postplace_setup_stop.py | ssh -o ControlPath=none %s %s"
                       % (Q(files), Q(host), Q("tar -C %s -xf -" % Q(root + "/tool")))])
        if r.returncode:
            return refuse("TOOL-ERROR: copying the tool to %s failed" % host)
        r = world.ssh(host, "cat > %s/cut_request.json <<'NPREQ'\n%s\nNPREQ\n%s" % (Q(root), json.dumps(req), p["finish"]))
        if r.returncode:
            return refuse("TOOL-ERROR: private kit copy / enable failed: " + (r.stderr.strip().splitlines() or ["?"])[-1])
        world.post("PENDING-LIST [NETPIPE -> DIECOMP] %s %s: equivalence PENDING, die lag consumer missing; kit %s:%s (netpipe_lag.json, "
                   "EQUIVALENCE_PENDING.json)" % (req["die"], req["type"], host, new))
        return launch()
    r = world.ssh(host, "cat %s/WAIT-VISUAL-NETPIPE" % Q(new))
    if r.returncode == 0:                                # CTS / GRT done, the changed placed DB has no verdict yet
        sha = next((ln.split("=", 1)[1] for ln in r.stdout.splitlines() if ln.startswith("netpipe_odb=")), "?")
        verdict = world.verdict(sha)
        if verdict in NK.VISUAL_ACCEPT:
            return launch()
        if verdict:
            return refuse("VISUAL-%s: the netpiped placement was rejected (netpipe_odb=%s)" % (verdict, sha))
        return refuse("HOLD: WAIT-VISUAL: independent rendered review of %s:%s, GEOM VERDICT with netpipe_odb=%s (see its WAIT-VISUAL-NETPIPE)"
                      % (host, new, sha))
    print("AUTOLOOP_KIT %s %s" % (host, new))
    print("AUTOLOOP_UNIT %s-route" % p["unit"])
    return 0


def main(argv=None, world=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("probe"); p.add_argument("--type", required=True); p.add_argument("--plan")
    q = sub.add_parser("apply"); q.add_argument("--request", required=True); q.add_argument("--out", required=True)
    r = sub.add_parser("rebuild"); r.add_argument("--apply", required=True); r.add_argument("--dry", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "probe":
        return cmd_probe(a)
    if a.cmd == "apply":
        return cmd_apply(a)
    req = C.load_request(os.path.join(a.apply, "cut_request.json"))
    return rebuild(req, world or Remote(), dry=a.dry)


if __name__ == "__main__":
    sys.exit(main())


def _fd_host(unit):
    """COORD-MOVE 12-06: the host a unit still runs on when the hub moved away from it (tools/autopilot/foreign_drivers.py), else None"""
    import os as _os
    import sys as _sys
    _p = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "autopilot")
    if _p not in _sys.path:
        _sys.path.insert(0, _p)
    import foreign_drivers as _FD
    return _FD.unit_host(unit)
