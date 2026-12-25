#!/usr/bin/env python3
"""AUTOLOOP adopt: close the loop of a PASSED type on the EXISTING chains, no new gate.

Count: the rebuild is a normal private kit (`kit_wave.py private-spec DIE TYPE --lane AUTOLOOP --goal route`, which copies the
wave env, seals the private tree, then `kit_wave.py run-item SPEC`): its sign-off hook spools to auto_export and the hourly count
takes it.  Nothing here is needed for that.
Plan: this tool turns the pass into an ordinary plan row: a bundle (generator outputs + lag entries + the private plan's delta
against the wave plan it was cut from) is gated by tools/die_plan/row_gate.py on the die's CURRENT tree and, when READY, lands in
the AUTOLOOP row ledger with a ROW-READY post to the die's publisher lane (row_compose / publish_apply as for every row).  A die
whose kit RTL is not strict-bind (no as-built for row_gate) gets the row posted ungated.

Inputs come from the driver's state file (<state_root>/<die>/<type>/autoloop_state.json): optional x_adopt {"private_spec": SPEC.json on the hub,
"responses": [cut_response.json paths, in iteration order]}.  Fallbacks: the newest autopilot/private_specs/AUTOLOOP
spec of the type, every cut_response.json under the kit directory.

  adopt.py rebuild-argv DIE TYPE --tree T --plan P [--bind-out B] [--host H] --out DIR     the two commands of a counting rebuild
  adopt.py check-kit SPEC.json                      what a private spec still lacks to count (report only)
  adopt.py bundle --spec S --response R ... --out DIR        build a bundle from local files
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
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cutreq  # noqa: E402
import ledger as L  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fleet"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "autopilot"))
import ot_hub as HUBID  # noqa: E402   COORD-MOVE 12-06: hub identity from one place (intel2 is a remote build host when the hub is elsewhere)
import foreign_drivers as FD  # noqa: E402   COORD-MOVE 12-06: units that still run on the old hub count as alive

GATE_ROOT = "/srv/opentallas-scratch2/claude/AUTOLOOP/adopt"


def check_kit(spec):
    """-> [what a private rebuild spec lacks to count and be adopted]"""
    p = []
    priv = spec.get("private") or {}
    if spec.get("goal") not in ("route", "finish", "auto"):
        p.append("goal %r is not a sign-off goal (private-spec --goal route)" % spec.get("goal"))
    if priv.get("lane") != L.OWNER:
        p.append("private.lane %r, not AUTOLOOP (private-spec --lane AUTOLOOP: ownership of the kit path)" % priv.get("lane"))
    if not priv.get("wave_env"):
        p.append("no wave env copy (spec not written by kit_wave.py private-spec)")
    if priv.get("wave_src") and spec.get("src") != priv.get("wave_src") and spec.get("src_manifest") not in ("seal", "require"):
        p.append("private tree without a sealed source manifest (--src-manifest seal): the sign-off never counts")
    if spec.get("probe_only"):
        p.append("probe-only spec: never a sign-off")
    if (spec.get("gen_env") or {}).get("OT_PROBE_THROUGH"):
        p.append("OT_PROBE_THROUGH set: estimate mode, never a sign-off")
    return p


def rebuild_argv(rt, die, type_id, tree, plan, out, bind_out=None, host=None):
    kw = os.path.join(rt, "tools/autopilot/kit_wave.py")
    a = ["python3", kw, "private-spec", L.LONG.get(die, die), type_id, "--lane", L.OWNER, "--goal", "route", "--tree", tree, "--plan", plan,
         "--src-manifest", "seal", "--out", out]
    if bind_out:
        a += ["--bind-out", bind_out]
    if host:
        a += ["--host", host]
    return [a, ["python3", kw, "run-item", os.path.join(out, "spec.json")]]


def merge_outputs(responses):
    """iteration-ordered cut_responses -> (files [{path, sha_before first, sha_after last}], lag entries without request docs, types)"""
    files, order, types = {}, [], set()
    for r in responses:
        for o in r.get("outputs") or []:
            if o["path"] not in files:
                files[o["path"]] = dict(path=o["path"], sha_before=o["sha_before"], sha_after=o["sha_after"])
                order.append(o["path"])
            files[o["path"]]["sha_after"] = o["sha_after"]
        types |= set((r.get("rebuild") or {}).get("types") or [])
    lag = {"schema": cutreq.LAG_SCHEMA, "die": responses[0]["die"], "plan": "", "entries": []}
    for r in responses:
        req = {"type": r["type"], "iter": r["iter"]}
        lag, _ = cutreq.merge_lag(lag, cutreq.response_lag_entries(req, r))
    return [files[p] for p in order], lag["entries"], sorted(types | {responses[0]["type"]})


def relpath(p, tree):
    if not os.path.isabs(p):
        return os.path.normpath(p)
    t = tree.rstrip("/") + "/"
    if p.startswith(t):
        return os.path.normpath(p[len(t):])
    i = p.find("/physical/die_plan/")
    if i >= 0:
        return p[i + 1:]
    raise ValueError("output %s is outside the private tree %s" % (p, tree))


def build_bundle(spec, responses, out, fetch):
    """fetch(path) -> bytes of a file on the spec's host.  -> manifest (written to out/manifest.json)"""
    if not responses:
        raise ValueError("no cut_response")
    for r in responses:
        cutreq.validate(r, cutreq.RESPONSE_SCHEMA)
    files, lag, types = merge_outputs(responses)
    tree = spec["src"]
    for f in files:
        full = f["path"] if os.path.isabs(f["path"]) else os.path.join(tree, f["path"])
        f["path"] = relpath(f["path"], tree)
        data = fetch(full)
        h = hashlib.sha256(data).hexdigest()
        if not h.startswith(f["sha_after"]):
            raise ValueError("%s: private tree holds %s, response says %s" % (full, h[:12], f["sha_after"][:12]))
        dst = os.path.join(out, "files", f["path"])
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, "wb") as fh:
            fh.write(data)
    priv = spec.get("private") or {}
    base, new = priv.get("wave_plan"), spec.get("plan")
    plan_delta = bool(base and new and base != new)
    if plan_delta:
        for name, p in (("rowbase.json", base), ("rowplan.json", new)):
            os.makedirs(out, exist_ok=True)
            with open(os.path.join(out, name), "wb") as fh:
                fh.write(fetch(p))
    man = {"schema": "autoloop.adopt.v1", "die": responses[0]["die"], "type": responses[0]["type"], "files": files, "lag_entries": lag,
           "types": types, "plan_delta": plan_delta, "private_tree": tree, "private_plan": new, "wave_plan": base,
           "generator": [q["generator"] for r in responses for q in r["results"] if q.get("generator")],
           "price": [q["price"] for r in responses for q in r["results"] if q.get("price")]}
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "manifest.json"), "w") as f:
        json.dump(man, f, indent=1, sort_keys=True)
    return man


