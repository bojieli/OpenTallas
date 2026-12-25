#!/usr/bin/env python3
"""start_clk_anchor.py START_STAGES.json --die NAME --out DIR : NOT-REAL route-only clock sinks for the die START stages.

Every START stage and every reset relay of an ot_start_stages/1 manifest owns a die clock tap port t_st_<id>__clk (start_stage_emit) whose sink, the
stage flops, is not in the route netlist (die_trial --die-cells only reserves the flop rectangles).  Without a sink the tap is a port with nothing behind
it: tapcheck_odb counts it "no instance" and the die clock route never sees its load.  This tool writes, per stage and per relay, ONE route-only anchor
instance st_<id> with a single clock input pin `clk` at the stage's clock pin site, so the tap joins by its own name (t_st_<id>__clk -> st_<id>.clk).

The anchor is a STAND-IN, NOT a cell: master OT_NOTREAL_START_STAGE_CLK_ANCHOR (CLASS BLOCK, one M7 pin, no obstruction, no timing, no power).
  * the master name carries NOTREAL: tapgate ends `TAPGATE PASS_EXCEPTED` + TAPGATE_NOT_COUNTABLE for any db that holds one, whatever flags are given;
  * the manifest says "countable": false and "real_cells": false.
It stays until the real flops (start_cells, tools/die_plan) replace it.  Generic: any die (--die only names the output), any manifest of schema
ot_start_stages/1 (stages[].id / clock_port / clock_pin_xy_um, stages[].reset_relays[].id / rect_um).

OUT/start_clk_anchor.lef   the one macro
OUT/start_clk_anchors.v    `OT_NOTREAL_START_STAGE_CLK_ANCHOR st_<id> (.clk(t_st_<id>__clk));` lines (inside module die_combo)
OUT/start_clk_anchors.tcl  place_inst lines (die frame, um)
OUT/start_clk_anchor.json  die, input sha256, counts, countable false
mk_combo_kv.py takes the directory with env OT_START_CLK_ANCHORS=DIR.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

MASTER = "OT_NOTREAL_START_STAGE_CLK_ANCHOR"
SCHEMA = "ot_start_stages/1"
W_UM, H_UM = 0.4, 0.27          # macro size; the pin spans the full width so the tap's M8 stub (0.32 um) lies over it
LEF = f"""VERSION 5.8 ;
BUSBITCHARS "[]" ;
DIVIDERCHAR "/" ;
MACRO {MASTER}
  CLASS BLOCK ;
  ORIGIN 0 0 ;
  SIZE {W_UM:.4f} BY {H_UM:.4f} ;
  SYMMETRY X Y ;
  PIN clk
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M7 ;
        RECT 0.0000 0.0300 {W_UM:.4f} {H_UM - .03:.4f} ;
    END
  END clk
END {MASTER}
END LIBRARY
"""


class AnchorError(ValueError):
    pass


def sinks(d):
    """[(instance, tap port, (x, y) um)] of every stage and relay clock pin, in manifest order"""
    if d.get("schema") != SCHEMA:
        raise AnchorError(f"schema {d.get('schema')!r}, want {SCHEMA}")
    out, seen = [], set()

    def add(ident, port, xy):
        if not re.fullmatch(r"\w+", str(ident)):
            raise AnchorError(f"id {ident!r} is not an identifier")
        if port != f"t_st_{ident}__clk":
            raise AnchorError(f"{ident}: clock port {port!r} is not t_st_{ident}__clk (the tap join is by name)")
        if ident in seen:
            raise AnchorError(f"duplicate stage/relay id {ident}")
        if xy is None or len(xy) != 2:
            raise AnchorError(f"{ident}: no clock pin xy")
        seen.add(ident)
        out.append((f"st_{ident}", port, (float(xy[0]), float(xy[1]))))
    for s in d["stages"]:
        add(s["id"], s.get("clock_port"), s.get("clock_pin_xy_um"))
        for q in s.get("reset_relays", ()):
            r = q.get("rect_um")
            add(q["id"], f"t_st_{q['id']}__clk", None if r is None else r[:2])
    if not out:
        raise AnchorError("no stage in the manifest")
    return out


def write(d, die, out, src_sha):
    ss = sinks(d)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "start_clk_anchor.lef").write_text(LEF)
    (out / "start_clk_anchors.v").write_text("".join(f"  {MASTER} {i} (.clk({p}));\n" for i, p, _ in ss))
    (out / "start_clk_anchors.tcl").write_text("".join(
        f"place_inst -name {i} -location {{{x - W_UM / 2:.3f} {y - H_UM / 2:.3f}}} -status FIRM\n" for i, _, (x, y) in ss))
    rep = dict(schema="ot_start_clk_anchor/1", die=die, master=MASTER, input_sha256=src_sha, anchors=len(ss),
               stages=len(d["stages"]), relays=len(ss) - len(d["stages"]), countable=False, real_cells=False,
               note="route-only stand-ins: replace by the real START flops before any countable run")
    (out / "start_clk_anchor.json").write_text(json.dumps(rep, indent=1) + "\n")
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("stages")
    ap.add_argument("--die", required=True, help="die name (output label only)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    raw = Path(a.stages).read_bytes()
    try:
        rep = write(json.loads(raw), a.die, a.out, hashlib.sha256(raw).hexdigest())
    except AnchorError as e:
        print("START_CLK_ANCHOR FAIL", e)
        return 1
    print("START_CLK_ANCHOR", json.dumps(rep, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
