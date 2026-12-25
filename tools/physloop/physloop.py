#!/usr/bin/env python3
"""physloop.py (PHYSLOOP/CORE): the automatic congestion + DRC loop.  A thin entry on the AUTOLOOP driver, not a second one:
state, jobs, ledger of attempts, new-kit waiting, rebuild contract and exit codes are autoloop.Loop's (imported).  Only the
three steps differ, until the driver takes a pluggable sensor:
   measure -> phys_classify.py (the kit's own reports, read-only) -> phys_request.json
   apply   -> the next rung of actions.json -> adapter -> phys_response.json (add-only; TAKES-SPACE is a refusal)
   rebuild -> response.verify.spec (the autoloop rebuild contract: prints AUTOLOOP_KIT <host> <dir>)  -> measure again

    physloop.py run    --die D --type T --kit DIR [--host H] [--root R] [--classify-only] [--take WHY] [--wait] [--dry-run]
    physloop.py status [--die D] [--type T] [--root R] [--json]
Exit 0 PASS (no physical failure left in the measured reports), 10 in progress, 20 STUCK, 30 HELD (family under redesign, or
another lane owns the type: classified only), 1 tool error.  State <root>/<die>/<type>/autoloop_state.json, default root
~/coord/lanes/handoff/PHYSLOOP/state.  Nothing is written into the kit.  A report, never a gate.
"""
import argparse
import collections
import fcntl
import os
import socket
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(HERE.parent / "autoloop"))
sys.path.insert(0, str(HERE))
import autoloop as A  # noqa: E402
import physio as P  # noqa: E402
import registry as R  # noqa: E402

HOME = Path(os.path.expanduser("~"))
DEF_ROOT = HOME / "coord/lanes/handoff/PHYSLOOP/state"
OWNERS = HOME / "coord/lanes/CLASS-OWNERS.tsv"
CONGARCH = HOME / "coord/lanes/handoff/CONG-ARCH"
Q = A.Q
MINE = ("", "-", "none", "unowned")


def owner_of(type_id, path=OWNERS, die=""):
    """the one owner lane STRATEGY's CLASS-TABLE names for a type ('' = no table / no owner / owner no longer alive)"""
    try:
        rows = [ln.rstrip("\n").split("\t") for ln in open(path) if ln.strip() and not ln.startswith("#")]
    except OSError:
        return ""
    if not rows:
        return ""
    head = [h.strip().lower() for h in rows[0]]
    t = next((i for i, h in enumerate(head) if h == "type"), None)
    o = next((i for i, h in enumerate(head) if h in ("owner", "owner_lane", "lane")), None)
    if t is None or o is None:
        return ""
    alive = head.index("owner_alive") if "owner_alive" in head else None
    d = head.index("die") if "die" in head else None
    for r in rows[1:]:
        if len(r) > max(t, o) and r[t] == type_id and (not die or d is None or r[d] == die):
            if alive is not None and len(r) > alive and r[alive].strip().lower() == "no":
                return ""
            return r[o].strip()
    return ""


def other_owner(owner):
    return bool(owner) and owner.lower() not in MINE and not owner.upper().startswith("PHYSLOOP")


