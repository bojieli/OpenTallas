#!/usr/bin/env python3
"""PAIR-ELASTIC row C-PAIR-ELASTIC (2026-12-06, owner: latency-insensitive hardware is primary; flops are free).

Enables the latency-insensitive receive of the QC <-> KV pair link on the die whose plan it is given: the plan type
that holds the die's D2D master (KV qwen_kvsys: module kv3_sys_c_part, master qkd_d2d_static_sfm; compute qwen_compute:
module qfd_qc_glue_part, master qfd_d2d_static_ovl_sf7_obs1) gets the Verilog define OT_PAIR_ELASTIC.  With it the
master's slot control receives through rtl/qwen_sys/split_20261014/ot_qwen_slot_land.sv (a slot-addressed landing
store: 16 entries, 8,886 flops): a frame is accepted on its own header whenever it arrives and the RX calendar event is
the READ date, so the pair no longer depends on the exact package edge count or on either die's link register depth.
0 added data cycles on the die (rx_v / rx_flit keep their cycle); no port, lane, station or latency entry changes.

The row carries intent only:
  * verilog_defines += OT_PAIR_ELASTIC on the master's type (the kit of that type: synth, RTL lint, LEC gold);
  * --asbuilt AB.json: defines += OT_PAIR_ELASTIC in the as-built manifest (edited in place).  The master is DISSOLVED
    into its partition, and the bind elaborates dissolved bodies with the die-wide as-built defines only
    (type_define_effect: a type-only request on a dissolved body is BIND_IGNORED).  Only the pair master's slot control
    reads the macro, so die-wide is exact; with it the bind and every kit see the same design (DIE_WIDE);
    the landing module is under rtl/, an rtl_root of both as-built manifests, so the source resolver finds it;
  * cells += the landing store's mapped cell count (the type's density / tap pricing sees it);
  * a note.
What the row does NOT do (the co-bind step does, both dies together):
  * the pair image must be COMPILED WITH LINK SLACK: recipe OT_KV_LINK_PHY = as-built hop + S (tools/die_plan/
    kv_pair_pins/pair_recipe_elastic.json, S = 5: benched package -2..+3), CAL_OFS as derived; `rows_pair_elastic.py
    recipe BASE OUT --slack S` writes that recipe from the exact one;
  * the gate is tools/diecomp/pair_link_latency.py check --elastic (both arrival margins >= 0), not the exact check;
  * BOTH dies take the define in the same cut (a die without it still needs exact arrival on its own receive side).
Fallback = this row not applied: the exact package-0 image (LINK_PHY 6 / CAL_OFS -7) stays valid as is.

usage: rows_pair_elastic.py IN OUT REPORT [--asbuilt AB.json] [--off]
       rows_pair_elastic.py recipe BASE_RECIPE OUT_RECIPE [--slack 5]"""
import json
import os
import sys
from pathlib import Path

DEFINE = "OT_PAIR_ELASTIC"
LAND_FILE = "rtl/qwen_sys/split_20261014/ot_qwen_slot_land.sv"
ENTRIES, FLOPS = 16, 8886                        # results/rtl/pair_elastic_1206/landing_store_yosys_stat.txt (D=16)
CELLS = 19000                                    # same record: 18,783 generic cells (flops + read mux + compare), rounded up
SLACK = 5                                        # results/rtl/pair_elastic_1206/linked_bound_cases.tsv: package -2..+3 pass
MASTERS = {"kv3_sys_c_part": ("qwen_kvsys", "qkd_d2d_static_sfm"),
           "qfd_qc_glue_part": ("qwen_compute", "qfd_d2d_static_ovl_sf7_obs1")}


def conflict(msg):
    raise SystemExit("conflict: " + msg)


