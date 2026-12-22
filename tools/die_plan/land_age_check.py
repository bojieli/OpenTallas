#!/usr/bin/env python3
"""land_age_check: per-landing proof that the K tie of every forwarded-clock landing (dsfd_dvland_<W>[l], ot_s81_land)
reads the right window and that the first word arrives at the planned age.  Generic over dies (reads the bound netlist).

Why: ot_s81_land's fault flag compares write epochs MOD 2D (D 4: 8 edges), so a K that is wrong by a whole 2D, or an E
taken from a placeholder, raises no fault.  This check is ABSOLUTE (no modulus) and needs measured numbers.

Per landing it takes from the FINAL NETLIST: N (stations = ck_f index, cross-checked against the st_<lane>_<i> count), the
K tie (width -> tile: 3 bit = D 4, 6 bit = D 8), the receiver reset release R0 (dsfd_rly_1 depth of the landing rs pin
from the reset root, + --rl landing reset stages) and the source gate release G (same depth of the ICG enable leaf).
From a STA json (--dl) it takes dL at TT and FF = L(ck_f at the ring) - L(ck at the ring) in ps, net of the half-period
the odd N inversion adds (dv_bind.py LANDING calendar convention).  It then checks
  CAL   R0 - G == N mod 2                            (LANDING-CONTRACT hop-0 gate calendar)
  WIN   (K - D) T + t_hold < dL_tt,dL_ff < K T - t_cq_su     absolute, K = E  (a K off by 2D fails here)
  AGE   expected data age = ceil(N/2) + K + 1 equals the plan age (--plan json {inst: {"age": n, "K": k}}) when given
  TAG   RTL sim of the landing with a literal chain of N half-cycle stations at the STA dL (TT and FF): fault 0, constant
        latency, first non-zero word == first gated source word, age == ceil(N/2) + K + 1
Verdict per landing: PROVEN | FAIL | NOT PROVEN (a missing dL, plan or RTL is NOT PROVEN, never a pass).
Exit: 0 all PROVEN, 1 any FAIL, 2 otherwise (NOT PROVEN).

Usage: land_age_check.py NETLIST.v --period-ps T --dl DL.json [--plan PLAN.json] [--rl N] [--land-rtl ot_s81_land.sv
       --cg-rtl ot_hdc_cg.sv] [--t-hold-ps 0] [--t-cqsu-ps 0] [--only SUBSTR] [--json OUT]"""
import argparse, json, math, os, re, subprocess, sys, tempfile

RLY = re.compile(r"dsfd_rly_1_\w+\s+(\S+)\s*\(\s*\.ck\(([^)]*)\),\s*\.rs\(([^)]*)\),\s*\.i\(([^)]*)\),\s*\.o\(([^)]*)\)\s*\)")
LAND = re.compile(r"(dsfd_dvland_(\w+?)(l?))\s+(\S+)\s*\(\s*\.ck_f\((\w+)\[(\d+)\]\),\s*\.i\(([^)]*)\),\s*\.ck\(([^)]*)\),"
                  r"\s*\.rs\(([^)]*)\),\s*\.k\((\d+)'d(\d+)\)")
ICG = re.compile(r"ICGx\d+_\w+\s+(\S+)\s*\(\s*\.CLK\(([^)]*)\),\s*\.ENA\(([^)]*)\),.*?\.GCLK\((\w+)\[0\]\)")


def parse_netlist(text):
    edge, lands, icgs, stations = {}, [], {}, {}
    for ln in text.splitlines():
        if "dsfd_rly_1_" in ln:
            m = RLY.search(ln)
            if m:
                edge[m.group(5).strip()] = m.group(4).strip()
        if "dsfd_dvland_" in ln:
            m = LAND.search(ln)
            if m:
                lands.append(dict(module=m.group(1), width=m.group(2), long=bool(m.group(3)), inst=m.group(4),
                                  fck=m.group(5), n=int(m.group(6)), rs=m.group(9).strip(),
                                  kw=int(m.group(10)), k=int(m.group(11))))
        if "ICGx" in ln and "fwd_" in ln:
            m = ICG.search(ln)
            if m:
                icgs[m.group(4)] = dict(inst=m.group(1), ena=m.group(3).strip())
        m = re.match(r"\s*dsfd_dvrly\w*\s+st_(\w+?)_(\d+)\s*\(", ln)
        if m:
            stations.setdefault(m.group(1), set()).add(int(m.group(2)))
    return edge, lands, icgs, stations


def make_depth(edge):
    memo = {}

    def depth(n):
        path, x = [], n
        while x in edge and x not in memo:
            path.append(x)
            x = edge[x]
            if len(path) > 5000:
                raise SystemExit("reset chain loop at " + n)
        base, root = memo.get(x, (0, x))
        for i, p in enumerate(reversed(path)):
            memo[p] = (base + i + 1, root)
        return memo.get(n, (0, n))
    return depth