class World(A.World):
    """autoloop's detached jobs; units are pl-* so the setup loop's reconcile never sees them; the kit is never written"""

    @staticmethod
    def _u(unit):
        return "pl-" + unit[3:] if unit.startswith("al-") else unit

    def submit(self, jobdir, unit):
        super().submit(jobdir, self._u(unit))

    def poll(self, jobdir, unit):
        return super().poll(jobdir, self._u(unit))

    def kit_state(self, host, kit):
        """autoloop's docker-mount question; on a loaded host where docker does not answer, processes naming the kit and files
        written in the last 30 minutes answer instead"""
        try:
            return super().kit_state(host, kit)
        except A.subprocess.TimeoutExpired:
            k = kit.rstrip("/")
            sh = ("ps -eo args | grep -F -- %s | grep -v -c grep; find %s/run/logs %s/*.log -maxdepth 4 -type f -mmin -30 2>/dev/null | wc -l"
                  % (Q(k + ":"), Q(k), Q(k)))
            r = A.subprocess.run(["ssh", "-o", "ControlPath=none", "-o", "ConnectTimeout=10", host, sh], capture_output=True, text=True, timeout=90)
            n = r.stdout.split()
            if r.returncode == 255 or len(n) < 2:
                raise RuntimeError("cannot query kit on %s" % host)
            return "running" if int(n[0]) or int(n[1]) else "done"

    def kit_reports(self, host, kit):
        k = kit.rstrip("/")
        names = " ".join("%s/%s" % (Q(k), n) for n in ("run/reports/*/*/base/congestion.rpt", "run/reports/*/*/base/5_route_drc.rpt*",
                                                       "run/logs/*/*/base/5_1_grt.log", "*drc*.rpt", "drt.log"))
        r = A.subprocess.run(["ssh", "-o", "ControlPath=none", "-o", "ConnectTimeout=10", host, "ls -d %s 2>/dev/null | head -1" % names],
                             capture_output=True, text=True, timeout=90)
        if r.returncode == 255:
            raise RuntimeError("cannot query kit on %s: %s" % (host, r.stderr.strip()[:200]))
        return bool(r.stdout.strip())

    def mirror(self, host, kit, text):
        pass


def metric(req):
    """the one number that has to fall from pass to pass"""
    s = req["sensor"]
    if s["kind"] == "grt":
        return s["overflow_total"]
    return s["markers_total"] or s.get("last_count") or (1 if req["requests"] else 0)


def weight(q):
    e = q.get("evidence") or {}
    return e.get("overflow", e.get("count", 0)) or 0


def netpipe_request(req, entries, path):
    """structural rungs are NETPIPE's / DIECOMP's: an autoloop.cut_request.v1 (family RESEAT) with the measured evidence"""
    out = {"schema": "autoloop.cut_request.v1", "die": req["die"], "type": req["type"], "plan": req.get("plan", ""), "iter": req.get("iter", 0),
           "kit": req["kit"], "x_source": "physloop (measured congestion)", "requests": []}
    for i, q in enumerate(entries, 1):
        e = q["evidence"]
        out["requests"].append({
            "id": "r%03d" % i, "family": "RESEAT", "construct": "reseat",
            "bundle": {"name": (e.get("top_hier") or [["?", 0]])[0][0], "bits": e.get("n_nets", 0), "rtl_hint": " ".join((e.get("top_nets") or [])[:4])},
            "evidence": {"overflow": e.get("overflow", 0), "bbox_um": q["region"].get("bbox_um"), "between": q["region"].get("between"),
                         "width_um": q["region"].get("width_um"), "class": q["class"], "congarch": e.get("congarch")},
            "ask": {"reseat": {"region": q["region"].get("bbox_um")}}, "alternatives": []})
    P.write_json(out, str(path))
    return out