def apply(raw, off=False):
    """plan dict (edited in place) -> report dict"""
    hits = [(tn, t) for tn, t in (raw.get("partition_types") or {}).items()
            if isinstance(t, dict) and t.get("module") in MASTERS]
    if len(hits) != 1:
        conflict(f"expected ONE pair-master type (module in {sorted(MASTERS)}), found {[h[0] for h in hits]}")
    tn, t = hits[0]
    die, master = MASTERS[t["module"]]
    name = (raw.get("die") or {}).get("name")
    if name not in (None, die):
        conflict(f"type {tn} ({t['module']}) belongs to {die}, the plan is {name}")
    vd = t.setdefault("verilog_defines", [])
    if not isinstance(vd, list):
        conflict(f"{tn}.verilog_defines is not a list")
    had = DEFINE in vd
    if off:
        if not had:
            conflict(f"{tn}: {DEFINE} is not set")
        vd.remove(DEFINE)
        if isinstance(t.get("cells"), int):
            t["cells"] -= CELLS
    else:
        if had:
            conflict(f"{tn}: {DEFINE} already set")
        vd.append(DEFINE)
        if isinstance(t.get("cells"), int):
            t["cells"] += CELLS
        t["note"] = (str(t.get("note") or "") + " | C-PAIR-ELASTIC 12-06: latency-insensitive pair-link receive "
                     f"({DEFINE}: {master} slot control receives through ot_qwen_slot_land, {ENTRIES} entries, "
                     f"{FLOPS} flops, 0 data cycles; pair image compiled with link slack, check --elastic)").lstrip(" |")
    return dict(schema="opentallas.row.pair_elastic.v1", die=die, type=tn, module=t["module"], master=master,
                define=DEFINE, state="off" if off else "on", cells_delta=(-CELLS if off else CELLS),
                landing_store=dict(file=LAND_FILE, entries=ENTRIES, flops=FLOPS),
                cobind_requirements=[
                    f"both dies carry {DEFINE} in the same cut",
                    f"pair image compiled with OT_KV_LINK_PHY = as-built hop + {SLACK} (pair_recipe_elastic.json), CAL_OFS as derived",
                    "tools/diecomp/pair_link_latency.py check --elastic PASS on both binds (replaces the exact check)",
                    "one QC glue rebuild and one kv3_sys_c rebuild (the define changes their logic)"],
                fallback="row not applied: exact package-0 image, LINK_PHY 6 / CAL_OFS -7")


def apply_asbuilt(ab, off=False):
    """as-built manifest dict (edited in place): the die-wide define the bind elab and the kits read"""
    d = ab.setdefault("defines", [])
    if not isinstance(d, list):
        conflict("asbuilt defines is not a list")
    names = [str(x).removeprefix("-D") for x in d]
    if off:
        if DEFINE not in names:
            conflict(f"asbuilt defines: {DEFINE} is not set")
        del d[names.index(DEFINE)]
    else:
        if DEFINE in names:
            conflict(f"asbuilt defines: {DEFINE} already set")
        d.append(DEFINE)
    return list(d)


def elastic_recipe(base, slack=SLACK):
    """the exact pair recipe -> the same recipe compiled with SLACK edges of link slack"""
    r = json.loads(json.dumps(base))
    env = r.get("env") or {}
    if "OT_KV_LINK_PHY" not in env:
        conflict("recipe has no env OT_KV_LINK_PHY")
    if (r.get("elastic") or {}).get("slack") is not None:
        conflict("recipe is already an elastic recipe")
    exact = int(env["OT_KV_LINK_PHY"])
    env["OT_KV_LINK_PHY"] = str(exact + int(slack))
    r["elastic"] = dict(define=DEFINE, as_built_link_phy=exact, slack=int(slack),
                        note="PAIR-ELASTIC: link latency compiled as an UPPER BOUND; both dies must carry the define; "
                             "gate = pair_link_latency.py check --elastic")
    return r


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if a and a[0] == "recipe":
        slack = SLACK
        if "--slack" in a:
            i = a.index("--slack"); slack = int(a[i + 1]); del a[i:i + 2]
        if len(a) != 3:
            raise SystemExit(__doc__)
        Path(a[2]).write_text(json.dumps(elastic_recipe(json.loads(Path(a[1]).read_text()), slack), indent=1) + "\n")
        return 0
    off = "--off" in a
    a = [x for x in a if x != "--off"]
    abp = None
    if "--asbuilt" in a:
        i = a.index("--asbuilt"); abp = Path(a[i + 1]); del a[i:i + 2]
    if len(a) != 3:
        raise SystemExit(__doc__)
    raw = json.loads(Path(a[0]).read_text())
    rep = apply(raw, off)
    if abp is not None:
        ab = json.loads(abp.read_text())
        rep["asbuilt"] = dict(path=str(abp), defines=apply_asbuilt(ab, off))
        # tmp + os.replace writes a NEW inode (the tree file is read-only and may be a shared link; under --cow the
        # overlay shows the lower link count): never write through the existing file
        real = Path(os.path.realpath(abp))
        tmp = real.with_name(real.name + f".pair-elastic-{os.getpid()}.tmp")
        tmp.write_text(json.dumps(ab, indent=1) + "\n")
        os.replace(tmp, real)
    else:
        rep["asbuilt"] = None
        rep["warning"] = ("no --asbuilt: the bind elaborates the dissolved master WITHOUT the define (BIND_IGNORED) "
                          "unless the as-built manifest carries it")
    Path(a[1]).write_text(json.dumps(raw, indent=1) + "\n")
    Path(a[2]).write_text(json.dumps(rep, indent=1) + "\n")
    print(f"C-PAIR-ELASTIC {rep['die']} {rep['type']}: {DEFINE} {rep['state']}, cells {rep['cells_delta']:+d}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
