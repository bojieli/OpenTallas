#!/usr/bin/env python3
"""land_age_check: per-landing proof that the K tie of every forwarded-clock landing (dsfd_dvland_<W>[l], ot_s81_land)
reads the right window and that the first word arrives at the planned age.  Generic over dies (reads the bound netlist).

Why: ot_s81_land's fault flag compares write epochs MOD 2D (D 4: 8 edges), so a K that is wrong by a whole 2D, or an E
taken from a placeholder, raises no fault.  This check is ABSOLUTE (no modulus) and needs measured numbers.

Per landing it takes from the FINAL NETLIST: N (stations = ck_f index, cross-checked against the st_<lane>_<i> count), the
K tie (tile from the module name: dsfd_dvland_<W> = D4 / 3-bit K, dsfd_dvland_<W>l = D8 / 6-bit K; anything else is
UNCHECKED), the receiver reset release R0 (dsfd_rly_1 depth of the landing rs pin from the reset root + the tile's RL from
--rl-map / --rl) and the source gate release G (same depth of the ICG enable leaf).  From a STA json (--dl) it takes dL at
TT and FF = L(ck_f at the ring) - L(ck at the ring) in ps as STA measures it (raw, incl. the odd-N clock inversion).
Landing statements are read by port NAME over the whole text (any order, multi-line); a statement the reader cannot parse
is UNCHECKED, and the independent count of landing statements must equal the number of reported landings.  Checks:
  CAL   R0 - G == N mod 2                            (LANDING-CONTRACT hop-0 gate calendar); equal reset roots
  WIN   (K - D) T + h + t_hold < dL_tt,dL_ff < K T + h - t_cq_su, h = T/2 for odd N (RTL sim: N39 D8 K10 passes
        2450..10200 ps), ABSOLUTE (a K off by 2D fails here)
  AGE   expected data age = ceil(N/2) + K + 1 equals the plan age (--plan json {inst: {"age": n, "K": k}}) when given
  TAG   RTL sim of the landing with a literal chain of N half-cycle stations at the STA dL (TT and FF): fault 0, constant
        latency, first non-zero word == first gated source word, age == ceil(N/2) + K + 1
Verdict per landing: PROVEN | FAIL | NOT PROVEN | UNCHECKED.  A missing dL, plan row/K/age, RL, margins, RTL, station
count or a reset-root mismatch is NOT PROVEN, never a pass.  --only reports every other landing UNCHECKED.
Exit: 0 all PROVEN and the count reconciled, 1 any FAIL, 2 otherwise.

Usage: land_age_check.py NETLIST.v --period-ps T --dl DL.json --plan PLAN.json --rl-map RL.json --t-hold-ps H --t-cqsu-ps S
       --land-rtl ot_s81_land.sv --cg-rtl ot_hdc_cg.sv [--rl N] [--only SUBSTR] [--json OUT]"""
import argparse, json, math, os, re, subprocess, sys, tempfile

TILE = re.compile(r"^dsfd_dvland_(\d+)(l?)$")          # D4 / 3-bit K, or the long tile D8 / 6-bit K
START = re.compile(r"(?m)^\s*(dsfd_dvland_\w+|ot_s81_land|dsfd_rly_1_\w+|ICGx\d+_\w+|dsfd_dvrly\w*)\b")
INDEP_LAND = re.compile(r"(?<![\w$.])(?:dsfd_dvland_\w+|ot_s81_land)\s*(?:#\s*\([^;]*?\)\s*)?[\w$\\]+\s*\(")  # anywhere in a line


def match_paren(t, i):
    """t[i] == '(' -> index of the matching ')' (-1 if unbalanced)"""
    d = 0
    for j in range(i, len(t)):
        if t[j] == "(":
            d += 1
        elif t[j] == ")":
            d -= 1
            if d == 0:
                return j
    return -1


