#!/usr/bin/env python3
"""Read-only: which types of a plan the merged-DRC exact-core rules block, and why.  --mode block (default): everything
OT_MDRC_UNIDENTIFIED=block stops; one TSV row per (path, view combination).  --mode legacy: only what the stage-1 default
newly stops compared with the rules before (a database that IS identified and contradicts the core offered).

  view_blocked.py --plan PLAN.json --root SOURCE_TREE --out BLOCKED.tsv
                  [--mode block|legacy] [--views-git REPO] [--views-rev main] [--store ~/coord/signed-store]
                  [--index agidock_archive_index.json] [--record-map FILE] [--pack-list FILE] [--kit-store] [--core-list FILE]

Two paths are reported separately:
  queue  the merged-DRC record job: committed views of --views-git/--views-rev plus the signed-record store; a view is identified
         from the geometry of the bound LEF and the Liberty a parent of this plan consumes.  A type is blocked when any of its
         hard cores is unidentified (the run cannot PASS).
  kit    the kit merged-GDS gate on a kit generated from --root: <master>.odb.sha as gen_phys writes it (the bound view's own
         directories, LEF bytes; --kit-store: also the signed-record store, which only the hub has) and a core GDS (beside the
         view or in a pack) whose .gds.json names that database.  Types with a gated view and no core GDS at all are listed as
         "error-without-this-rule" (they fail before these rules).
  --core-list  "master sha256" lines of the routed databases the queue can offer (signed exports and core store); needed for the
         legacy queue path: an identified view whose database is not listed, although another build of the master is.
Nothing is written but --out.
"""
import argparse
import collections
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import merged_drc_record as MDR  # noqa: E402
import merged_gds_drc as M  # noqa: E402
import view_sources as VS  # noqa: E402


def record_map(index, extra):
    """{sign-off record sha: database sha} from the signed-export index copy (and an optional [[record, odb], ...] file)"""
    out = {}
    if index and os.path.isfile(index):
        lines = (json.loads(Path(index).read_text()).get("agidock_index_tsv") or "").splitlines()
        for ln in lines[1:]:
            f = ln.split("\t")
            if len(f) > 7 and len(f[3]) == 64:
                out[f[3]] = f[7]
    if extra:
        out.update(dict(json.loads(Path(extra).read_text())))
    return out


def libs_of(lib, master):
    out = {}
    if lib:
        for c in ("tt", "ff"):
            for name in (x % master for x in VS.LIB_NAMES[c]):
                p = Path(lib).parent / name
                if p.is_file():
                    out[c] = M.sha256_file(p)
                    break
    return out


def analyse(plan, root, queue_entries, store=None, kit_store=False, records=None, packs=None, mode="block", cores=None):
    """-> (rows, {path: Counter of type states}) ; rows = dicts of the blocking (path, view combination)"""
    types = json.loads(Path(plan).read_text())["partition_types"]
    full = lambda x: x if os.path.isabs(x) else os.path.join(root, x)
    combos = collections.OrderedDict()
    for tn, t in types.items():
        for h in t.get("hard_cores") or []:
            if h.get("lef") and not MDR.generated(h["module"]):
                combos.setdefault((h["module"], h["lef"], h.get("lib")), set()).add(tn)
    geoms = {e["lef_sha256"]: e["geom"] for e in queue_entries if e.get("geom") and e.get("lef_sha256")}
    info = {}
    for key in combos:
        m, lef, lib = key
        L, lp = full(lef), full(lib) if lib else None
        c = info[key] = dict(master=m, lef=lef, lib=lib or "", exists=os.path.isfile(L), lef_sha="", libs={})
        if not c["exists"]:
            c.update(queue="bound LEF file missing", kit="bound LEF file missing", gated=True, gds=False)
            continue
        c["lef_sha"], c["libs"] = M.sha256_file(L), libs_of(lp, m)
        parse = lambda L=L, m=m: VS.geom_of_lef(open(L).read(), m)
        geom = geoms.get(c["lef_sha"]) or parse
        res = VS.resolve(m, queue_entries, c["libs"], geom)
        c["queue_odb"] = res["odb"] or ""
        if mode == "block":
            c["queue"] = "" if res["odb"] else res["why"]
        else:                                    # legacy: only an identified database that cannot be offered stops a run
            have = (cores or {}).get(m) or set()
            c["queue"] = ("identified database %s is neither exported nor stored (other builds of the master are)" % res["odb"][:16]
                          if res["odb"] and have and res["odb"] not in have else "")
        views = [(m, L)] + ([(m, lp)] if lp else [])
        entries = VS.view_dir_entries(views)
        if kit_store and store:
            entries = VS.with_store(entries, [m], store)
            VS.resolve_index(entries, records or {})
        res = VS.resolve(m, entries, c["libs"], None, c["lef_sha"])
        want = res["odb"] if res["odb"] and res["match"] == "LEF bytes" else None
        c["gated"] = M.needs_gate(L)
        stem = L[:-4]
        beside = os.path.isfile(stem + ".gds") or os.path.isfile(stem + ".gds.gz")
        name = "%s__%s" % (m, c["lef_sha"][:12])
        metas = []
        if beside:
            metas.append(M._gds_meta(stem + ".gds"))
        pack = [M._gds_meta(d / (name + ".gds")) for d in M.pack_dirs() if (d / (name + ".gds")).is_file()]
        pack += (packs or {}).get(name, [])
        metas += pack
        c["gds"] = bool(beside or pack)
        c["kit"] = ""
        if c["gds"]:
            cands = []
            for x in metas:
                db = str(x.get("db_sha256") or "")
                cands.append(("core.gds", x, db if re.fullmatch(r"[0-9a-f]{64}", db) else None))
            pick = M.pick_core(cands, c["lef_sha"], want, res["why"] or res["match"], mode == "legacy")
            if pick["core"] is None:
                other = sorted({d[:16] for _, _, d in cands if d})
                if not want:
                    c["kit"] = "view names no source database by LEF bytes: %s" % (res["why"] or res["match"])
                elif other:
                    c["kit"] = "core GDS cut from %s but the view from %s" % (",".join(other), want[:16])
                else:
                    c["kit"] = "core GDS names no database for these LEF bytes (view from %s)" % want[:16]
    state = dict(queue=collections.Counter(), kit=collections.Counter())
    rows = collections.OrderedDict()
    by_type = {tn: [k for k in combos if tn in combos[k]] for tn in types}
    for tn, keys in by_type.items():
        bad = [k for k in keys if info[k]["queue"]]
        state["queue"]["blocked" if bad else "ok" if keys else "no hard core"] += 1
        for k in bad:
            rows.setdefault(("queue", k, info[k]["queue"]), set()).add(tn)
        if not any(info[k]["gated"] for k in keys):
            state["kit"]["not required"] += 1
            continue
        missing = [k for k in keys if info[k]["gated"] and not info[k]["gds"]]
        bad = [k for k in keys if info[k]["kit"]]
        state["kit"]["error-without-this-rule (gated view, no core GDS)" if missing else "blocked" if bad else "ok"] += 1
        for k in missing:
            rows.setdefault(("kit-no-gds", k, "gated view without any core GDS"), set()).add(tn)
        if not missing:
            for k in bad:
                rows.setdefault(("kit", k, info[k]["kit"]), set()).add(tn)
    out = [dict(path=p, master=info[k]["master"], lef_sha=info[k]["lef_sha"], tt=info[k]["libs"].get("tt", ""),
                ff=info[k]["libs"].get("ff", ""), reason=re.sub(r"\s+", " ", why), ntypes=len(ts), lef=info[k]["lef"],
                lib=info[k]["lib"], example=sorted(ts)[0]) for (p, k, why), ts in rows.items()]
    out.sort(key=lambda r: (r["path"], -r["ntypes"], r["master"]))
    return out, state


