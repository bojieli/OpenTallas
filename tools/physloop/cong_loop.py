#!/usr/bin/env python3
"""Automatic congestion iteration of one kit on its host (measured place + global-route probes only).

    cong_loop.py --root DIR --src KIT --die D --type T [--arms dens halo] [--control ctrl_screen] [--target 500] [--max-iter 4]

Pass 0: the given arm directories (DIR/<arm>/RESULT.txt, kit/cong_spec.txt) already launched with cong_probe.sh.
Pass n: wait for them, take the lowest measured overflow; it must be STRICTLY below the best so far, else the next rung.
Re-classify THAT arm's own GRT map (phys_classify.py), size the next arms from the residual (cumulative, add-only spec),
launch them with cong_probe.sh under ot-run, repeat.  Ends PASS (<= target, screen: confirm with the full flow) or STUCK
(rungs exhausted; per-region residual in the report).  Writes DIR/loop.jsonl and DIR/LOOP-VERDICT.txt.  A report only."""
import argparse
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def result(arm):
    """-> (state, total): state done | failed | pending."""
    p = os.path.join(arm, "RESULT.txt")
    if not os.path.exists(p):
        try:
            log = open(os.path.join(arm, "arm.log"), errors="replace").read()
        except OSError:
            log = ""
        return ("failed", None) if re.search(r"NOT RUN|RAN on \S+ \(unit \S+\): exit", log) else ("pending", None)
    t = open(p).read()
    m = re.search(r"^Total\s.*?(\d+)\s*/\s*(\d+)\s*/\s*(\d+)\s*$", t, re.M)
    if "PROBE INCOMPLETE" in t or "first global_route done" not in t or not m:
        return ("failed" if "rc=" in t else "pending"), None
    return "done", int(m.group(3))


def wait(arms, poll):
    while True:
        r = {a: result(a) for a in arms}
        if all(s != "pending" for s, _ in r.values()):
            return r
        time.sleep(poll)


def spec_of(arm):
    try:
        return [ln for ln in open(os.path.join(arm, "kit", "cong_spec.txt")).read().split("\n") if ln]
    except OSError:
        return []


def merge(*specs):
    return list(dict.fromkeys(ln for s in specs for ln in s))


def widen_of(arm):
    try:
        return json.load(open(os.path.join(arm, "widen.json")))
    except (OSError, ValueError):
        return None


def macros_of(src, arm, out):
    """review/macros.tsv of the kit as the arm placed it (a widened arm moved the macros east of the cut)."""
    rows = open(os.path.join(src, "review", "macros.tsv")).read().splitlines()
    w = widen_of(arm)
    if w:
        for i, r in enumerate(rows[1:], 1):
            f = r.split("\t")
            if float(f[2]) > w["cut_um"]:
                f[2], f[4] = "%.3f" % (float(f[2]) + w["add_um"]), "%.3f" % (float(f[4]) + w["add_um"])
                rows[i] = "\t".join(f)
    p = os.path.join(out, "macros.tsv")
    os.makedirs(out, exist_ok=True)
    open(p, "w").write("\n".join(rows) + "\n")
    return p


def classify(a, arm, out):
    # the probe copy has no review/ dump: give the classifier the macro rects as this arm placed them
    macros_of(a.src, arm, os.path.join(arm, "kit", "review"))
    subprocess.run([sys.executable, os.path.join(HERE, "phys_classify.py"), "local", "--die", a.die, "--type", a.type,
                    "--kit", os.path.join(arm, "kit"), "--out", out], check=True)
    return os.path.join(out, "phys_request.json")


def rung(a, req, kind, out, arm):
    argv = [sys.executable, os.path.join(HERE, "actions", "cong_rung.py"), "apply", "--request", req, "--out", out, "--rung", kind]
    if kind == "halo":
        argv += ["--macros", macros_of(a.src, arm, out)]
    subprocess.run(argv, check=False)
    try:
        return [ln for ln in open(os.path.join(out, "cong_spec.txt")).read().split("\n") if ln]
    except OSError:
        return []