def statements(text):
    """-> list of (module, instance, params{}, ports{}) for every statement starting with a module of interest.  Ports are
    read by NAME (any order, multi-line); params only from a #( .P(v) ) block.  Unparseable -> ports None."""
    out = []
    for m in START.finditer(text):
        mod, i = m.group(1), m.end()
        params = {}
        mm = re.compile(r"\s*#\s*\(").match(text, i)
        if mm:
            e = match_paren(text, mm.end() - 1)
            if e < 0:
                out.append((mod, None, {}, None))
                continue
            params = dict(re.findall(r"\.(\w+)\s*\(\s*([^()]*?)\s*\)", text[mm.end():e]))
            i = e + 1
        mi = re.compile(r"\s*(\\\S+|[\w$]+)\s*\(").match(text, i)
        if not mi:
            out.append((mod, None, params, None))
            continue
        e = match_paren(text, mi.end() - 1)
        if e < 0 or not re.compile(r"\s*;").match(text, e + 1):
            out.append((mod, mi.group(1), params, None))
            continue
        body, ports, j = text[mi.end():e], {}, 0
        while True:
            mp = re.compile(r"\s*,?\s*\.(\w+)\s*\(").search(body, j)
            if not mp:
                break
            pe = match_paren(body, mp.end() - 1)
            if pe < 0:
                ports = None
                break
            ports[mp.group(1)] = body[mp.end():pe].strip()
            j = pe + 1
        out.append((mod, mi.group(1), params, ports))
    return out


def parse_const(s):
    m = re.fullmatch(r"(\d+)'([dDbBhHoO])([0-9a-fA-FxXzZ_]+)", s or "")
    if not m:
        return None
    try:
        return int(m.group(1)), int(m.group(3).replace("_", ""), {"d": 10, "b": 2, "h": 16, "o": 8}[m.group(2).lower()])
    except ValueError:
        return None


