#!/usr/bin/env python3
"""LANDFACE (QC-R3-STREET 11-29, class C-STREET, QC cbn_q00 landing pile): a dense hard-core pin window takes ONE landing bank.

Measured cause (cbn_q00__cld7bf7197, QC-R3-LOCKUP probe_cbn on rt/current, epyc13, 5_1_grt congestion.rpt):
  * 40,936 of 45,231 GRT overflow (90.5 %; 93.0 % after repair_timing) sits in front of the u_t00 W-face n_a window
    (x < 103.68, y 768.68-869.68, 514 pins = 5.1 pins/um), all of it 0-25 um from the face (10-25 um: 36,064).
  * The pile is the R8 landing pad of na_i00: bind emits 514 x `ot_dp_dly #(.W(1), .D(12)) u_pd12_na_i00_<j>` after the
    lane's last station (u_lpad_na_i00, plan-sited at y 1397-2230).  kit_dly_lockup (budgets.r_dly_lockup cbn_, seg 8) splits
    each line into 2 segments of 6 stages, and dly_spread's SEGMENT form puts one segment on one station: sg0 at the lpad end,
    sg1 AT THE CAPTURE PINS.  b150 pile box x 75-100, y 750-875: 8,746 cells, util 0.505; 3,084 of them are sg1 DFFs
    (514 bits x 6 stages, x 86-100) and 514 the sg1 lockup latches.
  * Control cbf_q00__cl1b5a6458 (same core, same four 5.1 pins/um W windows, street 86.4 um vs 103.68): no u_pd chain in the
    bound RTL, 0 overflow at the W face (677 total).  cbn_q00__cl622f65d2: no u_pd chain.  So the street depth is not the
    cause (the pile sits 0-25 um deep in a 103.68 um street) and widening it fixes nothing.

Rule (by construction, 0 cycles, no RTL change):
  LANDFACE          a non-tail landing-pad line u_pd<D>_<bus>_<j> whose lane has a plan station (internal_stations bus:<bus>)
                    captured by a core pin window of >= DENSE_PPUM pins/um, and whose kit segment form puts more than
                    LANDING_BANK stages per bit on the capture station (last segment of kit_dly_lockup's split of D under
                    budgets.r_dly_lockup).  Fix: budgets.r_dly_lockup[<type>] = the type's current entry +
                    pad_min_stations = max D, so every segment is one stage: dly_spread puts the D - 1 other banks at equal
                    route fractions between the lane's last station and the window, and the window gets one bank per bit
                    (the cbf / ordinary landed-bus form).
  LANDFACE-FOREIGN  a plan site of ANOTHER station bus of the type (regs_um of another bus: entry, or a relay_sites row of
                    u_lpad_ / u_bin_ / u_bout_ / u_ist_ / u_pd<D>_ of another station bus) inside the window's landing zone
                    (delay pipes u_d<N>_* are not attributed: a core<->core link pipe ends at its own window): the window span x LANDING_DEPTH_UM (25, the measured overflow depth) in front of
                    the face.  Fix: the site moves straight out of the zone, to LANDING_DEPTH_UM + 1 site pitch from the face.
A type with no lockup form (no r_dly_lockup entry), or a line kit_dly_lockup leaves in one segment (D <= seg, no hop latch), is not a
finding: dly_spread spreads an unsplit line one stage per site.
Pins: route_supply.core_pins (the hard core's pins_file, plan dir + --ref-dirs + --repo).  Pad depths: the type's bound RTL
(--bound-rtl DIR: <module>.sv or <type>.sv, e.g. a row gate's bind/rtl).

  landface.py check PLAN --bound-rtl DIR [--types RE] [--ref-dirs D ...] [--repo DIR] [--out JSON]
  landface.py fix   PLAN --bound-rtl DIR --types T1,T2 --out-plan P --ops OPS [--ledger L] [--ref-dirs ...] [--repo DIR]
street_lanes.py check / fix --landface --bound-rtl DIR run the same rule.
"""
import argparse
import copy
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_supply as RS  # noqa: E402
from kit_dly_lockup import PAD_RE as _PAD_RE, TAIL_MARK, seg_sizes  # noqa: E402,F401

DENSE_PPUM = 3.0          # pins/um: the n_a / n_b / t_out / n_y windows of the A0 nk core are 5.1
LANDING_BANK = 1          # stages per bit a dense window takes (one capture bank, as a landed bus without a pad)
LANDING_DEPTH_UM = 25.0   # measured: 99.8 % of the W-face overflow of cbn_q00__cld7bf7197 lies 0-25 um from the face
SITE_UM = 0.216           # ASAP7 placement site pitch (x)
PAD_LINE = re.compile(r"^\s*ot_dp_dly(?:_keep)?\s+#\(\s*\.W\(\s*(\d+)\s*\)\s*,\s*\.D\(\s*(\d+)\s*\)\s*\)\s+"
                      r"(u_pd\d+_\w+)\s*\(\s*\.clk\([^)]*\)\s*,\s*\.d\(\s*(\w+)_q\[(\d+)\]\s*\)(.*)$", re.M)


