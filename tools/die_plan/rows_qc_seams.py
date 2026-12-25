#!/usr/bin/env python3
"""QC-SEAMS row (12-05): parent seam repair knobs of the QC die.  Idempotent; 0 cycles, 0 flops, no netlist change.

  rows_qc_seams.py PLAN_IN PLAN_OUT REPORT [--tree ROOT] [--tools-tree ROOT] [--main-tools DIR] [--no-tools]

(1) clock.ring_hold.monitor_write_edge = "fall" + monitor_edge_types (8 types whose u_cland_monitor_<i> status pins fail
    parent FF hold, worst -139.3 ps): kit constraints time them on fclk_in_cland_dn_<i>, the ring writes on the falling edge.
(2) clock.hold_demand source "die_sta": per-bit receiver hold obligation measured by the per-bit ILM die STA of r002p on the
    REAL DIECLK inverter die clock (slw_hc3 b_hw_i, slw_fe_v1__clfe325744__cldb4efe33) plus every negative arst_n / start_i group
    of the real-tree receipt (deficit + 2 ps; 17 receiver types); file + gate json installed by path + sha256.  A plan that
    carries the ideal-clock file of qc_seams_1205 is upgraded.
(3) tool hunks: the opt-in monitor code of main 54d66ea8db9 in the tree's tools/die_plan (clock_landings.py,
    landing_contract.py, schema.py), applied by text; a tree that already has it is left alone.
NOT in this row: ring_write_rise of the 6 stm types (LATCH-FLOP K2; waits on its RTL phase controls).
intended_drops: none.  Refuses (exit 1, nothing written) on a plan with a different hold_demand or no ring_hold."""
import argparse
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[1] / "physical/die_plan/qwen_compute/qc_seams_1206"
REL = "qc_seams_1206"
# demand files this row replaced: a plan that carries one of them is upgraded, any other hold_demand is a conflict
SUPERSEDED = {"141f4a39b2e4c8c1e4e57e3335d95639fa6fccc84cd2b6ffa8e2d3ae37912d94": "ideal-clock sizing 12-05 (cd809c53998, qc_seams_1205)"}
MON_TYPES = ["coll_ftc", "sle_st_a_v1__cl67389ecd", "sle_st_a_v1__cl989804f6__cl18eece69",
             "sle_st_a_v2__pv30dda31f__pvd2ec7769", "slw_sc_v2", "slw_st_a_v1__clb036e152",
             "slw_st_a_v1__clfc5867a6__pvdf8e5ca4", "slw_st_a_v1__clfc5867a6__pvf82a6c28"]


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def edit_plan(plan):
    ck = plan.setdefault("clock", {})
    rh = ck.get("ring_hold")
    if rh is None:
        raise ValueError("plan has no clock.ring_hold")
    got, want = rh.get("monitor_edge_types"), sorted(MON_TYPES)
    if rh.get("monitor_write_edge") not in (None, "fall") or (got is not None and sorted(got) != want):
        raise ValueError(f"clock.ring_hold already carries another monitor edge: {rh.get('monitor_write_edge')} {got}")
    changed = rh.get("monitor_write_edge") != "fall"
    rh["monitor_write_edge"], rh["monitor_edge_types"] = "fall", want
    hd = dict(source="die_sta", file=f"{REL}/hold_demand_die_sta.json", sha256=sha256(SRC / "hold_demand_die_sta.json"),
              gate_json_sha256=sha256(SRC / "gate.json"),
              tool_sha256=json.loads((SRC / "hold_demand_die_sta.json").read_text())["provenance"]["tool_sha256"])
    cur = ck.get("hold_demand")
    if cur is not None and cur != hd and cur.get("sha256") not in SUPERSEDED:
        raise ValueError(f"plan already carries a different clock.hold_demand: {cur}")
    ck["hold_demand"] = hd
    return changed or cur != hd, hd


def install(root):
    """demand file + gate json next to the plan of record (hold_demand.file is relative to the plan's directory)."""
    out = {}
    for n in ("hold_demand_die_sta.json", "gate.json"):
        dst = Path(root) / "physical/die_plan/qwen_compute/plan_of_record" / REL / n
        if dst.exists():
            if sha256(dst) != sha256(SRC / n):
                raise ValueError(f"{dst} exists with other bytes; not overwritten")
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            tmp = dst.with_name(dst.name + ".tmp")
            shutil.copyfile(SRC / n, tmp)
            os.replace(tmp, dst)
        out[n] = str(dst)
    return out


def _sub(s, old, new, what):
    if s.count(old) != 1:
        raise ValueError(f"tool hunk {what}: anchor found {s.count(old)}x")
    return s.replace(old, new)


