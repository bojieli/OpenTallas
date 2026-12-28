#!/usr/bin/env python3
"""lef_view_check.py: did a generated kit take the corrected child core views?  Read-only.  (COORD 12-25, S81-LEAF / S81-SLICE)

  lef_view_check.py KIT [KIT ...]                 one line per child view with a pinned correction; exit 1 when a kit holds a wrong one
  lef_view_check.py --scan ROOT [--since DATE]    find the kits (config.mk + macros/) created or changed since DATE under ROOT; one TSV line per kit:
                                                  verdict, name, newest database, wrong/checked, generated + receipt, wrong views ('?' = unknown, '!' = no cut blockages), folder

lef_overrides/map.json names, per child LEF, the uncorrected plan view (base_sha256) and the corrected view of the bound core (sha256).
Until 12-25 the sandbox of the action cache hid the view store, so kits generated on hosts with bwrap kept the plan view and only said so in lef_override.json.
Verdicts:
  OK        the staged LEF is the corrected view, or was made from it (the receipt lists it as applied and a later step rewrote the file)
  WRONG     the staged LEF is the uncorrected view, or was made from it (the receipt lists it as NOT APPLIED and the file is not the corrected view)
  UNKNOWN   neither sha and no receipt: another view of the core, look at it by hand
lef_overrides/core_cuts.tsv (12-25) goes first: it lists views that were compared with the counted database of the core, with every via cut near a pin blocked.
  OK        such a proven view, also a coarse one that blocks whole areas (safe: it hides no metal and no cut)
  NO-CUTS   the present view of a listed core without its cut blockages: a parent via can land too close to a core cut (kits generated before the table)
lef_overrides/wrong_views.tsv lists views drawn from another version of the core: always WRONG, with the reason.
  NOT COVERED   a core of the kit that none of the lists names: nobody compared any view of it with its database ('~' in --scan).  Memory macros are only named.
After the views it prints core_build_match.py's OT_CORE_BUILD lines: do view, database and libraries belong to one core build?  They never change the exit code.
A kit without a macros folder stops (exit 1), unless its own records all say that its type has no hard core or memory: "NO CORES", exit 0 (12-26, phy_bridge).
Exit: 0 every core view is OK or the kit provably has none, 1 a view is not, 3 all checked views are OK but a core is NOT COVERED, 2 the kit holds no core view."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

MAPS = (Path(__file__).resolve().parent / "lef_overrides/map.json", Path("/srv/opentallas-scratch2/claude/rt/current/tools/die_plan/lef_overrides/map.json"))
MEMORY = re.compile(r"ot_(sram|rom)_")          # memory macros: their LEF comes with the memory, not from a routed core database
PRUNE = ("rt", "rt-data", "admission_tools", ".git", "results", "logs", "objects", "reports", "macros", "lef_view_store", "tree_mat")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def load_map(path=None):
    for f in ([Path(path)] if path else MAPS):
        if f.is_file():
            return json.loads(f.read_text())
    raise SystemExit("lef_view_check: no lef_overrides/map.json (give --map)")


def load_cuts(path=None):
    """core_cuts.tsv beside the map in use, or {} (a tool tree from before the table)"""
    import core_view_db as C
    for f in ([Path(path)] if path else [m.with_name("core_cuts.tsv") for m in MAPS]):
        if f.is_file():
            return C.table(f)
    return {}


def load_wrong(path=None):
    """wrong_views.tsv beside the map in use, or {} (a tool tree from before the list)"""
    import core_view_db as C
    for f in ([Path(path)] if path else [m.with_name("wrong_views.tsv") for m in MAPS]):
        if f.is_file():
            return C.wrong_views(f)
    return {}


def stage(kit):
    """the newest routed-flow database of the kit ('-' = none yet)"""
    try:
        dbs = [f for f in Path(kit).glob("run/results/*/*/base/*.odb")] + list(Path(kit).glob("results/*/*/base/*.odb"))
    except OSError:
        dbs = []
    names = sorted({f.name for f in dbs if re.match(r"[1-6]_", f.name)})
    return names[-1][:-4] if names else "-"


def made(kit):
    """when the kit was generated and what its own receipt says: 'MM-DD HH:MM fell N' = N views were reported NOT APPLIED, 'none' = no receipt (before the corrections, or no child with one)"""
    t = time.strftime("%Y-%m-%d %H:%M", time.localtime(os.stat(Path(kit) / "config.mk").st_mtime))
    f = Path(kit) / "lef_override.json"
    return t + (" fell %d" % len(json.loads(f.read_text()).get("fallbacks", [])) if f.is_file() else " none")


def coreless(kit):
    """Is a kit without a macros folder one that never had cores?  -> [] = proven by its own records, else the reasons why not.
    gen_phys makes the folder only for a type with hard cores or content macros, so its absence alone cannot tell such a kit from one that lost the folder.
    Three records written at generation must agree: the plan the kit was made from, the macro count of the cap budget, and config.mk."""
    kit, why = Path(kit), []
    try:
        cap = json.loads((kit / "cap_budget.json").read_text())
        tn = cap["type"]
        if type(cap.get("macros")) is not int or cap["macros"] != 0:
            why.append("cap_budget.json counts %r macros" % (cap.get("macros"),))
        t = json.loads((kit / "kit_plan.json").read_text())["partition_types"][tn]
        n = len(t.get("hard_cores") or []) + sum(1 for c in t.get("contents") or [] if c.get("lef"))
        if n:
            why.append("kit_plan.json gives type %s %d hard core(s) or memories" % (tn, n))
        text = (kit / "config.mk").read_text()
        if not re.search(r"^\s*(override\s+)?export\s+DESIGN_NAME\b", text, re.M):
            why.append("config.mk names no design")
        for ln in text.splitlines():
            ln = ln.split("#", 1)[0]
            add = re.search(r"\bADDITIONAL_(?:LEFS|LIBS|GDS)\s*[:+?]?=(.*)", ln)       # the other cell libraries come from the platform
            if "/macros/" in ln or re.search(r"\bMACRO_PLACEMENT_TCL\b", ln) or add and any(not x.startswith("$(PLATFORM_DIR)/") for x in add[1].split()):
                why.append("config.mk loads macros: " + ln.strip()[:80])
                break
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        why.append("cannot tell: %s: %s" % (type(e).__name__, e))
    if (kit / "bound_macro_paths.json").exists() or (kit / "lef_override.json").exists():
        why.append("the kit has a record of core views")
    return why


def check(kit, rows, cuts=None, wrong=None):
    """-> [(lef name, verdict, staged sha, expected sha, why)] of one kit"""
    cuts, wrong = cuts or {}, wrong or {}
    import core_view_db as C
    named = {n for n, _s in C.strict(cuts)} | {n for n, _s in wrong}
    kit = Path(kit)
    applied, fell = set(), set()
    f = kit / "lef_override.json"
    if f.is_file():
        rec = json.loads(f.read_text())
        applied = {(r.get("lef"), r.get("sha256")) for r in rec.get("rows", [])}
        fell = {r.get("lef") for r in rec.get("fallbacks", [])}
    out = []
    for lef in sorted((kit / "macros").glob("*.lef")):
        row = rows.get(lef.name)
        have = sha256(lef)
        if not row and lef.name not in named and (lef.name, have) not in cuts:
            continue
        cut = cuts.get((lef.name, have))
        w = wrong.get((lef.name, have))
        if w:
            out.append((lef.name, "WRONG", have, cut["sha256"] if cut else "-", w["reason"]))
            continue
        if cut:
            ok = have == cut["sha256"]
            out.append((lef.name, "OK" if ok else "NO-CUTS", have, cut["sha256"], "compared with database %s, cuts blocked" % cut["db_sha256"][:12] + (" (note: %s)" % cut["note"] if cut.get("note") else "") if ok else
                        "the view hides via cuts of the core near its pins"))
            continue
        if not row:
            out.append((lef.name, "UNKNOWN", have, "-", "a view of a listed core that was never compared with its database"))
            continue
        if have == row["sha256"]:
            v = "OK", "corrected view"
        elif have == row["base_sha256"]:
            v = "WRONG", "uncorrected plan view"
        elif (lef.name, row["sha256"]) in applied:
            v = "OK", "made from the corrected view (receipt)"
        elif lef.name in fell:
            v = "WRONG", "made from the uncorrected plan view (receipt: NOT APPLIED)"
        else:
            v = "UNKNOWN", "neither view, no receipt"
        out.append((lef.name, v[0], have, row["sha256"], v[1]))
    return out


def kits_below(root, since):
    """kit folders below root whose config.mk was created, copied or changed since the date"""
    prune = [x for n in PRUNE for x in ("-name", n, "-o")][:-1]
    r = subprocess.run(["find", str(root), "-xdev", "-type", "d", "("] + prune + [")", "-prune", "-o", "-type", "f", "-name", "config.mk", "-newerct", since, "-print"],
                       capture_output=True, text=True)
    return sorted({os.path.dirname(x) for x in r.stdout.splitlines() if os.path.isdir(os.path.join(os.path.dirname(x), "macros"))}), r.stderr.count("\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("kit", nargs="*")
    ap.add_argument("--scan")
    ap.add_argument("--since", default="2026-12-20")
    ap.add_argument("--map")
    ap.add_argument("--cuts", help="core_cuts.tsv (default: beside the map)")
    ap.add_argument("--wrong", help="wrong_views.tsv (default: beside the map)")
    ap.add_argument("--no-db", action="store_true", help="do not compare the macro masters inside the kit's databases (db_master.py; needs docker)")
    a = ap.parse_args(argv)
    rows, cuts, wrong_list = load_map(a.map), load_cuts(a.cuts), load_wrong(a.wrong)
    if bool(a.kit) == bool(a.scan):
        ap.error("give kit folders or --scan ROOT")
    kits, unread = kits_below(a.scan, a.since) if a.scan else (a.kit, 0)
    bad = seen = open_ = none = dbdark = 0
    for k in kits:
        if not (Path(k) / "macros").is_dir():
            why = coreless(k)
            if why:
                print(f"lef_view_check: {k} has no macros folder: not a kit, or the folder is lost ({'; '.join(why)})", file=sys.stderr)
                bad += 1
            else:
                none += 1
                print(f"NO CORES {k}: the kit's plan, macro count and config.mk agree that the type has none; nothing to check")
            continue
        try:
            got = check(k, rows, cuts, wrong_list)
        except (OSError, ValueError) as e:
            print(f"UNREADABLE\t{k}\t{type(e).__name__}: {e}")
            bad += 1
            continue
        seen += len(got)
        import core_view_db
        core_view_db.warn_withdrawn(k)                  # a warning; the verdicts and the exit code stay as they are
        rest = sorted({f.stem for f in (Path(k) / "macros").glob("*.lef")} - {g[0][:-4] for g in got})
        nocover = [n for n in rest if not MEMORY.match(n)]
        open_ += len(nocover)
        wrong = [g for g in got if g[1] != "OK"]
        bad += len(wrong)
        if a.scan:
            if got or nocover:
                print("\t".join(["WRONG" if any(g[1] == "WRONG" for g in got) else "UNKNOWN" if any(g[1] == "UNKNOWN" for g in got) else "NO-CUTS" if wrong else "NOT COVERED" if nocover else "OK", Path(k).name, stage(k), "%d/%d" % (len(wrong), len(got)), made(k),
                                 ",".join(g[0][:-4] + ({"UNKNOWN": "?", "NO-CUTS": "!"}.get(g[1], "")) for g in wrong) + ("," if wrong and nocover else "") + ",".join(n + "~" for n in nocover) or "-", str(k)]), flush=True)
        else:
            for n, v, have, want, why in got:
                print(f"{v} {n} staged {have[:16]} expected {want[:16]}: {why}")
            print(f"KIT {k} stage {stage(k)}: {len(got)} views checked, {len(wrong)} not OK")
            if nocover:
                print(f"NOT COVERED {', '.join(nocover)}: nobody compared a view of this core with its database")
            if len(rest) > len(nocover):
                print(f"NOT CHECKED (memory macros): {', '.join(n for n in rest if MEMORY.match(n))}")
            import core_build_match
            core_build_match.warn_only(k, cuts=cuts)            # a warning for the reader; the exit code stays as it is
            import db_master      # the views above are FILES: a database written before a LEF changed still holds the old master (c1x t10, 12-26)
            if not a.no_db and db_master.default_odbs(db_master.base_dir(k)):
                rc = db_master.check(k)[0]
                bad += rc == 1
                dbdark += rc == 2
    if a.scan:
        print(f"END kits {len(kits)} views {seen} bad {bad} not covered {open_} unreadable folders {unread}", flush=True)
    return 1 if bad else 3 if open_ or dbdark else 0 if seen or none or a.scan else 2


if __name__ == "__main__":
    sys.exit(main())