class PhysLoop(A.Loop):
    def __init__(self, die, type_id, kit, host, root=DEF_ROOT, world=None, tree=None, dry=False, classify_only=False,
                 owners=OWNERS, actions=R.ACTIONS):
        self.owners, self.actions, self.classify_only = Path(owners), Path(actions), classify_only
        super().__init__(die, type_id, kit, host, root=root, families=Path(actions), world=world or World(), tree=tree or REPO, dry=dry)
        self.st.setdefault("spent", [])
        self.st["x_loop"] = "physloop"

    def inputs(self):
        h = A.hashlib.sha256()
        for p in sorted((HERE / "actions").glob("*.py")):
            h.update(p.name.encode() + p.read_bytes())
        return {"families": A.sha_of(self.actions), "allowlist": A.sha_of(self.owners), "adapters": h.hexdigest()[:12]}

    def reopen(self, given):
        held = self.st["verdict"] == "HELD-REDESIGN"
        if held and (given != self.st["kit0"] or self.st.get("inputs") != self.inputs()):
            self.st.update(verdict="RUNNING", step="measure", job=None, errors=0)
        super().reopen(given)

    # ---------------------------------------------------------------- measure
    def step_measure(self):
        s = self.st
        if not s.get("job"):
            if s.get("new_kit"):
                rc = self.new_kit_wait()
                if rc is not None:
                    return rc
            elif self.world.kit_state(s["kit"]["host"], s["kit"]["dir"]) == "running":
                self.note("kit still running")
                return A.WAIT

        def script(d):
            cmd = ["python3", "-B", str(HERE / "phys_classify.py"), "run", "--die", s["die"], "--type", s["type"], "--kit", s["kit"]["dir"],
                   "--host", s["kit"]["host"], "--iter", str(s["iter"]), "--out", str(d)]
            v = sorted(str(p) for p in CONGARCH.glob("*.tsv"))
            if v:
                cmd += ["--verdicts"] + v
            return " ".join(Q(c) for c in cmd) + "\n"
        rc, d = self.job("measure", script)
        if rc is None:
            return A.WAIT
        if rc != 0 or not (d / P.REQUEST_FILE).is_file():
            return self.tool_error("phys_classify rc %s (%s/log)" % (rc, d))
        return self.measured(P.load_request(str(d / P.REQUEST_FILE)), d / P.REQUEST_FILE)

    def measured(self, req, path):
        s = self.st
        classes = dict(collections.Counter(q["class"] for q in req["requests"]))
        m = metric(req)
        s.update(request=str(path), errors=0, new_kit=False, kit_unit="", rebuild_spec="", by_family=classes, n_endpoints=m,
                 stage=req["kit"]["stage"], metric={"kind": req["sensor"]["kind"], "value": m})
        s.pop("before_rebuild", None)
        prev = s["history"][-1] if s["history"] else None
        s["history"] = [h for h in s["history"] if h["iter"] != s["iter"]] + [
            {"iter": s["iter"], "kit": dict(s["kit"]), "kind": req["sensor"]["kind"], "metric": m, "classes": classes, "applied": []}]
        if not req["requests"]:
            s["verdict"] = "PASS"
            self.note("PASS: no physical failure in the measured reports (overflow %s, markers %s)" % (
                req["sensor"]["overflow_total"], req["sensor"]["markers_total"]))
            return A.PASS
        if prev and prev["iter"] != s["iter"] and prev["applied"]:
            # not strictly lower: the rungs of the last pass are spent, the next ones get their turn
            if not (req["sensor"]["kind"] == prev["kind"] and m < prev["metric"]) and not (prev["kind"] == "drt" and req["sensor"]["kind"] == "grt"):
                s["spent"] = sorted(set(s["spent"]) | set(prev["applied"]))
                self.note("no strict improvement (%s -> %s): spent %s" % (prev["metric"], m, prev["applied"]))
        if A.held(self.die, self.type):
            s["verdict"] = "HELD-REDESIGN"
            self.note("HELD: family under redesign: classified only")
            return A.HELD
        owner = owner_of(self.type, self.owners, self.die)
        s["owner_lane"] = owner
        if other_owner(owner) and not s.get("take"):
            s["verdict"] = "HELD-REDESIGN"
            self.note("HELD: CLASS-OWNERS names %s for this type: classified only" % owner)
            return A.HELD
        if self.classify_only:
            self.note("classify only")
            return A.WAIT
        s["step"] = "apply"
        return None

    # ---------------------------------------------------------------- apply
    def choose(self, req):
        """-> (rung, adapter argv, entries) for this pass, or None.  Structural handovers are written on the way."""
        s = self.st
        reg = R.load(str(self.actions))
        picks, handover = [], []
        for q in sorted(req["requests"], key=weight, reverse=True):
            for r in R.ladder(q, self.type, reg):
                key = "%s=%s" % (q["class"], r["rung"])
                if key in s["spent"]:
                    continue
                if r.get("handover"):
                    if r["handover"] == "NETPIPE":
                        handover.append(q)
                        s["stuck"][q["id"] + " " + q["class"]] = "handed over (structural)"
                        break
                    continue
                argv = r.get("adapter") or []
                script = next((a for a in argv if a.endswith(".py")), "")
                if not argv or (script and not (self.tree / script).is_file()):
                    s["stuck"][q["id"] + " " + q["class"]] = "NO-TOOL: rung %s has no adapter on this tree" % r["rung"]
                    continue
                picks.append((r["rung"], argv, q))
                break
            else:
                s["stuck"].setdefault(q["id"] + " " + q["class"], "ladder exhausted" if R.ladder(q, self.type, reg) else
                                      "no ladder: " + str(q["evidence"].get("why", ""))[:200])
        if handover:
            out = self.dir / ("it%d" % s["iter"]) / "netpipe_cut_request.json"
            out.parent.mkdir(parents=True, exist_ok=True)
            sent = netpipe_request(req, handover, out)
            s["netpipe_request"] = str(out)
            # routed by construct: a re-seat goes to the die's re-seat adapter, a stage to the netlist inserter; else NO-TOOL
            s["handover_route"] = {c: A.route(self.die, self.type, c) or "NO-TOOL" for c in sorted({q["construct"] for q in sent["requests"]})}
            for q, x in zip(handover, sent["requests"]):
                to = s["handover_route"][x["construct"]]
                s["stuck"][q["id"] + " " + q["class"]] = ("NO-TOOL: no adapter for construct %s on this die" % x["construct"]) if to == "NO-TOOL" else \
                    "handed over (%s) to %s: %s apply --request %s" % (x["construct"], to[-1], " ".join(to), out)
        if not picks:
            return None
        rung, argv, _ = picks[0]
        return rung, argv, [dict(q, action=rg) for rg, a, q in picks if a == argv]

    def step_apply(self):
        s = self.st
        req = P.load_request(s["request"])
        if not s.get("job"):
            pick = self.choose(req)
            if pick is None:
                return self.stuck("no rung left for any region of %s" % ",".join(sorted(s["by_family"])), None)
            s["pick"] = {"rung": pick[0], "adapter": pick[1], "ids": [q["id"] for q in pick[2]]}
        pick = s["pick"]
        sent = dict(req, requests=[q for q in req["requests"] if q["id"] in pick["ids"]])
        for q in sent["requests"]:
            q["action"] = pick["rung"]

        def script(d):
            P.write_json(sent, str(d / P.REQUEST_FILE))
            s["sent"] = str(d / P.REQUEST_FILE)
            argv = list(pick["adapter"]) + ["apply", "--request", s["sent"], "--out", str(d)]
            return "cd %s || exit 90\n%s\n" % (Q(str(self.tree)), " ".join(Q(a) for a in argv))
        rc, d = self.job("apply", script)
        if rc is None:
            return A.WAIT
        if rc not in (0, 3) or not (d / P.RESPONSE_FILE).is_file():
            return self.tool_error("adapter %s rc %s (%s/log)" % (pick["rung"], rc, d))
        try:
            resp = P.load_response(str(d / P.RESPONSE_FILE), P.load_request(s["sent"]))
        except P.PhysError as e:
            return self.tool_error("adapter %s: %s" % (pick["rung"], e))
        s.update(errors=0, response=str(d / P.RESPONSE_FILE))
        byid = {q["id"]: q for q in req["requests"]}
        used = []
        for r in resp["results"]:
            q = byid[r["id"]]
            key = "%s=%s" % (q["class"], pick["rung"])
            if r["status"] == "APPLIED":
                used.append(key)
            else:
                s["spent"] = sorted(set(s["spent"]) | {key})
                s["stuck"][q["id"] + " " + q["class"]] = r["status"] + " " + r["reason"]
        if not used:
            self.note("rung %s changed nothing: next rung" % pick["rung"])
            return None
        s["history"][-1]["applied"] = sorted(set(used))
        s["step"] = "rebuild"
        return None

    # ---------------------------------------------------------------- rebuild / verify
    def step_rebuild(self):
        s = self.st
        resp = P.load_response(s["response"])
        spec = (resp.get("verify") or {}).get("spec", "")
        if not A.runnable(spec, self.tree):
            return self.stuck("REBUILD-NOT-EXECUTABLE: verify.spec is not a runnable command line: %r" % spec[:300])
        sha = P.sha_obj({k: v for k, v in resp.items() if k not in ("iter", "request_sha")})
        if s.get("rebuild_failed", {}).get("response_sha") == sha:
            return self.rebuild_failed(sha, s["rebuild_failed"]["reason"])
        busy = self.rebuild_lock()
        if busy:
            self.note("waiting: the type's rebuild is held by the %s" % busy)
            return A.WAIT
        rc, d = self.job("rebuild", lambda d: A.rebuild_script(self.tree, spec, s, Path(s["response"]).parent, d))
        if rc is None:
            return A.WAIT
        out = (d / "rebuild.out").read_text(errors="replace") if (d / "rebuild.out").is_file() else ""
        err = (d / "rebuild.err").read_text(errors="replace") if (d / "rebuild.err").is_file() else ""
        if rc != 0:
            reason = A.last_line(out + "\n" + err)
            if reason.startswith(A.WAIT_REFUSALS):
                self.note("waiting: " + reason)
                return A.WAIT
            if rc == -1 or reason.startswith("TOOL-ERROR"):
                return self.tool_error("verify: %s (%s/log)" % (reason, d))
            return self.rebuild_failed(sha, "rc %s: %s (%s/log)" % (rc, reason, d))
        try:
            nk, unit = A.parse_rebuild(out)
        except ValueError as e:
            return self.rebuild_failed(sha, "exit 0 but %s (%s/log)" % (e, d))
        self.note("verify launched: %s:%s %s" % (nk["host"], nk["dir"], unit))
        s.pop("rebuild_failed", None)
        s.update(before_rebuild={"kit": s["kit"], "iter": s["iter"]}, rebuild_spec=spec, rebuild_sha=sha, rebuild_inputs=self.inputs()["adapters"],
                 kit=nk, kit_unit=unit, new_kit=True, iter=s["iter"] + 1, step="measure", errors=0)
        return A.WAIT


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--die", required=True)
    r.add_argument("--type", required=True)
    r.add_argument("--kit", required=True)
    r.add_argument("--host", default=socket.gethostname())
    r.add_argument("--classify-only", action="store_true")
    r.add_argument("--take", default="", help="apply although CLASS-OWNERS names another lane: the reason / that lane's agreement (recorded)")
    r.add_argument("--dry-run", action="store_true")
    r.add_argument("--wait", action="store_true", help="stay while the loop's own short job (classify / adapter) runs; never waits for a kit")
    st = sub.add_parser("status")
    st.add_argument("--die")
    st.add_argument("--type")
    st.add_argument("--json", action="store_true")
    for p in (r, st):
        p.add_argument("--root", default=str(DEF_ROOT))
    a = ap.parse_args(argv)
    if a.cmd == "status":
        rows = A.status_rows(a.root, a.die, a.type)
        print(A.json.dumps(rows, indent=1) if a.json else "\n".join(map(A.status_line, rows)))
        return 0
    if a.dry_run:
        with tempfile.TemporaryDirectory() as d:
            return PhysLoop(a.die, a.type, a.kit, a.host, d, dry=True).run()
    d = Path(a.root) / a.die / a.type
    d.mkdir(parents=True, exist_ok=True)
    with open(d / ".lock", "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            print("physloop: another call holds %s" % d)
            return A.WAIT
        loop = PhysLoop(a.die, a.type, a.kit, a.host, a.root, classify_only=a.classify_only)
        if a.take:
            if loop.st.get("take") != a.take and loop.st["verdict"] == "HELD-REDESIGN" and not A.held(a.die, a.type):
                loop.st.update(verdict="RUNNING", step="measure", job=None)
            loop.st["take"] = a.take
        rc = loop.run()
        while a.wait and rc == A.WAIT and loop.st.get("job"):
            loop.save()
            time.sleep(10)
            rc = loop.run()
        loop.save()
        print(A.status_line(A.status_rows(a.root, a.die, a.type)[0]) + "\texit=%d" % rc)
        return rc


if __name__ == "__main__":
    sys.exit(main())