def die_inputs(die_cfg):
    """-> (src tree, plan rel, as-built rel) of the die's current wave config, or None when row_gate has no as-built"""
    src, plan = str(die_cfg.get("src") or "").rstrip("/"), str(die_cfg.get("plan") or "")
    ab = str((die_cfg.get("kit_rtl") or {}).get("asbuilt") or "")
    if not (src and plan.startswith(src + "/") and ab.startswith(src + "/")):
        return None
    return src, plan[len(src) + 1:], ab[len(src) + 1:]


def gate_argv(rt, die_long, inputs, man, bundle, ledger):
    src, plan, ab = inputs
    rows = ["--row", "script:%s::{in} {out} {report} %s" % (os.path.join(rt, "tools/autoloop/row_autoloop.py"), bundle)]
    if man["plan_delta"]:
        rows += ["--row", "merge:%s:%s" % (os.path.join(bundle, "rowbase.json"), os.path.join(bundle, "rowplan.json"))]
    return ["python3", "-I", os.path.join(rt, "tools/die_plan/row_gate.py"), "gate", "--die", die_long, "--src", src, "--base", plan,
            "--asbuilt", ab, *rows, "--types", ",".join(man["types"]), "--lane", L.OWNER, "--row-id", "AUTOLOOP-" + man["type"],
            "--out", os.path.join(bundle, "gate"), "--ledger", ledger]


def publisher(coord, die):
    """the die's live publisher (else integrator) lane, else COORD"""
    try:
        rows = [ln.split("\t") for ln in open(os.path.join(coord, "lanes/LIVE-LANES.tsv")).read().splitlines()[1:]]
    except OSError:
        rows = []
    mine = [r for r in rows if len(r) > 5 and r[1] == die and r[5].startswith("live")]
    for tag in ("PUB", "INT"):
        hit = sorted((r for r in mine if tag in r[0]), key=lambda r: r[4])
        if hit:
            return hit[-1][0]
    return "COORD"