def tool_hunks(tools_dir, main_tools=None):
    """apply main's monitor hunks to TOOLS_DIR (tools/die_plan of a tree) by text; -> list of files changed."""
    # main_tools: tools/die_plan of a checkout that already carries the monitor code (12-06: a gate that runs a staged copy of this
    # script has no clock_landings.py beside it -> [Errno 2] -> REFUSED -> "no plan written"; r002u NOT-READY since 02:02)
    main = Path(main_tools) if main_tools else HERE
    for need in ("clock_landings.py", "landing_contract.py"):
        if not (main / need).is_file():
            raise ValueError(f"{main / need} missing: give --main-tools <tools/die_plan of a main checkout>")
    done = []

    def rw(name, fn):
        p = Path(tools_dir) / name
        s = p.read_text()
        t = fn(s)
        if t != s:
            tmp = p.with_name(p.name + ".tmp")
            tmp.write_text(t)
            os.chmod(tmp, 0o644)
            os.replace(tmp, p)
            done.append(name)

    mc = (main / "clock_landings.py").read_text()
    fn_txt = mc[mc.index("def ring_monitor_edge"):mc.index("def ring_read_lockup")]

    def cl(s):
        if "def ring_monitor_edge" in s:
            return s
        s = _sub(s, "class LandingError(ValueError)", fn_txt + "class LandingError(ValueError)", "clock_landings fn")
        a = 'logic += [f"    wire [1:0] cland_dn_word_{i};",'
        s = _sub(s, a, 'mon_p = ", .WNEG(1)" if "fall" in (ring_monitor_edge(self.plan, key),\n'
                       '                                                       ring_monitor_edge(self.plan, tn)) else ""   # QC-SEAMS 12-05\n'
                       + " " * 20 + a, "clock_landings emit")
        return _sub(s, "ot_dp_clk_landing #(.W(2)) u_cland_monitor_{i} (", "ot_dp_clk_landing #(.W(2){mon_p}) u_cland_monitor_{i} (",
                    "clock_landings ring")

    def lc(s):
        if "def monitor_input_ports" in s:
            return s
        ml = (main / "landing_contract.py").read_text()
        mfn = ml[ml.index("def monitor_input_ports"):ml.index("def ring_fall_clocks")]
        s = _sub(s, "        out.append((ck,sel))\n    return out\n", "        out.append((ck,sel))\n    return out+monitor_input_ports(P,tn,pins)\n\n\n" + mfn.rstrip() + "\n",
                 "landing_contract ports") if False else s
        old = "        out.append((ck,sel))\n    return out\n"
        s = _sub(s, old, "        out.append((ck,sel))\n    return out+monitor_input_ports(P,tn,pins)\n\n\n" + mfn.rstrip() + "\n", "landing_contract ports")
        old = ('    if not CL.ring_write_fall({"clock":P.clock},tn):return set()\n    return {ck for ck,_sel in ring_input_ports(P,tn)}\n')
        new = ('    mon={ck for ck,_sel in monitor_input_ports(P,tn)}\n'
               '    data={ck for ck,_sel in ring_input_ports(P,tn)}-mon if CL.ring_write_fall({"clock":P.clock},tn) else set()\n'
               '    return data|(mon if CL.ring_monitor_edge({"clock":P.clock},tn)=="fall" else set())\n')
        return _sub(s, old, new, "landing_contract fall")

    def sc(s):
        if "monitor_write_edge" in s:
            return s
        a = '"write_fall_types": {"type": "array", "items": {"type": "string"}},'
        return _sub(s, a, a + '\n                                         "monitor_write_edge": {"enum": ["rise", "fall"]},\n'
                    '                                         "monitor_edge_types": {"type": "array", "items": {"type": "string"}},', "schema")
    def gp(s):
        if "bit -1 = a scalar port" in s:
            return s
        old = 'g.setdefault(round(base(bus) - float(dem), 4), []).append(f"{bus}[{int(bit)}]")'
        new = ('g.setdefault(round(base(bus) - float(dem), 4), []).append(\n'
               '                    bus if int(bit) < 0 else f"{bus}[{int(bit)}]")     # bit -1 = a scalar port (reset wavefront)')
        return _sub(s, old, new, "gen_phys")

    rw("gen_phys.py", gp)
    rw("clock_landings.py", cl)
    rw("landing_contract.py", lc)
    rw("schema.py", sc)
    return done


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("plan_in"); ap.add_argument("plan_out"); ap.add_argument("report")
    ap.add_argument("--tree"); ap.add_argument("--tools-tree"); ap.add_argument("--main-tools"); ap.add_argument("--no-tools", action="store_true")
    a = ap.parse_args(argv)
    plan = json.loads(Path(a.plan_in).read_text())
    try:
        changed, hd = edit_plan(plan)
        root = a.tree or next((p for q in (a.plan_in, a.plan_out) for p in Path(q).resolve().parents
                               if (p / "physical/die_plan/qwen_compute").is_dir()), None)
        if root is None:
            raise ValueError("no tree root (give --tree)")
        files = install(root)
        tools = [] if a.no_tools else tool_hunks(Path(a.tools_tree or root) / "tools/die_plan", a.main_tools)
    except (ValueError, OSError) as ex:
        print(f"rows_qc_seams: REFUSED: {ex}", file=sys.stderr)
        return 1
    Path(a.plan_out).write_text(json.dumps(plan, indent=1) + "\n")
    Path(a.report).write_text(json.dumps(dict(row="QC-SEAMS-1205", changed=changed, monitor_types=MON_TYPES, hold_demand=hd,
                                              installed=files, tool_files_changed=tools, intended_drops=[], cycles=0, flops=0), indent=1) + "\n")
    print(f"rows_qc_seams: monitor_write_edge fall on {len(MON_TYPES)} types, hold_demand bound, tool files changed {tools}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
