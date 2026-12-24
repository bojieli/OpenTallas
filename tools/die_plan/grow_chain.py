#!/usr/bin/env python3
"""grow_chain.py: grow one partition type and run every fix and check a grown row needs, in COORD's order, with one command.

  grow_chain.py BASE_PLAN TYPE FX FY OUT_PLAN --anchor-x=low|high --anchor-y=low|high --workdir=DIR
                [--asbuilt=AB --tree=T | --no-fstart] [--root=R] [--grow=PATH] [--skip=step,step] [--dry-run]    (options only as --name=value)

Steps (each reads the previous step's plan from DIR; the first one that fails stops the chain with its name and exit code 1):
  1 grow     grow.py BASE TYPE FX FY --mode=extend (v5: also writes a shifted copy of clock.sink_bins_file)
  2 origin   every partition of the type moved by the GROW-ORIGIN-SHIFT (grown_row_checks.apply_origin)
  3 materialize  a grid+explicit type becomes an explicit table that keeps every old tap name and index (tap_materialize.py), so the
             append / far / check steps then apply to it
  3 anchors  reset_anchor.py record --types TYPE --repick   (only when the type carries clock.reset_tree_anchor)
  4 relays   reset.die_relays: mismatching parent/site replaced by the planned entry (grown_row_checks.check_die_relays fix)
  5 fstart   fstart_depth_fix.py fix --types TYPE --asbuilt AB --tree T   (copy depth of landing_local_resets; needs --asbuilt unless --no-fstart)
  6 far      growth_tap_check.py far: sinks beyond 1.5 x the base maximum distance (never stops); append gets them with --far-list
  7 append   explicit_tap_append.py  (only tap_mode explicit: taps for the new area and for the far sinks)
  8 names    relay_names_check.py: no relay instance name or q net used twice (the kit stops on it after the bind otherwise)
  9 check    growth_tap_check.py check BASE PLAN TYPE: stops / warnings as COORD decided; OUT_PLAN is written ONLY when it passes
Not done by the chain: tapremap (grid+explicit grids renumber; see tapremap.py), nor any G0 / bind.
Every step is logged with the sha256 of its output to DIR/chain.log. --dry-run prints the commands and runs nothing."""
import copy, hashlib, json, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOLERANCE_MSG = "no relay within the recorded site tolerance"
STEPS = ("grow", "origin", "materialize", "anchors", "relays", "fstart", "far", "append", "names", "check")


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