def launch(a, name, spec, widen=None):
    arm = os.path.join(a.root, name)
    os.makedirs(arm, exist_ok=True)
    sp = os.path.join(arm, "spec.txt")
    open(sp, "w").write("\n".join(spec) + "\n")
    env = "env WIDEN_CUT=%s WIDEN_ADD=%s " % (widen["cut_um"], widen["add_um"]) if widen else ""
    cmd = "ot-run --hosts %s --mem 48 --threads 8 --dir %s -- %sbash %s %s %s %s %s > %s/arm.log 2>&1" % (
        a.host, a.root, env, os.path.join(HERE, "actions", "cong_probe", "cong_probe.sh"), a.src, arm,
        "floorplan-replace" if widen else "screen-replace", sp, arm)
    subprocess.run(["systemd-run", "--user", "--collect", "--unit=physloop-cong-%s" % name,
                    "--setenv=PATH=%s" % os.environ["PATH"], "bash", "-c", cmd], check=True)
    return arm


def main():
    ap = argparse.ArgumentParser()
    for k in ("root", "src", "die", "type"):
        ap.add_argument("--" + k, required=True)
    ap.add_argument("--arms", nargs="+", default=["dens", "halo"])
    ap.add_argument("--control", default="ctrl_screen")
    ap.add_argument("--target", type=int, default=500)
    ap.add_argument("--max-iter", type=int, default=4)
    ap.add_argument("--poll", type=int, default=120)
    ap.add_argument("--host", required=True, help="ot-run host name of the machine holding the kit")
    a = ap.parse_args()
    log = open(os.path.join(a.root, "loop.jsonl"), "a")

    def note(**kw):
        kw["t"] = time.strftime("%Y-%m-%d %H:%M %Z")
        log.write(json.dumps(kw) + "\n")
        log.flush()

    def end(text):
        note(verdict=text)
        open(os.path.join(a.root, "LOOP-VERDICT.txt"), "w").write(text + "\n")
        return 0

    ctl = os.path.join(a.root, a.control)
    cs, base = wait([ctl], a.poll)[ctl]
    if cs != "done":
        return end("STUCK: control arm %s gave no number" % a.control)
    best, best_arm, best_spec = base, ctl, []
    arms = [os.path.join(a.root, n) for n in a.arms]
    for it in range(1, a.max_iter + 1):
        res = wait(arms, a.poll)
        note(iter=it, control=base, best_before=best,
             arms={os.path.basename(k): {"state": s, "overflow": v, "spec_lines": len(spec_of(k))} for k, (s, v) in res.items()})
        done = sorted((v, k) for k, (s, v) in res.items() if s == "done")
        gain = [(v, k) for v, k in done if v < best]
        if not gain:
            return end("STUCK: pass %d gave no strictly lower overflow (best %d, control %d, arms %s)" % (
                it, best, base, {os.path.basename(k): v for k, (_, v) in res.items()}))
        # cumulative: the best arm, plus every other arm that also lowered the number (independent adds)
        union = merge(*[spec_of(k) for _, k in gain])
        widen = next((w for w in (widen_of(k) for _, k in gain) if w), None)
        best, best_arm = gain[0]
        best_spec = spec_of(best_arm)
        bw = widen_of(best_arm)
        if best <= a.target:
            return end("PASS (screen): %d <= %d in %s; confirm with the full CTS + GRT flow" % (best, a.target, os.path.basename(best_arm)))
        out = os.path.join(a.root, "iter%d" % it)
        req = classify(a, best_arm, out)
        nxt = {}
        for kind in ("dens", "halo"):
            new = rung(a, req, kind, os.path.join(out, kind), best_arm)
            spec = merge(best_spec, new)
            if new and spec != best_spec:
                nxt["i%d_%s" % (it, kind)] = (spec, bw)
        if len(gain) > 1 and (union != best_spec or widen != bw):
            nxt["i%d_union" % it] = (union, widen)
        if not nxt:
            return end("STUCK: no rung adds anything to the residual map of %s (%d)" % (os.path.basename(best_arm), best))
        arms = [launch(a, n, s, w) for n, (s, w) in nxt.items()]
        note(iter=it, launched=list(nxt), from_arm=os.path.basename(best_arm), residual=best)
    res = wait(arms, a.poll)
    v = min([v for s, v in res.values() if s == "done"] + [best])
    return end("%s: after %d passes best %d (control %d, target %d)" % ("PASS (screen)" if v <= a.target else "STUCK", a.max_iter, v, base, a.target))


if __name__ == "__main__":
    sys.exit(main())
