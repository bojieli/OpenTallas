#!/usr/bin/env python3
"""START order simulation of a solved die START provider against the bind it serves (S81-START-PROVIDER 12-22).

The generated provider RTL (start_stages.sv of start_tree_resolve: ot_die_start_stages) is simulated with the real
landing modules (rtl/common/ot_dp_clk_landing_ca.sv), every stage and reset relay on a clock with the MEASURED rise /
fall arrival of its tap (a stage's own built tap when the proof has it, else the nearest built tap of its site), every
part START input captured by the part's own origin (ot_dp_landing_origin_s, strap form: EDGE_FALL = the bound strap,
PAD 0) on the measured arrival of the part's tap next to its START pin.  Nothing is taken from the solver's cycle
arithmetic: the origin of a part is the index of the clock edge at which its `start` rises in the simulation.

Checked per corner and per START wire delay (--wire-ps, default 0 and the clean distance 83.9 ps):
  ORDER    every counted crossing and every intra-region relay of the sidecar: N_dst - N_src == sched_lat - K - 1 - FREG
           (relay: == stages) on the SIMULATED origins; every part of the bind started.
  RESET    at the edge a stage (or part) first samples its parent's START high, its raw reset has been released for
           at least --reset-guard cycles (default 3 = the synchroniser depth), so no stage can lose the START edge.
  STABLE   the origins do not move between the wire delays (no stage samples inside its boundary window).
Exit 0 only when all hold on every corner.  The wire delay is a uniform transport delay on every START hop: it is not
a routed-wire timing (that is the die STA's start-port recheck); it shows that the result holds across the clean window.

  start_order_sim.py --stages start_stages.json --provider-sv start_stages.sv --sidecar SIDE --plan PLAN
                     --arr TT=tap_arrivals_TT.json [--arr FF=...] --rtl REPO/rtl/common/ot_dp_clk_landing_ca.sv --out DIR
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import start_tree_resolve as R  # noqa: E402

T = R.T_PS
SCHEMA = "ot_start_order_sim/1"


class SimError(ValueError):
    pass


NEEDED = ("ot_dp_landing_origin", "ot_dp_landing_origin_s", "ot_dp_origin_export_ff", "ot_dp_landing_root")


def landing_modules(texts):
    """the exact source text of the landing modules the provider and the part origins instantiate, cut out of the RTL
    files (the whole file needs a simulator with elaboration system tasks; these four modules do not)"""
    out = []
    for name in NEEDED:
        got = [m.group(0) for t in texts for m in re.finditer(r"(?ms)^module " + name + r"\b.*?^endmodule\b", t)]
        if len(got) != 1:
            raise SimError(f"landing module {name}: {len(got)} definitions in the given RTL")
        out.append(got[0])
    return "\n".join(out) + "\n"


def ident(x):
    return re.sub(r"\W", "_", x)


def clock(name, rise, fall):
    """a free-running clock whose rising edges are at rise + kT and falling edges at T/2 + fall + kT"""
    hi = T / 2 + fall - rise
    if not 0 < hi < T:
        raise SimError(f"clock {name}: fall arrival {fall} is not within a period of the rise arrival {rise}")
    return [f"  reg {name} = 1'b0;",
            f"  initial begin #({rise:.3f}); forever begin {name} = 1'b1; #({hi:.3f}); {name} = 1'b0; #({T - hi:.3f}); end end"]


def testbench(doc, part_fall, part_arr, stage_arr, relay_arr, reset_arr, wire_ps, guard, cycles, rrelay=True):
    """-> Verilog text.  part_arr {part: (rise, fall)}, stage_arr {stage id: (rise, fall)}, relay_arr {relay id: ...},
    reset_arr {reset port: clock rise arrival at its source}"""
    v = ["`timescale 1ps/1fs", "module tb;"]
    st = doc["stages"]
    by = {s["id"]: s for s in st}
    for s in st:
        v += clock(s["clock_port"], *stage_arr[s["id"]])
        for r in s.get("reset_relays", ()):
            v += clock(f"t_st_{r['id']}__clk", *relay_arr[r["id"]])
    rel = {}
    for s in st:
        rel[s["reset_port"]] = max(rel.get(s["reset_port"], 0), int(s["reset_source"]["raw_release"]))
    for port, cyc in sorted(rel.items()):
        # the source is a registered output: it changes a clk->q after the source clock edge of its release cycle
        v += [f"  reg {port} = 1'b0;", f"  initial #({cyc * T + reset_arr[port] + 30.0:.3f}) {port} = 1'b1;"]
    last = max(rel.values())
    outs = {}
    for o in doc["die_outputs"]:
        if "logical_net" not in o:
            outs[o["dst_part"]] = o
    for q, o in sorted(outs.items()):
        v.append(f"  wire {o['net']};")
    ports = sorted(rel) + [s["clock_port"] for s in st] + [f"t_st_{r['id']}__clk" for s in st for r in s.get("reset_relays", ())] \
        + [o["net"] for o in outs.values()]
    v.append("  ot_die_start_stages dut (" + ", ".join(f".{p}({p})" for p in ports) + ");")
    # parts: their own origin (strap form), raw reset released with the latest die reset (the part's own release is earlier)
    for q, o in sorted(outs.items()):
        n = ident(q)
        r, f = part_arr[q]
        v += clock(f"pc_{n}", r, f)
        v += [f"  reg pr_{n} = 1'b0;", f"  initial #({last * T + r + 30.0:.3f}) pr_{n} = 1'b1;",
              f"  wire #({wire_ps:.3f}) pd_{n} = {o['net']};", f"  wire ps_{n};",
              f"  ot_dp_landing_origin_s #(.PADW(1)) u_p_{n} (.clk(pc_{n}), .rst_raw_n(pr_{n}), .p_start(pd_{n}), "
              f".strap_efall(1'b{int(bool(part_fall[q]))}), .strap_pad(1'b0), .start(ps_{n}), .start_d());",
              f"  reg pg_{n} = 1'b0; real pt_{n} = 0;",
              f"  always @(posedge pr_{n}) pt_{n} = $realtime;",
              f"  always @(posedge pc_{n}) if (ps_{n} && !pg_{n}) begin pg_{n} <= 1'b1; "
              f"$display(\"ORIGIN {q} %0d\", $rtoi(($realtime - {r:.3f}) / {T} + 0.5)); end",
              f"  always @(posedge pd_{n}) if (!pr_{n} || $realtime - pt_{n} < {guard * T:.3f}) $display(\"RESET_LATE part {q}\");"]
    # stages: reset released `guard` cycles before the parent's START reaches them
    for s in st:
        i = s["id"]
        rst = f"dut.rrly_{s['reset_relays'][-1]['id']}" if s.get("reset_relays") else s["reset_port"]
        v += [f"  real rt_{i} = 0;", f"  always @(posedge {rst}) rt_{i} = $realtime;"]
        if s["root"]:
            v.append(f"  always @(posedge dut.st_{i}_start) $display(\"ROOT {i} %0d\", $rtoi(($realtime - {stage_arr[i][0]:.3f}) / {T}));")
            continue
        p = by[next(x["id"] for x in st if x["region"] == s["parent"])]
        v.append(f"  always @(posedge dut.st_{p['id']}_start) if (!{rst} || $realtime - rt_{i} < {guard * T:.3f}) "
                 f"$display(\"RESET_LATE stage {i}\");")
    v += [f"  initial begin #({cycles * T:.3f}); $display(\"SIM_END\"); $finish; end", "endmodule"]
    if rrelay:      # the die reset relay is generated RTL (gen_rtl.py): a plain flop, no reset
        v += ["module ot_dp_rrelay (input wire clk, input wire d, output reg q);", "    always @(posedge clk) q <= d;", "endmodule"]
    return "\n".join(v + [""])


def cycles_needed(doc):
    """a bound on the run: latest reset + root SETTLE + every stage's synchroniser and PAD on the deepest path"""
    by = {s["region"]: s for s in doc["stages"]}
    depth = {}

    def d(x):
        if x not in depth:
            s = by[x]
            depth[x] = 0 if s["parent"] is None else d(s["parent"]) + 4 + int(s["pad"])
        return depth[x]
    sys.setrecursionlimit(max(sys.getrecursionlimit(), 20000))
    rel = max(int(s["reset_source"]["raw_release"]) + len(s.get("reset_relays", ())) for s in doc["stages"])
    return rel + int(doc["root_settle"]) + max(d(x) for x in by) + 40