class Chain:
    def __init__(self, a, run=subprocess.run, log=print):
        self.a, self.run, self.log = a, run, log
        self.cur = a["base"]; self.n = 0
        self.lines = []

    def out(self, name):
        self.n += 1
        return os.path.join(self.a["workdir"], f"s{self.n}_{name}.json")

    def py(self, script, *args):
        return [sys.executable, "-I", os.path.join(HERE, script), *map(str, args)]

    def sh(self, step, cmd):
        self.log(f"[{step}] " + " ".join(cmd))
        if self.a.get("dry_run"): return 0
        r = self.run(cmd, capture_output=True, text=True)
        self.last_out = (r.stdout or "") + (r.stderr or "")
        tail = self.last_out.strip().splitlines()[-3:]
        for l in tail: self.log(f"[{step}]   {l}")
        return r.returncode

    def done(self, step, path, note=""):
        s = "-" if self.a.get("dry_run") else sha(path)
        self.lines.append(f"{step}\t{path}\t{s}\t{note}"); self.cur = path

    def load(self):
        return json.load(open(self.cur))

    def go(self):
        a = self.a; skip = set(a.get("skip", ())); tn = a["type"]
        if not a.get("dry_run"): os.makedirs(a["workdir"], exist_ok=True)
        base_raw = None if a.get("dry_run") else json.load(open(a["base"]))
        for step in STEPS:
            if step in skip: self.log(f"[{step}] skipped by --skip"); continue
            ok = getattr(self, "step_" + step)(base_raw)
            if ok is not True and ok is not None:
                self.log(f"CHAIN STOPPED at step {step}: {ok}"); self.finish(False); return 1
        self.finish(True); return 0

    def finish(self, ok):
        if not self.a.get("dry_run"):
            open(os.path.join(self.a["workdir"], "chain.log"), "w").write("\n".join(self.lines) + "\n")
            if ok: shutil.copyfile(self.cur, self.a["out"])
        self.log(("CHAIN OK -> " + self.a["out"]) if ok else "CHAIN FAILED: OUT_PLAN not written")

    # --- steps; each returns True/None (ok) or a reason string
    def step_grow(self, base_raw):
        a = self.a; o = self.out("grown")
        rc = self.sh("grow", [sys.executable, "-I", a.get("grow") or os.path.join(HERE, "grow.py"), a["base"], a["type"], a["fx"], a["fy"], o,
                              "--mode=extend", f"--anchor-x={a['ax']}", f"--anchor-y={a['ay']}"])
        if rc: return f"grow.py exit {rc}"
        self.done("grow", o)

    def step_origin(self, base_raw):
        if self.a.get("dry_run"): self.log("[origin] grown_row_checks.apply_origin"); return
        import grown_row_checks as C
        g = self.load(); o = self.out("origin"); tn = self.a["type"]
        n = C.apply_origin(base_raw, g, tn, self.a["ax"], self.a["ay"])
        problems = C.check_origin(base_raw, g, tn, self.a["ax"], self.a["ay"])
        if problems: return "; ".join(problems[:3])
        json.dump(g, open(o, "w")); self.log(f"[origin] {n} partition(s) moved"); self.done("origin", o, f"{n} partitions")

    def step_materialize(self, base_raw):
        tn = self.a["type"]
        if not self.a.get("dry_run") and (self.load()["partition_types"][tn].get("clock") or {}).get("tap_mode") != "grid+explicit":
            self.log("[materialize] not a grid+explicit type, skipped"); return
        o = self.out("materialize")
        rc = self.sh("materialize", self.py("tap_materialize.py", self.a["base"], self.cur, tn, o))
        if rc: return f"tap_materialize.py exit {rc}"
        self.done("materialize", o)

    def step_anchors(self, base_raw):
        tn = self.a["type"]
        if not self.a.get("dry_run") and not (self.load()["partition_types"][tn].get("clock") or {}).get("reset_tree_anchor"):
            self.log("[anchors] no reset_tree_anchor on the type, skipped"); return
        o = self.out("anchors")
        extra = ["--root", self.a["root"]] if self.a.get("root") else []
        rc = self.sh("anchors", self.py("reset_anchor.py", "record", self.cur, o, "--types", tn, "--repick", *extra))
        if rc and TOLERANCE_MSG in getattr(self, "last_out", ""):
            # the grown tree has no relay of the recorded depth within the tolerance of the old site (c1x t4: 1056 um, c3x: 1071 um):
            # inside this block the relay is chosen freely at the SAME depth; reanchor_grown stops if a depth cannot be met
            self.log(f"[anchors] --repick cannot follow the moved relays; reanchor_grown.py keeps, re-points to a free relay within the tolerance, or declares a stand-in relay (reset.extra_relays) for {tn}")
            tab = os.path.join(self.a["workdir"], "reanchor_table.json")
            rc = self.sh("anchors", self.py("reanchor_grown.py", self.cur, tn, o, "--standins", f"--table={tab}", *([f"--root={self.a['root']}"] if self.a.get("root") else [])))
            self.note = "re-anchored by reanchor_grown with stand-in relays where needed (cross-block landings NOT checked)"
        if rc: return f"reset_anchor.py record exit {rc}"
        self.done("anchors", o, getattr(self, "note", ""))

    def step_relays(self, base_raw):
        if self.a.get("dry_run"): self.log("[relays] grown_row_checks.check_die_relays(fix=True)"); return
        import grown_row_checks as C
        g = self.load(); probs, new = C.check_die_relays(g, fix=True); o = self.out("relays")
        if new is not None: g.setdefault("reset", {})["die_relays"] = new
        json.dump(g, open(o, "w")); self.log(f"[relays] {len(probs)} die_relays entr(ies) replaced"); self.done("relays", o, f"{len(probs)} replaced")

    def step_fstart(self, base_raw):
        a = self.a
        if a.get("no_fstart"): self.log("[fstart] skipped by --no-fstart (copy depth NOT checked)"); return
        if not a.get("asbuilt"): return "fstart_depth_fix needs --asbuilt (and --tree); pass --no-fstart to skip the copy-depth fix explicitly"
        o = self.out("fstart"); ops = os.path.join(a["workdir"], "fstart_ops.json")
        cmd = self.py("fstart_depth_fix.py", "fix", self.cur, o, "--ops", ops, "--asbuilt", a["asbuilt"], "--types", a["type"])
        if a.get("tree"): cmd += ["--tree", a["tree"]]
        rc = self.sh("fstart", cmd)
        if rc: return f"fstart_depth_fix.py exit {rc} (copy depth mismatch left)"
        if not a.get("dry_run") and not os.path.exists(o): shutil.copyfile(self.cur, o)
        self.done("fstart", o)

    def step_far(self, base_raw):
        tn = self.a["type"]
        if not self.a.get("dry_run") and (self.load()["partition_types"][tn].get("clock") or {}).get("tap_mode") != "explicit":
            self.log("[far] not an explicit-table type, skipped"); return
        o = os.path.join(self.a["workdir"], "far_sinks.json")
        rc = self.sh("far", self.py("growth_tap_check.py", "far", self.a["base"], self.cur, tn, f"--out={o}"))
        if rc: return f"growth_tap_check far exit {rc}"

    def step_append(self, base_raw):
        tn = self.a["type"]
        if not self.a.get("dry_run") and (self.load()["partition_types"][tn].get("clock") or {}).get("tap_mode") != "explicit":
            self.log("[append] not an explicit-table type, skipped"); return
        o = self.out("append"); rep = os.path.join(self.a["workdir"], "append_report.json"); far = os.path.join(self.a["workdir"], "far_sinks.json")
        rc = self.sh("append", self.py("explicit_tap_append.py", self.a["base"], self.cur, tn, o, f"--report={rep}",
                                                  *([f"--far-list={far}"] if self.a.get("dry_run") or os.path.exists(far) else [])))
        if rc: return f"explicit_tap_append.py exit {rc}"
        self.done("append", o)

    def step_names(self, base_raw):
        rc = self.sh("names", self.py("relay_names_check.py", self.cur, self.a["type"]))
        if rc: return "relay_names_check: a relay name or net is used twice (see its line above)"

    def step_check(self, base_raw):
        rc = self.sh("check", self.py("growth_tap_check.py", "check", self.a["base"], self.cur, self.a["type"]))
        if rc: return "growth_tap_check STOP (see its line above)"


def parse(argv):
    pos = [x for x in argv if not x.startswith("--")]
    opt = dict(x[2:].split("=", 1) if "=" in x else (x[2:], True) for x in argv if x.startswith("--"))
    if len(pos) < 5: return None
    if opt.get("anchor-x") not in ("low", "high") or opt.get("anchor-y") not in ("low", "high"): return None
    return dict(base=pos[0], type=pos[1], fx=pos[2], fy=pos[3], out=pos[4], ax=opt["anchor-x"], ay=opt["anchor-y"], workdir=opt.get("workdir") or (pos[4] + ".chain"),
                asbuilt=opt.get("asbuilt"), tree=opt.get("tree"), root=opt.get("root"), grow=opt.get("grow"), no_fstart=bool(opt.get("no-fstart")),
                skip=[s for s in str(opt.get("skip", "")).split(",") if s], dry_run=bool(opt.get("dry-run")))


def main(argv):
    a = parse(argv)
    if a is None: print(__doc__, file=sys.stderr); return 2
    sys.path.insert(0, HERE)
    return Chain(a).go()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