TB = r"""`timescale 1ps/1ps
module tbl;
  localparam integer T=%(T)d, R0=%(R0)d, G=%(G)d, N=%(N)d, DH=%(DH)d, KW=%(KW)d, D=%(D)d, KK=%(K)d;
  localparam integer K_END = N/2 + KK + 24;
  reg s=0; always #(T/2) s=~s;
  integer n=0; always @(posedge s) n<=n+1;
  reg en=0; always @(posedge s) if (n==G-1) en<=1;
  reg en_l=0; always @(s or en) if (!s) en_l=en; wire gck = s & en_l;
  reg [31:0] w=0; always @(posedge gck) w<=n+1;
  reg [N:0] c; reg [31:0] d [0:N]; integer k; initial begin c=0; for (k=0;k<=N;k=k+1) d[k]=0; end   // x->0 at t0 settles the alternating chain
  always @(gck) c[0] <= #(DH) gck;
  always @(posedge c[0]) d[0] <= w;
  genvar g; generate for (g=1; g<=N; g=g+1) begin : st
    always @(c[g-1]) c[g] <= #(DH) ~c[g-1];
    if (g<N) always @(posedge c[g]) d[g] <= d[g-1];
  end endgenerate
  wire ck_f = c[N]; wire [31:0] i = d[N-1];
  reg ck=0; always #(T/2) ck=~ck; reg ckp=0; always @(ck) ckp <= #1 ck;
  reg rs=1; initial #1 rs=0; integer m=0; always @(posedge ckp) begin m<=m+1; if (m==R0-1) rs<=1; end
  wire [31:0] o; wire f;
  ot_s81_land #(.W(32),.D(D),.KW(KW)) u(.k(KK[KW-1:0]),.ck_f(ck_f),.i(i),.ck(ckp),.rs(rs),.o(o),.fault(f));
  integer lat, lat0=-999, bad=0, cnt=0; reg [31:0] first=0;
  always @(posedge ckp) begin
    if (first==0 && o!==32'bx && o!=0) first=o;
    if (m>R0+K_END && m<R0+K_END+120) if (o!==32'bx && o!=0) begin lat=m-o; if (lat0==-999) lat0=lat; if (lat!=lat0) bad=bad+1; cnt=cnt+1; end
  end
  initial begin #((R0+K_END+160)*T); $display("LANDRES lat=%%0d bad=%%0d fault=%%0d first=%%0d n=%%0d",lat0,bad,f,first,cnt); $finish; end
endmodule
"""


def sim_tag(L, T, dl_ps, land_rtl, cg_rtl):
    """RTL sim of one landing at clock lag dl_ps (per hop = dl/N).  -> dict(ok, why, lat, first)."""
    n, kw = L["n"], L["kw"]
    d = 4 if kw == 3 else 8
    dh = max(1, int(round(dl_ps / n)))
    prm = dict(T=int(T), R0=L["R0"], G=L["G"], N=n, DH=dh, KW=kw, D=d, K=L["k"])
    with tempfile.TemporaryDirectory() as td:
        tb = os.path.join(td, "tb.sv")
        open(tb, "w").write(TB % prm)
        exe = os.path.join(td, "t")
        r = subprocess.run(["iverilog", "-g2012", "-o", exe, tb, land_rtl, cg_rtl], capture_output=True, text=True)
        if r.returncode:
            return dict(ok=None, why="iverilog failed: " + r.stderr[:200])
        r = subprocess.run(["vvp", exe], capture_output=True, text=True, timeout=600)
    m = re.search(r"LANDRES lat=(-?\d+) bad=(\d+) fault=(\w+) first=(\d+) n=(\d+)", r.stdout)
    if not m:
        return dict(ok=None, why="sim printed no result")
    lat, bad, fault, first, cnt = int(m.group(1)), int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))
    exp = math.ceil(n / 2) + L["k"] + 1
    why = []
    if fault != "0":
        why.append("fault flag set")
    if bad or cnt == 0:
        why.append(f"latency not constant / no words (bad={bad}, n={cnt})")
    if lat + 1 != exp:                       # tb word index = source gated edge + 1: sim lat is age - 1
        why.append(f"sim age {lat + 1} != ceil(N/2)+K+1 = {exp}")
    if first != L["G"] + 1:
        why.append(f"first word {first} != first gated source word {L['G'] + 1}")
    return dict(ok=not why, why="; ".join(why), lat=lat + 1, first=first)