COLUMNS = ("path", "master", "lef_sha", "tt", "ff", "reason", "ntypes", "lef", "lib", "example")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--root", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--views-git", default="/srv/opentallas-scratch2/git/OpenTallas.git")
    ap.add_argument("--views-rev", default="main")
    ap.add_argument("--store", default="~/coord/signed-store")
    ap.add_argument("--index", default=os.path.expanduser("~/.local/state/fleet-viz/agidock_archive_index.json"))
    ap.add_argument("--record-map", help="json [[record sha, odb sha], ...] (e.g. of the signed-export sign-off files)")
    ap.add_argument("--pack-list", help='json lines [key, db_sha256, view_lef_sha256, host]: core GDS packs of other hosts')
    ap.add_argument("--kit-store", action="store_true", help="kit path as generated on the hub (signed-record store present)")
    ap.add_argument("--mode", choices=("block", "legacy"), default="block")
    ap.add_argument("--core-list", help='"master sha256" lines: databases exported or stored (legacy queue path)')
    a = ap.parse_args(argv)
    types = json.loads(Path(a.plan).read_text())["partition_types"]
    masters = sorted({h["module"] for t in types.values() for h in t.get("hard_cores") or [] if not MDR.generated(h["module"])})
    records = record_map(a.index, a.record_map)
    entries, commit = VS.scan_git(a.views_git, a.views_rev, masters)
    if a.store and os.path.isdir(os.path.expanduser(a.store)):
        VS.resolve_store(entries, a.store)
        entries += VS.scan_store_once(a.store, masters)
    VS.resolve_index(entries, records)
    packs = {}
    if a.pack_list:
        for line in Path(a.pack_list).read_text().splitlines():
            k, db, vl, _ = json.loads(line)
            packs.setdefault(k, []).append(dict(db_sha256=db, view_lef_sha256=vl))
    cores = {}
    for line in Path(a.core_list).read_text().splitlines() if a.core_list else []:
        m, sha = line.split()[:2]
        cores.setdefault(m, set()).add(sha)
    rows, state = analyse(a.plan, os.path.abspath(a.root), entries, a.store, a.kit_store, records, packs, a.mode, cores)
    if a.mode == "legacy":                       # "blocked" = newly blocked against the rules before
        for c in state.values():
            c["newly blocked"] = c.pop("blocked", 0)
    head = ["# view_blocked.py mode=%s core_list=%d plan=%s sha256=%s root=%s views=%s@%s store=%s kit_store=%s records=%d" % (
        a.mode, len(cores), a.plan, M.sha256_file(a.plan)[:12], a.root, a.views_git, commit[:12], a.store, a.kit_store, len(records))]
    for p in ("queue", "kit"):
        line = "# %s types %d: %s" % (p, len(types), json.dumps(state[p], sort_keys=True))
        head.append(line)
        print(line[2:])
    Path(a.out).write_text("\n".join(head + ["\t".join(COLUMNS)] + ["\t".join(str(r[c]) for c in COLUMNS) for r in rows]) + "\n")
    print("rows", len(rows), "->", a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