def parse_netlist(text):
    """-> edge{out: in}, lands[list of dicts; bad ones carry 'unchecked' reason], icgs{gclk base: ena}, stations{lane: {idx}},
    indep_count"""
    edge, lands, icgs, stations = {}, [], {}, {}
    for mod, inst, params, ports in statements(text):
        if mod.startswith("dsfd_rly_1_"):
            if ports and all(k in ports for k in ("i", "o")):
                edge[ports["o"]] = ports["i"]
        elif mod.startswith("ICGx"):
            if ports and "GCLK" in ports and "ENA" in ports:
                g = re.fullmatch(r"(\S+?)\[0\]", ports["GCLK"])
                if g:
                    icgs[g.group(1)] = dict(inst=inst, ena=ports["ENA"])
        elif mod.startswith("dsfd_dvrly"):
            ms = re.fullmatch(r"st_(\w+?)_(\d+)", inst or "")
            if ms:
                stations.setdefault(ms.group(1), set()).add(int(ms.group(2)))
        else:                                           # a landing statement
            L = dict(module=mod, inst=inst or "?")
            why = None
            if ports is None or inst is None:
                why = "statement unreadable (unbalanced / not terminated / no instance name)"
            elif not all(p in ports for p in ("ck_f", "ck", "rs", "k", "i")):
                why = "missing port(s) " + ",".join(p for p in ("ck_f", "ck", "rs", "k", "i") if p not in ports)
            else:
                mt = TILE.match(mod)
                kc = parse_const(ports["k"])
                cf = re.fullmatch(r"(\S+?)\[(\d+)\]", ports["ck_f"])
                if mod == "ot_s81_land":
                    try:
                        d_, kw_ = int(params["D"]), int(params["KW"])
                    except (KeyError, ValueError):
                        d_ = kw_ = None
                elif mt:
                    d_, kw_ = (8, 6) if mt.group(2) else (4, 3)
                else:
                    d_ = kw_ = None
                if d_ is None:
                    why = f"tile {mod} not understood (only dsfd_dvland_<W>[l], ot_s81_land #(.D .KW))"
                elif kc is None:
                    why = f"K tie {ports['k']!r} is not a sized constant"
                elif kc[0] != kw_:
                    why = f"K tie width {kc[0]} != tile KW {kw_}"
                elif not cf:
                    why = f"ck_f {ports['ck_f']!r} is not <net>[<index>]"
                else:
                    L.update(d=d_, kw=kw_, k=kc[1], rs=ports["rs"], fck=cf.group(1), n=int(cf.group(2)),
                             width=mt.group(1) if mt else "?")
            if why:
                L["unchecked"] = why
            lands.append(L)
    return edge, lands, icgs, stations, len(INDEP_LAND.findall(re.sub(r"\bmodule\s+\w+", "", text)))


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
    d = L["d"]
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
    n, k, kw, d = L["n"], L["k"], L["kw"], L["d"]
    fails, unproven = [], []
    if L["stations"] is None:
        unproven.append(f"no st_<lane>_<i> station instances found for lane {L['lane']!r} (station count not cross-checked)")
    elif L["stations"] != n:
        fails.append(f"NETLIST: ck_f index {n} != {L['stations']} station instances")
    if k < 1 or k > 2 ** kw - 1:
        fails.append(f"K {k} outside 1..{2 ** kw - 1}")
    h = (n % 2) * T / 2.0            # odd N: the forwarded clock is inverted, the window moves up T/2 (RTL sim, N39 D8 K10)
    if L["R0"] is None or L["G"] is None:
        unproven.append("R0/G not derivable from the netlist (no ICG leaf / reset chain)")
    else:
        if L["R0"] - L["G"] != n % 2:
            fails.append(f"CAL: R0 {L['R0']} - G {L['G']} = {L['R0'] - L['G']} != N mod 2 = {n % 2}")
        if L.get("roots") and L["roots"][0] != L["roots"][1]:
            unproven.append(f"R0 and G chains end at different reset roots {L['roots']}: depths are not comparable")
    if L.get("rl_src") is None:
        unproven.append("RL (landing_reset_stages) not supplied for this tile: R0 uncertain")
    row = dl.get(L["inst"]) if dl else None
    if not row or row.get("tt") is None or row.get("ff") is None:
        unproven.append("dL at TT/FF missing (NOT PROVEN, not a pass)")
        lo = hi = None
    else:
        lo, hi = min(row["tt"], row["ff"]), max(row["tt"], row["ff"])
        th, tc = args.t_hold_ps, args.t_cqsu_ps
        if th is None or tc is None:
            unproven.append("window margins --t-hold-ps/--t-cqsu-ps not supplied")
            th, tc = th or 0.0, tc or 0.0
        w_lo = (k - d) * T + h + th
        w_hi = k * T + h - tc
        L["window_ps"] = [w_lo, w_hi]
        L["dl_ps"] = [lo, hi]
        if not (w_lo < lo and hi < w_hi):
            fails.append(f"WIN: dL {lo:.0f}..{hi:.0f} ps outside ({w_lo:.0f}, {w_hi:.0f}) ps for K {k} D {d} N {n} "
                         f"(ABSOLUTE; odd-N shift {h:.0f} ps)")
    exp_age = math.ceil(n / 2) + k + 1
    L["expected_age"] = exp_age
    p = plan.get(L["inst"]) if plan else None
    if p is None:
        unproven.append("plan row missing")
    else:
        if p.get("K") is None:
            unproven.append("plan row has no K")
        elif int(p["K"]) != k:
            fails.append(f"PLAN: K tie {k} != plan K {p['K']}")
        if p.get("age") is None:
            unproven.append("plan row has no age")
        elif int(p["age"]) != exp_age:
            fails.append(f"AGE: expected ceil(N/2)+K+1 = {exp_age} != plan age {p['age']}")
    if not (args.land_rtl and args.cg_rtl):
        unproven.append("TAG: no --land-rtl/--cg-rtl, first-word tag not simulated")
    elif row and L["R0"] is not None and L["G"] is not None:
        for corner in ("tt", "ff"):
            s = sim_tag(L, T, row[corner], args.land_rtl, args.cg_rtl)
            if s["ok"] is None:
                unproven.append(f"TAG {corner}: {s['why']}")
            elif not s["ok"]:
                fails.append(f"TAG {corner}: {s['why']}")
    L["verdict"] = "FAIL" if fails else ("NOT PROVEN" if unproven else "PROVEN")
    L["fails"], L["unproven"] = fails, unproven
    return L