def check(L, T, dl, plan, args):
    n, k, kw = L["n"], L["k"], L["kw"]
    d = 4 if kw == 3 else 8
    fails, unproven = [], []
    if L["stations"] is not None and L["stations"] != n:
        fails.append(f"NETLIST: ck_f index {n} != {L['stations']} station instances")
    if k < 1 or k > 2 ** kw - 1:
        fails.append(f"K {k} outside 1..{2 ** kw - 1}")
    if L["R0"] is None or L["G"] is None:
        unproven.append("R0/G not derivable from the netlist (no ICG leaf / reset chain)")
    else:
        if L["R0"] - L["G"] != n % 2:
            fails.append(f"CAL: R0 {L['R0']} - G {L['G']} = {L['R0'] - L['G']} != N mod 2 = {n % 2}")
    row = dl.get(L["inst"]) if dl else None
    if not row or row.get("tt") is None or row.get("ff") is None:
        unproven.append("dL at TT/FF missing (NOT PROVEN, not a pass)")
        lo = hi = None
    else:
        lo, hi = min(row["tt"], row["ff"]), max(row["tt"], row["ff"])
        w_lo = (k - d) * T + args.t_hold_ps
        w_hi = k * T - args.t_cqsu_ps
        L["window_ps"] = [w_lo, w_hi]
        L["dl_ps"] = [lo, hi]
        if not (w_lo < lo and hi < w_hi):
            fails.append(f"WIN: dL {lo:.0f}..{hi:.0f} ps outside ({w_lo:.0f}, {w_hi:.0f}) ps for K {k} D {d} "
                         f"(ABSOLUTE; E from dL would be {math.ceil(hi / T)})")
    exp_age = math.ceil(n / 2) + k + 1
    L["expected_age"] = exp_age
    p = plan.get(L["inst"]) if plan else None
    if p is None:
        unproven.append("plan age/K missing")
    else:
        if p.get("K") is not None and int(p["K"]) != k:
            fails.append(f"PLAN: K tie {k} != plan K {p['K']}")
        if p.get("age") is not None and int(p["age"]) != exp_age:
            fails.append(f"AGE: expected ceil(N/2)+K+1 = {exp_age} != plan age {p['age']}")
        if p.get("age") is None:
            unproven.append("plan has no age")
    if row and L["R0"] is not None and L["G"] is not None and args.land_rtl and args.cg_rtl:
        for corner in ("tt", "ff"):
            s = sim_tag(L, T, row[corner], args.land_rtl, args.cg_rtl)
            if s["ok"] is None:
                unproven.append(f"TAG {corner}: {s['why']}")
            elif not s["ok"]:
                fails.append(f"TAG {corner}: {s['why']}")
    elif not (args.land_rtl and args.cg_rtl):
        unproven.append("TAG: no --land-rtl/--cg-rtl, first-word tag not simulated")
    L["verdict"] = "FAIL" if fails else ("NOT PROVEN" if unproven else "PROVEN")
    L["fails"], L["unproven"] = fails, unproven
    return L


def run(netlist_text, args, dl, plan):
    edge, lands, icgs, stations = parse_netlist(netlist_text)
    depth = make_depth(edge)
    out = []
    for L in lands:
        lane = re.sub(r"^nq_|_fck$", "", L["fck"])
        L["lane"] = lane
        L["stations"] = len(stations[lane]) if lane in stations else None
        rs = depth(L["rs"])
        L["R0"] = rs[0] + args.rl
        ic = icgs.get(L["fck"])
        if ic:
            g = depth(ic["ena"])
            L["G"] = g[0]
            L["roots"] = [rs[1], g[1]]
        else:
            L["G"] = None
        if args.only and args.only not in L["inst"]:
            continue
        out.append(check(L, args.period_ps, dl, plan, args))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("netlist")
    ap.add_argument("--period-ps", type=float, required=True)
    ap.add_argument("--dl")
    ap.add_argument("--plan")
    ap.add_argument("--rl", type=int, default=0, help="landing reset stages (bind table landing_reset_stages)")
    ap.add_argument("--land-rtl")
    ap.add_argument("--cg-rtl")
    ap.add_argument("--t-hold-ps", type=float, default=0.0)
    ap.add_argument("--t-cqsu-ps", type=float, default=0.0)
    ap.add_argument("--only")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    dl = json.load(open(a.dl)) if a.dl else {}
    plan = json.load(open(a.plan)) if a.plan else {}
    res = run(open(a.netlist).read(), a, dl, plan)
    cnt = {}
    for L in res:
        cnt[L["verdict"]] = cnt.get(L["verdict"], 0) + 1
        if L["verdict"] != "PROVEN":
            print(f"{L['verdict']:10s} {L['inst']} N={L['n']} K={L['k']} R0={L['R0']} G={L['G']}: "
                  + " | ".join(L["fails"] + L["unproven"]))
    print("land_age_check:", len(res), "landings", cnt)
    if a.json:
        json.dump(res, open(a.json, "w"), indent=1, default=list)
    return 1 if cnt.get("FAIL") else (2 if cnt.get("NOT PROVEN") or not res else 0)


if __name__ == "__main__":
    sys.exit(main())