def pad_lines(txt):
    """{in-bus name: [(inst, D)]} of the bound RTL's non-tail landing pads (bind: `.d(<bus>_q[j])`, comment 'landing pad')."""
    out = defaultdict(list)
    for m in PAD_LINE.finditer(txt):
        if TAIL_MARK in m.group(6):
            continue
        out[m.group(4)].append((m.group(3), int(m.group(2))))
    return out


def lockup_cfg(budgets, tn):
    """the r_dly_lockup entry gen_phys.dly_lockup_cfg reads for tn (longest base wins): (base, raw entry) or (None, None)"""
    v = budgets.get("r_dly_lockup") or {}
    hit = [b for b in v if b and str(tn).startswith(b)]
    if not hit:
        return None, None
    b = max(hit, key=len)
    return b, dict(v[b] or {})


def end_stages(D, entry):
    """stages per bit that dly_spread's SEGMENT form puts on the capture station: the LAST segment kit_dly_lockup cuts from a
    D-stage non-tail u_pd line under `entry`; an unsplit line (one segment, no hop latch) keeps the per-stage spread -> 1"""
    seg = int(entry.get("seg", 8))
    pms = int(entry.get("pad_min_stations") or 0)
    if pms > 0:
        seg = min(seg, max(1, D // pms))
    sizes = seg_sizes(D, seg)
    return sizes[-1] if len(sizes) > 1 else 1


def windows(t, die_dir, repo):
    """{(core inst, pin bus): dict(face, lo, hi, n, ppum, face_um)} of every hard core of the type (pins in the type frame)"""
    out = {}
    for h in t.get("hard_cores") or []:
        pl = RS.core_pins(h, die_dir, repo)
        if not pl:
            continue
        x0, y0 = map(float, h["origin_um"][:2])
        w, hh = RS.placed_dims(h.get("orient"), *map(float, h["outline_um"][:2]))
        fb = defaultdict(list)
        for bus, x, y in pl:
            u, v = x - x0, y - y0
            f = min([(u, "W"), (w - u, "E"), (v, "S"), (hh - v, "N")])[1]
            fb[(f, bus)].append(y if f in "EW" else x)
        for (f, bus), v in fb.items():
            lo, hi = min(v), max(v)
            face_um = {"W": x0, "E": x0 + w, "S": y0, "N": y0 + hh}[f]
            cur = out.get((h["inst"], bus))
            if cur is None or len(v) > cur["n"]:
                out[(h["inst"], bus)] = dict(face=f, lo=lo, hi=hi, n=len(v), ppum=len(v) / max(hi - lo, 1.0), face_um=face_um)
    return out


def zone(win, depth=LANDING_DEPTH_UM):
    """(x0, y0, x1, y1) of the landing zone in front of a window"""
    f, a, lo, hi = win["face"], win["face_um"], win["lo"], win["hi"]
    return {"W": (a - depth, lo, a, hi), "E": (a, lo, a + depth, hi),
            "S": (lo, a - depth, hi, a), "N": (lo, a, hi, a + depth)}[f]


def _inside(z, p):
    return z[0] <= p[0] <= z[2] and z[1] <= p[1] <= z[3]


def push_out(win, p, depth=LANDING_DEPTH_UM):
    """p moved straight out of the window's zone, to depth + one site from the face"""
    f, a = win["face"], win["face_um"]
    d = depth + SITE_UM
    return {"W": [round(a - d, 4), p[1]], "E": [round(a + d, 4), p[1]], "S": [p[0], round(a - d, 4)], "N": [p[0], round(a + d, 4)]}[f]


def _bus_of_relay(key):
    m = re.match(r"^(?:u_bound\.)?u_(?:lpad|bin|bout|ist|pd\d+)_(\w+?)(?:_\d+)?[./\[]", key)
    return m.group(1) if m else None


def findings(raw, tn, t, rtl_txt, die_dir, repo):
    """LANDFACE / LANDFACE-FOREIGN findings of one type (rtl_txt None: no pad read, foreign sites only)"""
    out = []
    W = windows(t, die_dir, repo)
    pads = pad_lines(rtl_txt) if rtl_txt else {}
    base, entry = lockup_cfg(raw.get("budgets") or {}, tn)
    dense = []
    for e in t.get("internal_stations") or []:
        conn, cap = e.get("conn", ""), str(e.get("capture", ""))
        if not conn.startswith("bus:") or "." not in cap:
            continue
        core, pin = cap.split(".", 1)
        win = W.get((core, pin))
        if win is None or win["ppum"] < DENSE_PPUM:
            continue
        bus = conn[4:]
        dense.append((bus, core, pin, win))
        pl = pads.get(bus) or []
        if not pl or entry is None:
            continue
        D = max(d for _n, d in pl)
        end = max(end_stages(d, entry) for _n, d in pl)
        if end <= LANDING_BANK:
            continue
        out.append(dict(rule="LANDFACE", bus=bus, core=core, pin=pin, face=win["face"], window=[round(win["lo"], 3), round(win["hi"], 3)],
                        ppum=round(win["ppum"], 2), lines=len(pl), D=D, lockup_base=base, seg=int(entry.get("seg", 8)),
                        pad_min_stations=int(entry.get("pad_min_stations") or 0), end_stages=end, end_flops=end * len(pl),
                        need_pad_min_stations=D))
    sbus = {e["conn"][4:] for e in t.get("internal_stations") or [] if e.get("conn", "").startswith("bus:")}
    seen = set()
    for bus, core, pin, win in dense:
        if (core, pin) in seen:
            continue
        seen.add((core, pin))
        z = zone(win)
        for i, e in enumerate(t.get("internal_stations") or []):
            if e.get("conn") == f"bus:{bus}":
                continue
            for k, p in enumerate(e.get("regs_um") or []):
                if _inside(z, p):
                    out.append(dict(rule="LANDFACE-FOREIGN", bus=bus, window_of=f"{core}.{pin}", zone=[round(c, 3) for c in z],
                                    where=f"internal_stations/{i}/regs_um/{k}", owner=e.get("conn"), site=p))
        for key, p in sorted((t.get("relay_sites") or {}).items()):
            ob = _bus_of_relay(key)
            if ob in sbus and ob != bus and isinstance(p, (list, tuple)) and len(p) == 2 and _inside(z, p):
                out.append(dict(rule="LANDFACE-FOREIGN", bus=bus, window_of=f"{core}.{pin}", zone=[round(c, 3) for c in z],
                                where=f"relay_sites/{key}", owner=key, site=list(p)))
    return out


def fix_type(raw, tn, t, rtl_txt, die_dir, repo, log):
    """apply both rules to raw (budgets) and t (sites) in place; -> plan_ops.v1 replace ops"""
    ops = []
    f = findings(raw, tn, t, rtl_txt, die_dir, repo)
    lf = [x for x in f if x["rule"] == "LANDFACE"]
    if lf:
        B = raw["budgets"]
        old = copy.deepcopy(B["r_dly_lockup"])
        base, entry = lockup_cfg(B, tn)
        new_entry = dict(entry)
        new_entry["pad_min_stations"] = max(new_entry.get("pad_min_stations") or 0, max(x["need_pad_min_stations"] for x in lf))
        B["r_dly_lockup"][tn] = new_entry
        ops.append(dict(op="replace", path="/budgets/r_dly_lockup", old=old, value=copy.deepcopy(B["r_dly_lockup"])))
        for x in lf:
            log.append(dict(rule="LANDFACE", bus=x["bus"], D=x["D"], end_stages_before=x["end_stages"],
                            end_stages_after=end_stages(x["D"], new_entry), pad_min_stations=new_entry["pad_min_stations"]))
    W = windows(t, die_dir, repo)
    for x in [x for x in f if x["rule"] == "LANDFACE-FOREIGN"]:
        core, pin = x["window_of"].split(".", 1)
        win = W[(core, pin)]
        np_ = push_out(win, x["site"])
        parts = x["where"].split("/", 1)
        if parts[0] == "relay_sites":
            k = parts[1]
            old = list(t["relay_sites"][k])
            t["relay_sites"][k] = np_
            ops.append(dict(op="replace", path=f"/partition_types/{tn}/relay_sites/{k.replace('~', '~0').replace('/', '~1')}",
                            old=old, value=np_))
        else:
            _, i, _, k = x["where"].split("/")
            e = t["internal_stations"][int(i)]
            old = copy.deepcopy(e)
            e["regs_um"][int(k)] = np_
            ops.append(dict(op="replace", path=f"/partition_types/{tn}/internal_stations/{i}", old=old, value=copy.deepcopy(e)))
        log.append(dict(rule="LANDFACE-FOREIGN", where=x["where"], old=x["site"], new=np_))
    return ops


def _rtl(bound_dir, tn, t):
    if not bound_dir:
        return None
    m = t.get("module")
    for nm in ((f"{m}__{tn}" if m else None), m, tn):     # bind names a shared module's per-type copy <module>__<type>.sv
        if nm and (Path(bound_dir) / f"{nm}.sv").is_file():
            return (Path(bound_dir) / f"{nm}.sv").read_text()
    return None


def _setup(a):
    RS.REF_DIRS[:] = [str(Path(a.plan).resolve().parent)] + list(a.ref_dirs or [])
    return Path(a.plan).resolve().parent, Path(a.repo or HERE.parents[1])


def check_plan(raw, a, types_re=None):
    die_dir, repo = _setup(a)
    pat = re.compile(types_re or ".")
    rep = {}
    for tn in sorted(raw["partition_types"]):
        if not pat.search(tn):
            continue
        t = raw["partition_types"][tn]
        txt = _rtl(a.bound_rtl, tn, t)
        try:
            f = findings(raw, tn, t, txt, die_dir, repo)
        except Exception as ex:  # noqa: BLE001
            f = [dict(rule="ERROR", why=f"{type(ex).__name__}: {ex}")]
        if txt is None and any(e.get("conn", "").startswith("bus:") for e in t.get("internal_stations") or []):
            f.append(dict(rule="LANDFACE-NO-RTL", why=f"no bound RTL for {t.get('module') or tn} in {a.bound_rtl}"))
        if f:
            rep[tn] = f
    return rep


def cmd_check(a):
    raw = json.loads(Path(a.plan).read_text())
    rep = check_plan(raw, a, a.types)
    for tn, f in rep.items():
        print(f"{tn}: " + " ".join(f"{k}={v}" for k, v in sorted(Counter(x["rule"] for x in f).items())))
        for x in f:
            if x["rule"] == "LANDFACE":
                print(f"   LANDFACE {x['bus']} -> {x['core']}.{x['pin']} {x['face']} {x['window']} {x['ppum']}/um: {x['lines']} x D{x['D']}, "
                      f"{x['end_stages']} stages/bit at the window ({x['end_flops']} flops), seg {x['seg']} pms {x['pad_min_stations']}")
            elif x["rule"] == "LANDFACE-FOREIGN":
                print(f"   LANDFACE-FOREIGN {x['where']} {x['site']} in zone of {x['window_of']} {x['zone']}")
    if a.out:
        Path(a.out).write_text(json.dumps(dict(schema="opentallas.landface.check.v1", plan=a.plan,
                                               plan_sha256=hashlib.sha256(Path(a.plan).read_bytes()).hexdigest(),
                                               bound_rtl=a.bound_rtl, types=rep), indent=1) + "\n")
    return 0


def cmd_fix(a):
    raw = json.loads(Path(a.plan).read_text())
    die_dir, repo = _setup(a)
    ops, ledger = [], {}
    for tn in [x for x in a.types.split(",") if x]:
        t = raw["partition_types"][tn]
        txt = _rtl(a.bound_rtl, tn, t)
        pre = findings(raw, tn, t, txt, die_dir, repo)
        log = []
        o = fix_type(raw, tn, t, txt, die_dir, repo, log)
        post = findings(raw, tn, t, txt, die_dir, repo)
        ops += o
        ledger[tn] = dict(log=log, before=Counter(x["rule"] for x in pre), after=Counter(x["rule"] for x in post),
                          after_findings=post, ops=len(o), rtl=txt is not None)
        print(f"{tn}: {len(o)} ops; before {dict(Counter(x['rule'] for x in pre))} after {dict(Counter(x['rule'] for x in post))}")
        for r in log:
            print("   ", r)
    # one budgets op: collapse to the first old and the last value
    bud = [o for o in ops if o["path"] == "/budgets/r_dly_lockup"]
    if len(bud) > 1:
        ops = [o for o in ops if o["path"] != "/budgets/r_dly_lockup"] + [dict(bud[0], value=bud[-1]["value"])]
    Path(a.out_plan).write_text(json.dumps(raw) + "\n")
    Path(a.ops).write_text(json.dumps(dict(schema="plan_ops.v1", tool="tools/die_plan/landface.py", base=a.plan,
                                           base_sha256=hashlib.sha256(Path(a.plan).read_bytes()).hexdigest(), ops=ops)) + "\n")
    if a.ledger:
        Path(a.ledger).write_text(json.dumps(ledger, indent=1, default=list) + "\n")
    return 0


def add_args(p, fix=False):
    p.add_argument("--bound-rtl", help="dir of the bound type RTL (<module>.sv), e.g. a row gate's bind/rtl")
    p.add_argument("--ref-dirs", nargs="*", default=[], help="extra dirs the hard cores' pins_file resolves against")
    p.add_argument("--repo", help="repo root for pins_file (default: this tree)")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("plan"); c.add_argument("--types"); c.add_argument("--out"); add_args(c)
    f = sub.add_parser("fix"); f.add_argument("plan"); f.add_argument("--types", required=True)
    f.add_argument("--out-plan", required=True); f.add_argument("--ops", required=True); f.add_argument("--ledger"); add_args(f)
    a = ap.parse_args(argv)
    return dict(check=cmd_check, fix=cmd_fix)[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