def run(netlist_text, args, dl, plan):
    edge, lands, icgs, stations, indep = parse_netlist(netlist_text)
    depth = make_depth(edge)
    rl_map = getattr(args, "rl_map", None) or {}
    out = []
    for L in lands:
        if "unchecked" in L:
            L.update(verdict="UNCHECKED", fails=[], unproven=[L["unchecked"]], n=L.get("n"), k=L.get("k"), R0=None, G=None)
            out.append(L)
            continue
        if args.only and args.only not in L["inst"]:
            L.update(verdict="UNCHECKED", fails=[], unproven=["skipped by --only"], R0=None, G=None)
            out.append(L)
            continue
        lane = re.sub(r"_fck$", "", L["fck"])
        lane = lane[1:] if lane.startswith("n") else lane
        L["lane"] = lane
        L["stations"] = len(stations[lane]) if lane in stations else None
        rl = rl_map.get(L["module"], rl_map.get("*", args.rl))
        L["rl_src"] = rl
        rs = depth(L["rs"])
        L["R0"] = rs[0] + (rl or 0)
        ic = icgs.get(L["fck"])
        if ic:
            g = depth(ic["ena"])
            L["G"] = g[0]
            L["roots"] = [rs[1], g[1]]
        else:
            L["G"] = None
        out.append(check(L, args.period_ps, dl, plan, args))
    run.indep = indep
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("netlist")
    ap.add_argument("--period-ps", type=float, required=True)
    ap.add_argument("--dl")
    ap.add_argument("--plan")
    ap.add_argument("--rl", type=int, default=None, help="landing reset stages for every tile (else per --rl-map)")
    ap.add_argument("--rl-map", help="json {tile module or '*': RL} = bind table landing_reset_stages")
    ap.add_argument("--land-rtl")
    ap.add_argument("--cg-rtl")
    ap.add_argument("--t-hold-ps", type=float, default=None, help="required for PROVEN (no default margin)")
    ap.add_argument("--t-cqsu-ps", type=float, default=None, help="required for PROVEN (no default margin)")
    ap.add_argument("--only", help="check only matching instances; the rest are reported UNCHECKED (exit 2)")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    a.rl_map = json.load(open(a.rl_map)) if a.rl_map else {}
    dl = json.load(open(a.dl)) if a.dl else {}
    plan = json.load(open(a.plan)) if a.plan else {}
    res = run(open(a.netlist).read(), a, dl, plan)
    cnt = {}
    for L in res:
        cnt[L["verdict"]] = cnt.get(L["verdict"], 0) + 1
        if L["verdict"] != "PROVEN":
            print(f"{L['verdict']:10s} {L['inst']} N={L.get('n')} K={L.get('k')} R0={L.get('R0')} G={L.get('G')}: "
                  + " | ".join(L["fails"] + L["unproven"]))
    recon = run.indep == len(res)
    print("land_age_check:", len(res), "landings", cnt, "independent count", run.indep, "RECONCILED" if recon else "COUNT MISMATCH")
    if a.json:
        json.dump(res, open(a.json, "w"), indent=1, default=list)
    if cnt.get("FAIL"):
        return 1
    return 2 if (cnt.get("NOT PROVEN") or cnt.get("UNCHECKED") or not res or not recon) else 0


if __name__ == "__main__":
    sys.exit(main())
