#!/usr/bin/env python3
"""kv_pv_receiver_regen.py (BIND_DIR --e-late PHASE.json | --lanes LANES.json --bind base|m4) OUT.json
        [--depth N | --depth-table T.json] [--fia N] [--bounds-out B.json] [--margin M]        (KV-PVALIGN 12-06)

Compile-side derivation for the ELASTIC PV receiver (qkd_pv_el_front, main ee3ebeb7988), run on the BOUND netlist at the end,
never a gate.  Per bank (native_composite_pv_<S|N>_<k>[e]_pvg<G>_p<P>.s<0|1>) the four lanes (2 V halves, 2 E halves) arrive
relative to the legal take of the calendar form: V half i EARLY by v_skew_i (= command depth + vport header depth - V depth,
declared input pipes counted: kv_pvalign_tables.half_skews), E half j LATE by e_late_j (phase table of the E extractor /
kv_pv_erlead_regen).  spread = latest arrival - earliest arrival;  the front tolerates a lane-to-lane difference of
DEPTH - 3 (PV-ELASTIC measured, E valid cell), so required DEPTH = spread + 3 (power of two 4..256 in the RTL).
Outputs (OUT.json): per-bank {v_skew, e_late, spread, required, depth_pow2, built, status OK|SHORT|TOO_DEEP, short_by}; EL_DRAIN
(extra tree-phase delay = the latest pop-complete date over the banks + margin), EL_JGO (join_go delay >= the worst command+ts
vs join_go depth spread + the front's 2 registers + margin; join_go late is harmless, ts are held), the init check (command init
must reach every bank before its earliest lane word: init lead = FIA + 1 - 16 edges vs the largest V earliness + 2), the E coarse
launch report for SHORT banks (E read launched earlier by n edges cures n of the lateness: erlead LEAD +n; V early cannot be
cured by a lead) and ONE verdict line: pv_aligned = true only when every bank is OK, E lateness was supplied and the init check
passed.  --bounds-out writes the table rows_kv_pvelastic.py takes ({banks: {bank: {depth, edepth, required, spread}}}).
Not a functional proof: the receiver benches on the compiled bind are."""
import collections, json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_files as BF  # noqa: E402  (plain, .zst or .gz)

WINDOW = 3          # lane-to-lane tolerance = DEPTH - WINDOW
FRONT_POP = 3       # lane word -> bank pin: pin register, FIFO, output register
FRONT_BC = 2        # the front passes the command through 2 registers
POW2 = (4, 8, 16, 32, 64, 128, 256)