# ------------------------------------------------------------------ hub side
def sh_host(host, cmd, data=None, timeout=600):
    argv = ["bash", "-c", cmd] if (not host or HUBID.is_local(host)) else ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", host, cmd]
    return subprocess.run(argv, input=data, capture_output=True, timeout=timeout)


def fetcher(host):
    def fetch(p):
        if os.path.isfile(p) and (not host or HUBID.is_local(host)):
            with open(p, "rb") as f:
                return f.read()
        r = sh_host(host, "cat " + shlex.quote(p))
        if r.returncode:
            raise ValueError("cannot read %s:%s" % (host, p))
        return r.stdout
    return fetch


def find_spec(coord, die, type_id):
    got = []
    for p in glob.glob(os.path.join(coord, "autopilot/private_specs", L.OWNER, "*", "spec.json")):
        try:
            s = json.load(open(p))
        except (OSError, ValueError):
            continue
        if s.get("item") == type_id and L.short_die(s.get("die")) == die:
            got.append((os.path.getmtime(p), p))
    return max(got)[1] if got else ""


def post(coord, text):
    subprocess.run(["bash", os.path.join(coord, "bin/post.sh"), L.OWNER, text], capture_output=True, timeout=300)


def from_ledger(coord, cfg, r, state, state_path, run=sh_host, now=None):
    """one step of the adoption of ledger row r (PASS) -> (adopted, note); called again each tick until adopted"""
    die, t = r["die"], r["type"]
    rec_path = os.path.join(coord, "autopilot/autoloop/adopt", "%s__%s.json" % (die, t))
    try:
        rec = json.load(open(rec_path))
    except (OSError, ValueError):
        rec = None
    if rec and rec.get("unit_of") == r.get("unit"):
        res = run(rec["host"], "cat " + shlex.quote(rec["bundle"] + "/gate/ROW-READY.json"))
        if res.returncode:
            alive = "active" if FD.unit_host(rec["gate_unit"]) else \
                subprocess.run(["systemctl", "--user", "is-active", rec["gate_unit"] + ".service"], capture_output=True, text=True).stdout.strip()
            return False, ("row gate running (%s)" % rec["gate_unit"]) if alive in ("active", "activating") else \
                "row gate %s ended without ROW-READY.json (log %s)" % (rec["gate_unit"], rec["log"])
        rr = json.loads(res.stdout)
        if rr.get("verdict") != "READY":
            return False, "row gate NOT READY: %s (%s:%s/gate)" % (str(rr.get("reason") or rr.get("why") or "")[:200], rec["host"], rec["bundle"])
        lane = publisher(coord, die)
        post(coord, "ROW-READY [AUTOLOOP -> %s, COORD] %s %s: loop pass adopted as a plan row, gate READY %s:%s/gate/ROW-READY.json "
                    "(ledger %s). Compose it at the next cut (row_compose / publish_apply as for any row)." % (
                        lane, die, t, rec["host"], rec["bundle"], rec["ledger"]))
        return True, "ROW-READY %s:%s/gate -> %s" % (rec["host"], rec["bundle"], lane)
    ad = (state or {}).get("x_adopt") or {}
    spec_path = ad.get("private_spec") or find_spec(coord, die, t)
    if not spec_path:
        return False, "adopt: no private spec of the passed rebuild (state adopt.private_spec)"
    try:
        spec = json.loads(fetcher("" if os.path.isfile(spec_path) else r["host"])(spec_path))
        host = spec.get("gen_host") or r["host"]
        paths = ad.get("responses")
        if not paths and state_path:
            paths = sorted(glob.glob(os.path.join(os.path.dirname(state_path), "**", "cut_response.json"), recursive=True), key=os.path.getmtime)
        if not paths:
            res = run(r["host"], "find %s -maxdepth 4 -name cut_response.json | sort -V" % shlex.quote(r["kit"]))
            paths = res.stdout.decode().split()
        responses = [json.loads(fetcher("" if os.path.isfile(p) else r["host"])(p)) for p in paths]
        stamp = time.strftime("%m%d%H%M%S", time.localtime(now))
        local = os.path.join(coord, "autopilot/autoloop/adopt", "%s__%s" % (die, t), stamp)
        man = build_bundle(spec, responses, local, fetcher(host))
        die_long = L.LONG.get(die, die)
        dcfg = json.load(open(os.path.join(coord, "autopilot/kit_wave.json")))["dies"][die_long]
        inputs = die_inputs(dcfg)
        ghost = dcfg.get("gen_host") or host
        bundle = os.path.join(GATE_ROOT, die_long, t, stamp)
        tar = subprocess.run(["tar", "-C", local, "-cf", "-", "."], capture_output=True, check=True).stdout
        res = run(ghost, "mkdir -p %s && tar -C %s -xf -" % (shlex.quote(bundle), shlex.quote(bundle)), tar)
        if res.returncode:
            return False, "adopt: bundle copy to %s failed" % ghost
    except (ValueError, KeyError, OSError, subprocess.SubprocessError) as e:
        return False, "adopt: %s" % str(e)[:300]
    lack = check_kit(spec)
    if inputs is None:
        lane = publisher(coord, die)
        post(coord, "ROW [AUTOLOOP -> %s, COORD] %s %s: loop pass; this die has no strict-bind as-built for row_gate, so the row is NOT "
                    "gated: bundle %s:%s (row script tools/autoloop/row_autoloop.py + merge rowbase/rowplan)%s" % (
                        lane, die, t, ghost, bundle, ("; count note: " + "; ".join(lack)) if lack else ""))
        return True, "row posted ungated %s:%s -> %s" % (ghost, bundle, lane)
    ledger = os.path.join(GATE_ROOT, "ledger", die_long)
    argv = gate_argv(cfg["rt"], die_long, inputs, man, bundle, ledger)
    unit = "algate-%s-%s-%s" % (die.lower(), hashlib.sha1(t.encode()).hexdigest()[:8], stamp)
    log = os.path.expanduser("~/.local/state/autoloop/logs/%s.log" % unit)
    os.makedirs(os.path.dirname(log), exist_ok=True)
    remote = "mkdir -p %s && OT_LANE=AUTOLOOP %s" % (shlex.quote(ledger), shlex.join(argv))
    ssh = ["bash", "-c", remote] if HUBID.is_local(ghost) else ["ssh", "-o", "BatchMode=yes", "-o", "ServerAliveInterval=60", ghost, remote]
    p = subprocess.run(["systemd-run", "--user", "--unit", unit, "--collect", "--quiet", "--setenv=PATH=%s" % os.environ.get("PATH", ""),
                        "bash", "-c", "exec >> %s 2>&1; %s; echo AL_RC=$?" % (shlex.quote(log), shlex.join(ssh))], capture_output=True, text=True)
    if p.returncode:
        return False, "adopt: gate unit not started: %s" % p.stderr[-200:]
    os.makedirs(os.path.dirname(rec_path), exist_ok=True)
    with open(rec_path, "w") as f:
        json.dump({"unit_of": r.get("unit"), "host": ghost, "bundle": bundle, "gate_unit": unit, "log": log, "ledger": ledger, "count_notes": lack}, f)
    return False, "row gate running (%s)%s" % (unit, ("; count note: " + "; ".join(lack)) if lack else "")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("rebuild-argv")
    r.add_argument("die")
    r.add_argument("type")
    for f in ("--tree", "--plan", "--out"):
        r.add_argument(f, required=True)
    r.add_argument("--bind-out")
    r.add_argument("--host")
    r.add_argument("--rt", default="/srv/opentallas-scratch2/claude/rt/current")
    c = sub.add_parser("check-kit")
    c.add_argument("spec")
    b = sub.add_parser("bundle")
    b.add_argument("--spec", required=True)
    b.add_argument("--response", action="append", required=True)
    b.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "rebuild-argv":
        for line in rebuild_argv(a.rt, a.die, a.type, a.tree, a.plan, a.out, a.bind_out, a.host):
            print(shlex.join(line))
        return 0
    if a.cmd == "check-kit":
        lack = check_kit(json.load(open(a.spec)))
        print("\n".join(lack) or "counts")
        return 1 if lack else 0
    man = build_bundle(json.load(open(a.spec)), [json.load(open(p)) for p in a.response], a.out, fetcher(""))
    print(json.dumps({"files": len(man["files"]), "lag_entries": len(man["lag_entries"]), "plan_delta": man["plan_delta"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