def judge(side, runs):
    """runs {(corner, wire_ps): simulator stdout}.  -> report (verdict PASS only when ORDER, RESET and STABLE hold)"""
    parts = sorted(x for x in side["count_aligned"]["regions"] if not x.startswith("st:"))
    rows, origins = [], {}
    for (corner, wire), text in sorted(runs.items()):
        got = {m.group(1): int(m.group(2)) for m in re.finditer(r"^ORIGIN (\S+) (-?\d+)$", text, re.M)}
        late = sorted(set(re.findall(r"^RESET_LATE (.+)$", text, re.M)))
        missing = sorted(set(parts) - set(got))
        broken = R.ring_verify(side, got)
        ended = "SIM_END" in text
        origins[corner, wire] = got
        rows.append(dict(corner=corner, wire_ps=wire, parts=len(parts), started=len(got) - len(set(got) - set(parts)),
                         not_started=len(missing), first_not_started=missing[:5], identities=len(R.ring_edges(side)),
                         identity_failures=len(broken), first_failures=broken[:5], reset_late=len(late),
                         first_reset_late=late[:5], sim_ended=ended,
                         origin_min_max=[min(got.values()), max(got.values())] if got else None,
                         verdict="PASS" if ended and not missing and not broken and not late else "FAIL"))
    unstable = {}
    for corner in sorted({c for c, _ in runs}):
        ws = sorted(w for c, w in runs if c == corner)
        base = origins[corner, ws[0]]
        moved = sorted(q for w in ws[1:] for q in set(base) | set(origins[corner, w])
                       if base.get(q) != origins[corner, w].get(q))
        unstable[corner] = sorted(set(moved))
    ok = bool(rows) and all(r["verdict"] == "PASS" for r in rows) and not any(unstable.values())
    return dict(schema=SCHEMA, verdict="PASS" if ok else "FAIL", runs=rows,
                unstable_between_wire_delays={c: dict(parts=len(v), first=v[:5]) for c, v in unstable.items()},
                scope="generated provider RTL + real landing modules on measured clock arrivals; uniform START wire "
                      "delay, not routed-wire timing")