def bank_lanes_from_bind(bind_dir, e_late):
    import kv_pvalign_tables as KT
    b = Path(bind_dir)
    sinks = BF.load(b / "bind_sinks.json")
    pf = b / "bind_core_input_pipe.json"
    pipes = json.loads(pf.read_text()) if pf.is_file() else {}
    lanes = collections.defaultdict(lambda: [None, None, None, None])
    for h in KT.half_skews(sinks, pipes):
        lanes[f"{h['sink']}.{h['port'][:2]}"][h["lo"] // 128] = h["skew"]
    if e_late is not None:
        for k, (a, c) in e_late.items():
            leaf, port = k.rsplit(".", 1)
            lanes[f"{leaf}.{port[:2]}"][2:4] = [a, c]
    return {k: v for k, v in lanes.items()}, sinks, pipes


def evaluate(lanes, depth=None, fia=None, margin=4, e_known=True):
    """lanes {bank: [v_skew0, v_skew1, e_late0, e_late1]} -> report dict (see module doc)"""
    banks, short, deep = {}, 0, 0
    for k, (v0, v1, e0, e1) in sorted(lanes.items()):
        arr = [-v0, -v1] + ([e0, e1] if e_known and e0 is not None else [])
        spread = max(arr) - min(arr)
        req = spread + WINDOW
        pw = next((d for d in POW2 if d >= req), None)
        built = depth.get(k) if isinstance(depth, dict) else depth
        if pw is None:
            status, sb = "TOO_DEEP", req - POW2[-1]
            deep += 1
        elif built is None:
            status, sb = "UNBUILT", 0
        elif built >= req:
            status, sb = "OK", 0
        else:
            status, sb = "SHORT", req - built
            short += 1
        banks[k] = dict(v_skew=[v0, v1], e_late=[e0, e1], spread=spread, required=req, depth_pow2=pw, built=built, status=status, short_by=sb)
    allv = [max(0, max(-b["v_skew"][0], -b["v_skew"][1], *(b["e_late"] if e_known and b["e_late"][0] is not None else [-10 ** 9]))) for b in banks.values()]
    el_drain = (max(allv) + FRONT_POP + margin) if banks else 0
    out = dict(banks=banks, el_drain=el_drain, n_banks=len(banks), n_short=short, n_too_deep=deep,
               n_ok=sum(1 for b in banks.values() if b["status"] == "OK"))
    max_early = max((max(b["v_skew"]) for b in banks.values()), default=0)
    out["init_check"] = None if fia is None else dict(fia=fia, init_lead=fia + 1 - 16, need=max_early + 2, ok=fia + 1 - 16 > max_early + 2)
    out["e_coarse"] = {k: dict(erlead_plus=min(b["short_by"], max(b["e_late"]))) for k, b in banks.items()
                       if b["status"] == "SHORT" and e_known and max(b["e_late"]) > 0}
    why = []
    if not e_known:
        why.append("E lateness not supplied")
    if short or deep:
        why.append(f"{short} bank(s) SHORT, {deep} TOO_DEEP")
    if any(b["status"] == "UNBUILT" for b in banks.values()):
        why.append("built depth not given")
    if out["init_check"] is not None and not out["init_check"]["ok"]:
        why.append("init does not reach the banks before their first word")
    if out["init_check"] is None:
        why.append("init check not run (--fia)")
    out["pv_aligned"] = not why
    out["why"] = why
    return out


def el_jgo(sinks, pipes, margin=4):
    """join_go delay: the spread of (bank command depth + ts depth) - join_go depth over all (join, bank), + the front's registers"""
    import re
    import kv_pvalign_tables as KT
    slc, cmd, _hdr, depth = KT.depths(sinks, pipes)
    late = []
    go = {}
    for key, d in sinks.items():
        m = KT.SINK.match(key)
        if m and d[0] == "pin" and re.match(r"^pvw_\d__u_s\d+_j$", m[1]) and m[2] == "join_go":
            go[m[1]] = depth(key, d)
    for key, d in sinks.items():
        m = KT.SINK.match(key)
        j = re.match(r"^pvw_(\d)__u_s(\d+)_j$", m[1]) if m else None
        if not (j and d[0] == "pin" and m[2].startswith("ts") and m[2][2:].isdigit()):
            continue
        src, port = KT._strip(d[1]).rsplit(".", 1)
        s = KT.NATIVE.match(src + "." + port)
        if s and s[3] == "ts" and m[1] in go:
            late.append(cmd[slc[(s[1], s[2])]] + depth(key, d) - go[m[1]])
    if not late:
        return None
    return dict(spread=max(late) - min(late), value=max(late) - min(late) + FRONT_BC + margin, pairs=len(late))


def main(argv):
    a = argv[1:]
    opt = lambda f, d=None: a[a.index(f) + 1] if f in a else d
    out_path = a[-1]
    e_late = json.loads(Path(opt("--e-late")).read_text()) if opt("--e-late") else None
    depth = int(opt("--depth")) if opt("--depth") else (json.loads(Path(opt("--depth-table")).read_text()) if opt("--depth-table") else None)
    if isinstance(depth, dict) and "banks" in depth:
        depth = {k: v["depth"] for k, v in depth["banks"].items()}
    margin = int(opt("--margin", 4))
    sinks = pipes = None
    if opt("--lanes"):
        lanes = json.loads(Path(opt("--lanes")).read_text())[opt("--bind")]
    else:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        lanes, sinks, pipes = bank_lanes_from_bind(a[0], e_late)
    e_known = all(v[2] is not None for v in lanes.values())
    rep = evaluate(lanes, depth, int(opt("--fia")) if opt("--fia") else None, margin, e_known)
    rep["el_jgo"] = el_jgo(sinks, pipes, margin) if sinks is not None else None
    Path(out_path).write_text(json.dumps(rep, indent=0) + "\n")
    if opt("--bounds-out"):
        Path(opt("--bounds-out")).write_text(json.dumps(dict(schema="opentallas.kv_pv_receiver.bounds.v1", banks={
            k: dict(depth=b["depth_pow2"], edepth=b["depth_pow2"], required=b["required"], spread=b["spread"]) for k, b in rep["banks"].items()}), indent=0) + "\n")
    print(f"kv_pv_receiver_regen: pv_aligned={str(rep['pv_aligned']).lower()} banks {rep['n_banks']} ok {rep['n_ok']} short {rep['n_short']} "
          f"too_deep {rep['n_too_deep']} el_drain {rep['el_drain']} el_jgo {(rep['el_jgo'] or {}).get('value')} why {rep['why']}")
    return 0 if rep["pv_aligned"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