def run(a):
    import schema as S
    import start_provider_plan as SP
    doc = json.loads(Path(a.stages).read_text())
    side = json.loads(Path(a.sidecar).read_text())
    P = S.Plan(S.load(Path(a.plan)), Path(a.plan))
    reg = side["count_aligned"]["regions"]
    parts = sorted(o["dst_part"] for o in doc["die_outputs"] if "logical_net" not in o)
    pins = {q: tuple(SP.pin_rect(P, q, R.PIN_IN)[:2]) for q in parts}
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    runs = {}
    rtl = out / "landing_modules.sv"
    rtl.write_text(landing_modules([Path(f).read_text() for f in a.rtl]))
    wires = [float(w) for w in (a.wire_ps or [0.0, R.CLEAN_PS])]
    n = cycles_needed(doc)
    for x in a.arr:
        corner, f = x.split("=", 1)
        arr = R.Arrivals(json.loads(Path(f).read_text()))

        def at(xy, tap=None):
            return (arr.port[tap] if tap in arr.port else arr.near(xy))[2:4]
        stage_arr = {s["id"]: at(R.centre(s["rect_um"]), s["clock_port"]) for s in doc["stages"]}
        relay_arr = {r["id"]: at(R.centre(r["rect_um"]), f"t_st_{r['id']}__clk")
                     for s in doc["stages"] for r in s.get("reset_relays", ())}
        reset_arr = {}
        for s in doc["stages"]:
            src = s["reset_source"]
            xy = (SP.wavefront_pin_rect if src.get("wavefront") else SP.pin_rect)(P, src["part"], src["port"])[:2]
            reset_arr[s["reset_port"]] = arr.near(xy)[2]
        part_arr = {q: arr.of_part(q, pins[q])[2:4] for q in parts}
        part_fall = {q: bool(reg[q]["edge_fall"]) for q in parts}
        for w in wires:
            tb = out / f"tb_{corner}_{w:g}.v"
            tb.write_text(testbench(doc, part_fall, part_arr, stage_arr, relay_arr, reset_arr, w, a.reset_guard, n))
            vvp = out / f"tb_{corner}_{w:g}.vvp"
            subprocess.run(["iverilog", "-g2012", "-s", "tb", "-o", str(vvp), str(rtl), a.provider_sv, str(tb)], check=True)
            r = subprocess.run(["vvp", "-n", str(vvp)], check=True, capture_output=True, text=True)
            (out / f"sim_{corner}_{w:g}.log").write_text(r.stdout)
            runs[corner, w] = r.stdout
    rep = judge(side, runs)
    rep.update(stages=len(doc["stages"]), flops=doc["counts"]["flops"], cycles_simulated=n, root_settle=doc["root_settle"],
               inputs=dict(stages=a.stages, provider_sv=a.provider_sv, sidecar=a.sidecar, arr=a.arr))
    (out / "start_order_sim.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps({k: v for k, v in rep.items() if k != "inputs"}, indent=1))
    return 0 if rep["verdict"] == "PASS" else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--stages", required=True)
    ap.add_argument("--provider-sv", required=True)
    ap.add_argument("--sidecar", required=True, help="the bind's sidecar (its crossings and relay parts are the order checked)")
    ap.add_argument("--plan", required=True)
    ap.add_argument("--arr", action="append", required=True, metavar="CORNER=tap_arrivals.json")
    ap.add_argument("--rtl", action="append", required=True, help="landing module sources (ot_dp_clk_landing_ca.sv ...)")
    ap.add_argument("--wire-ps", action="append", help="uniform START wire delay(s); default 0 and the clean distance")
    ap.add_argument("--reset-guard", type=int, default=3)
    ap.add_argument("--out", required=True)
    return run(ap.parse_args(argv))


if __name__ == "__main__":
    raise SystemExit(main())
