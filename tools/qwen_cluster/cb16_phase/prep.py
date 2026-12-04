#!/usr/bin/env python3
"""CB16 leg-phase bench generator (QC-CB16, recipe CONS-QC/CB16-CHECK.md section 2).

Carves 13 partitions (the 12 on the four paths + sl_E0_hc2, which relays sl_E0_hc1's count origin) byte-for-byte from the
bound top, turns the two control straps into carve inputs (in the carved copy only), derives every region's clock phase and
count origin from the plan feed and count_aligned sidecar (checked against every crossing's ring window), and writes
OUT/tb_cb16_phase.sv + OUT/files.f.  Bind and source snapshots are only read.

    prep.py --bind B --out OUT
"""
import argparse, collections, hashlib, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "qwen_tokfunc" / "xdie_bound"))
import bound_carve  # noqa: E402

SEEDS = ("sl_E0_ctl sl_E0_hc0 sl_E0_hc1 sl_E0_hc2 sl_E0_fw sl_E0_st_a sl_E0_su_l1 sl_E0_stm sl_E0_su_c "
         "c_E0_bn_00 c_E0_bn_01 c_E0_bf_00 c_E0_tn_00").split()
T, HI = 833, 416
E0 = 1000          # region origin edge = E0 + N (N = physical origin count of the region)
B0 = 600           # first beat, ctl edges after the ctl origin
# hop probes: first rise of the go bit (bit 0 of tap.hw / the corridor word) at each hop of both legs; (name, signal in
# the carve, partition whose clock region launches it)
# (the two b_hw_* probes never fire: bit 0 of b_hw_hc*_o is cid[0], not go; the hop table starts at xh a_d)
PROBES = [("src", "sl_E0_ctl.w_u_tap_hw", "sl_E0_ctl")]
for _l, _hops in (
        ("a", [("b_hw_ctl_out", "x_sl_E0_ctl_b_hw_hc0_o_sl_E0_st_a", "sl_E0_ctl"),
               ("b_hw_at_xh", "x_sl_E0_st_a_b_hw_ctl_hc0_o_sl_E0_hc0", "sl_E0_st_a"),
               ("xh_a_d", "sl_E0_hc0.u_u_xh0.a_d", "sl_E0_hc0"), ("xh_s_d", "sl_E0_hc0.u_u_xh0.s_d", "sl_E0_hc0"),
               ("xh_n_d", "sl_E0_hc0.u_u_xh0.n_d", "sl_E0_hc0"),
               ("hc_cw_s", "x_sl_E0_hc0_cw_s0_sl_E0_st_a", "sl_E0_hc0"),
               ("s1_st_a", "x_sl_E0_st_a_cws0_o_sl_E0_fw", "sl_E0_st_a"),
               ("s2_fw", "x_sl_E0_fw_cws0_o_sl_E0_su_l1", "sl_E0_fw"),
               ("s3_su_l1", "x_sl_E0_su_l1_cws0_o_c_E0_bn_00", "sl_E0_su_l1"),
               ("bn00_out", "x_c_E0_bn_00_bc_o01_c_E0_bn_01", "c_E0_bn_00"),
               ("bn01_out", "x_c_E0_bn_01_bc_o03_c_E0_bf_00", "c_E0_bn_01"),
               ("tn_hc_cw_n", "x_sl_E0_hc0_cw_n0_c_E0_tn_00", "sl_E0_hc0")]),
        ("b", [("b_hw_ctl_out", "x_sl_E0_ctl_b_hw_hc1_o_sl_E0_hc1", "sl_E0_ctl"),
               ("xh_a_d", "sl_E0_hc1.u_u_xh1.a_d", "sl_E0_hc1"), ("xh_s_d", "sl_E0_hc1.u_u_xh1.s_d", "sl_E0_hc1"),
               ("xh_n_d", "sl_E0_hc1.u_u_xh1.n_d", "sl_E0_hc1"),
               ("hc_cw_s", "x_sl_E0_hc1_cw_s1_sl_E0_ctl", "sl_E0_hc1"),
               ("s1_ctl", "x_sl_E0_ctl_cws1_o_sl_E0_stm", "sl_E0_ctl"),
               ("s2_stm", "x_sl_E0_stm_cws1_o_sl_E0_su_c", "sl_E0_stm"),
               ("s3_su_c", "x_sl_E0_su_c_cws1_o_c_E0_bn_00", "sl_E0_su_c"),
               ("bn00_out", "x_c_E0_bn_00_bc_o11_c_E0_bn_01", "c_E0_bn_00"),
               ("bn01_out", "x_c_E0_bn_01_bc_o13_c_E0_bf_00", "c_E0_bn_01"),
               ("tn_hc_cw_n", "x_sl_E0_hc1_cw_n1_c_E0_tn_00", "sl_E0_hc1")])):
    PROBES += [(f"{_l}.{n}", sig, part) for n, sig, part in _hops]
CTRL = {"cb16_strap_bf": ("c_E0_bf_00", "strap_r8pad_u_t_0_1_n_a_in"),
        "cb16_strap_tn": ("c_E0_tn_00", "strap_r8pad_u_t_0_1_n_a_in")}


# KIT STATIONS: the bound-only wrappers lack the source-side stations the kit inserts (kit_istations.py); the lane table
# counts them.  They are transplanted verbatim from the live plan's kit RTL (r002m ttclk kit wave, <type>_bound.sv) into
# copies of the bound wrappers.  Only the buses that lie on (or beside) the four leg paths:
KIT = {"sle_ctl__cla4f6f12f": ("398b3e6e", ["b_hw_hc0_o", "b_hw_hc1_o", "b_hw_hc2_o"]),
       "cbn_q01__clab6e67f2": ("ac390aec", ["bc_o03", "bc_o13", "y_o12"])}


def graft(bound_rtl, kit_dir, typ, md5, buses, out):
    src = (bound_rtl / f"{typ}.sv").read_text().splitlines()
    kf = kit_dir / f"{typ}_bound.sv.{md5}"
    assert hashlib.md5(kf.read_bytes()).hexdigest().startswith(md5), kf
    kit = kf.read_text().splitlines()
    rec = []
    for bus in buses:
        ists = [l for l in kit if re.search(rf"\bu_ist_{bus}_\d+ \(", l)]
        wires = [l for l in kit if re.match(rf"\s*wire\s.*\b{bus}_is\d+_e?q\b", l)]
        kb = [l for l in kit if re.search(rf"\bu_bout_{bus} \(", l)]
        bi = [i for i, l in enumerate(src) if re.search(rf"\bu_bout_{bus} \(", l)]
        assert ists and len(wires) == 2 * len(ists) and len(kb) == 1 and len(bi) == 1, (typ, bus, len(ists), len(wires))
        pin = lambda l, p: re.search(rf"\.{p}\(((?:[^()]|\([^()]*\))*)\)", l).group(1)
        old = src[bi[0]]
        # the kit's first station must take exactly what the bound out register took; the out register then takes the last
        assert pin(old, "d") == pin(ists[0], "d") and pin(old, "ea") == pin(ists[0], "ea"), (typ, bus, "source differs")
        n = len(ists)
        assert pin(kb[0], "d") == f"{bus}_is{n-1}_q" and pin(kb[0], "q") == pin(old, "q"), (typ, bus, "out differs")
        rst = pin(old, "rst_n")
        new = [re.sub(r"\.rst_n\([^()]*\)", f".rst_n({rst})", l) for l in ists]
        bout = old.replace(f".d({pin(old, 'd')})", f".d({bus}_is{n-1}_q)").replace(f".ea({pin(old, 'ea')})",
                                                                              f".ea({bus}_is{n-1}_eq)")
        src[bi[0]:bi[0] + 1] = wires + new + [bout]
        rec.append(dict(type=typ, bus=bus, stations=n, names=[f"u_ist_{bus}_{j}" for j in range(n)], kit_file=kf.name))
    out.write_text("\n".join(src) + "\n")
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bind", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--kit", type=Path, default=Path("/srv/opentallas-scratch2/claude/QC-CB16/kit"),
                    help="kit RTL <type>_bound.sv.<md5> copies; 'none' = bound-only wrappers (NOT DECISIVE)")
    a = ap.parse_args()
    B, O = a.bind, a.out
    P = Path(str(B)[:str(B).index("_bind_")] + "_postbind_1201174028")
    D = P / "physical/die_plan/qwen_compute"
    side = json.load(open(D / "qc_start_1106/runtime/zz_sidecar_n46r4_final_preview.json"))["count_aligned"]
    bcl = json.load(open(B / "bind_clock_landings.json"))
    feed = json.load(open(D / "plan_of_record/feed_s4q9m.json"))
    rep = bound_carve.carve(B / "rtl/qwen_compute_bound_top.sv", SEEDS, "qc_cb16_carve", O)
    v = (O / "qc_cb16_carve.v").read_text()

    # ---- control straps: constant -> carve input, in the carved copy only ----
    strap_default = {}
    lines, cur, hit = v.splitlines(), None, set()
    for i, ln in enumerate(lines):
        for s in SEEDS:
            if ln.rstrip().endswith(f" {s} ("):
                cur = s
        for port, (inst, pin) in CTRL.items():
            if cur == inst and ln.strip().startswith(f".{pin}("):
                strap_default[port] = ln.strip().split("(", 1)[1].rstrip(",").rstrip(")")
                lines[i] = ln.replace(strap_default[port], port)
                hit.add(port)
    assert hit == set(CTRL), hit
    v = "\n".join(lines) + "\n"
    v = v.replace("module qc_cb16_carve (\n",
                  "module qc_cb16_carve (\n" + "".join(f"    input  wire [3:0] {p},\n" for p in CTRL), 1)
    (O / "qc_cb16_carve.v").write_text(v)

    # ---- regions: which partitions hang on which clock_region net ----
    region_of = {}
    for n, i in rep["inputs"].items():
        if n.startswith("clk_region_"):
            for r in i["readers"]:
                region_of.setdefault(r.split(".")[0], set()).add(n[len("clk_region_"):])
    assert all(len(x) == 1 for x in region_of.values()) and set(region_of) == set(SEEDS), region_of
    region_of = {k: next(iter(x)) for k, x in region_of.items()}
    regions = sorted(set(region_of.values()))
    arr = {}
    for rg in regions:
        vals = {feed["leaf_arrival_tt_ps"][q] for q in SEEDS if region_of[q] == rg and q in feed["leaf_arrival_tt_ps"]}
        assert len(vals) == 1, (rg, vals)
        arr[rg] = int(round(vals.pop()))

    # ---- count origins: N' differences from every internal crossing (sched = K + 1 + N'dst - N'src) ----
    ports = [(p, side["ports"][p["port"]]) for p in bcl["ports"]
             if p["src"] in SEEDS and p["dst"] in SEEDS and p["port"] in side["ports"]]
    adj = collections.defaultdict(list)
    for p, q in ports:
        d = q["sched_lat"] - q["K"] - 1
        adj[p["src"]].append((p["dst"], d)); adj[p["dst"]].append((p["src"], -d))
    Np, st = {"sl_E0_ctl": 0}, ["sl_E0_ctl"]
    while st:
        x = st.pop()
        for y, d in adj[x]:
            if y not in Np:
                Np[y] = Np[x] + d; st.append(y)
            else:
                assert Np[y] == Np[x] + d, ("origin loop mismatch", x, y)
    assert set(Np) == set(SEEDS), set(SEEDS) - set(Np)
    # frame offsets: from the feed; a partition without an entry takes its clock region mate's (same clock)
    f = {}
    for q in SEEDS:
        c = {feed["frame_offset"][m] for m in SEEDS if region_of[m] == region_of[q] and m in feed["frame_offset"]}
        assert len(c) == 1, (q, c)
        f[q] = c.pop()
    N = {q: Np[q] - f[q] for q in SEEDS}
    for q, pi in ((q, side["parts"][q]) for q in SEEDS):
        if pi["role"] == "relay":
            assert N[q] == N[pi["src"]] + pi["stages"], ("relay count", q, N[q], pi)
    window = []
    for p, q in ports:
        L = ((q["K"] + N[p["dst"]] - N[p["src"]]) * T + arr[region_of[p["dst"]]] - arr[region_of[p["src"]]]) / T
        assert 0.5 <= L <= 3.5, ("ring window", p["port"], L)
        window.append(L)
    origin_part = {pi["region"]: q for q, pi in side["parts"].items() if q in SEEDS and pi["role"] == "origin"}
    # pst_<region> drives the origin partition of that region
    pst = {}
    for n, i in rep["inputs"].items():
        if n.startswith("pst_"):
            parts = {r.split(".")[0] for r in i["readers"]}
            assert len(parts) == 1
            q = parts.pop()
            assert side["parts"][q]["role"] == "origin", (n, q)
            pst[n] = q
    assert sorted(pst.values()) == sorted(q for q in SEEDS if side["parts"][q]["role"] == "origin")

    # ---- testbench ----
    ins = rep["inputs"]
    kinds = collections.defaultdict(list)
    for n in ins:
        if n.startswith("clk_region_"): kinds["clock"].append(n)
        elif n.startswith("pst_"): kinds["origin_start"].append(n)
        elif n.startswith("rstw_"): kinds["reset"].append(n)
        elif n.startswith("stw_"): kinds["start"].append(n)
        else: kinds["tied0"].append(n)
    L = ["`timescale 1ps/1ps", "// GENERATED by prep.py", "module tb_cb16_phase;"]
    for p in CTRL:
        L.append(f"  reg [3:0] {p} = {strap_default[p]};")
    for n, i in ins.items():
        w = f"[{i['width']-1}:0] " if i["width"] > 1 else ""
        L.append(f"  reg {w}{n} = '0;")
    for n, i in rep["outputs"].items():
        w = f"[{i['width']-1}:0] " if i["width"] > 1 else ""
        L.append(f"  wire {w}{n};")
    allp = list(CTRL) + list(ins) + list(rep["outputs"])
    L.append("  qc_cb16_carve dut (" + ", ".join(f".{n}({n})" for n in allp) + ");")
    for rg in regions:
        L.append(f"  initial begin #({arr[rg]}); forever begin clk_region_{rg} = 1; #{HI}; clk_region_{rg} = 0; #{T-HI}; end end")
    # edge e of region rg is at time arr + e*T
    for n in kinds["reset"]:
        L.append(f"  initial begin #({100*T}+50); {n} = 1; end")
    for n in kinds["start"]:
        L.append(f"  initial begin #({140*T}+50); {n} = 1; end")
    for n, q in pst.items():
        e = E0 + N[q]
        L.append(f"  initial begin #({arr[region_of[q]]} + {e-4}*{T} + 100); {n} = 1; end  // {q}: readers see start at edge {e}")
    ctl = region_of["sl_E0_ctl"]
    first = E0 + N["sl_E0_ctl"] + B0
    L += [
        "  // source: sl_E0_ctl.u_u_tap.hw forced (go, ib); fill word 0",
        "  reg [1566:0] hw = '0;",
        "  reg hw_seen = 0;",
        "  integer seed, pat, edge_no, beat, k, gap, nbeat, i;",
        "  reg [63:0] x;",
        "  integer gaps0 [0:15] = '{0,0,0,3,1,0,7,2,0,0,0,5,1,13,0,4};",
        "  integer gaps1 [0:15] = '{9,0,4,0,0,2,0,0,0,0,11,1,0,6,3,0};",
        "  initial begin",
        "    if (!$value$plusargs(\"SEED=%d\", seed)) seed = 1;",
        "    if (!$value$plusargs(\"PAT=%d\", pat)) pat = 0;",
        "    if (!$value$plusargs(\"NBEAT=%d\", nbeat)) nbeat = 16;",
        "    void'($value$plusargs(\"SBF=%d\", cb16_strap_bf));",
        "    void'($value$plusargs(\"STN=%d\", cb16_strap_tn));",
        "    $display(\"CFG seed=%0d pat=%0d nbeat=%0d strap_bf=%0d strap_tn=%0d\", seed, pat, nbeat, cb16_strap_bf, cb16_strap_tn);",
        "    force dut.sl_E0_ctl.w_u_tap_hw = hw;",
        f"    #({arr[ctl]} + {first}*{T} - {HI});",
        "    for (beat = 0; beat < nbeat; beat = beat + 1) begin",
        "      hw = '0; hw[0] = 1'b1;",
        "      x = 64'(seed) * 64'h9E3779B97F4A7C15 ^ 64'(beat + 1) * 64'hBF58476D1CE4E5B9;",
        "      for (k = 0; k < 379; k = k + 1) begin x = x ^ (x << 13); x = x ^ (x >> 7); x = x ^ (x << 17); hw[1+k] = x[0]; end",
        "      $display(\"SRC %0d %0d %h\", $time, beat, hw[379:1]);",
        f"      #{T};",
        "      hw = '0;",
        "      gap = pat == 1 ? gaps1[beat % 16] : gaps0[beat % 16];",
        f"      if (gap > 0) #(gap * {T});",
        "    end",
        "  end",
        "  // hop probes",
        *[f"  wire pr{i} = dut.{sig}[0]; reg pd{i} = 0; always @(posedge pr{i}) if (hw_seen && !pd{i}) begin pd{i} = 1; "
          f"$display(\"PROBE {name} {part} %0d\", $time); end" for i, (name, sig, part) in enumerate(PROBES)],
        "  initial begin #(1); wait (hw[0] === 1'b1); hw_seen = 1; end",
        f"  initial begin #({max(arr.values())} + {first + 900}*{T}); $display(\"TB_DONE %0d\", $time); $finish; end",
        "endmodule"]
    (O / "tb_cb16_phase.sv").write_text("\n".join(L) + "\n")

    # ---- file list: the bind's own list, tile macro replaced by the face stub, plus the node leaf closure ----
    files = [x for x in (B / "bind.f").read_text().split() if x]
    drop = ("qfd_tile_nk_rp2_romleaf_rr.sv",)
    files = list(dict.fromkeys(x for x in files if not x.endswith(drop)))
    grafted = []
    if str(a.kit) != "none":
        (O / "wrap").mkdir(exist_ok=True)
        for typ, (md5, buses) in KIT.items():
            w = O / "wrap" / f"{typ}.sv"
            grafted += graft(B / "rtl", a.kit, typ, md5, buses, w)
            hit = [i for i, x in enumerate(files) if x.endswith(f"/{typ}.sv")]
            assert len(hit) == 1, (typ, hit)
            files[hit[0]] = str(w)
    rings = sorted({f"{p['dst']}.u_cland_{p['dst_bus']}" for p, _ in ports})
    # two-leg nodes whose legs are both tile outputs of the same partition (from the bound wrapper)
    nodes = {}
    for q in SEEDS:
        if not q.startswith("c_"):
            continue
        t = (B / "rtl" / f"{rep['seeds'][q]}.sv").read_text()
        for node, leg, src in re.findall(r"u_r8b_strap_r8pad_(u_t_\d_\d)_n_([ab])_in_f \(\.clk\(clk\), \.d\(w_(u_t_\d_\d)_t_out", t):
            nodes.setdefault(f"{q}.{node}", {})[leg] = f"{q}.{src}"
    json.dump(dict(internal_rings=rings, nodes=nodes, T=T, hi=HI, kit_stations=grafted, bind=str(B), source=str(P), top_sha256=rep["top_sha256"], seeds=rep["seeds"], region_of=region_of,
                   arrival_ps=arr, probes=[(n, p) for n, _, p in PROBES], frame_offset=f, N=N, E0=E0, first_beat_ctl_edge=first, crossings=len(ports),
                   ring_lag_T=[min(window), max(window)], strap_default=strap_default,
                   inputs={k: sorted(x) for k, x in kinds.items()}),
              open(O / "prep.json", "w"), indent=1)
    (O / "files.f").write_text("\n".join(files) + "\n")
    print("kit stations transplanted:", [(g["type"], g["bus"], g["stations"]) for g in grafted])
    print(f"regions {len(regions)}, crossings {len(ports)} in window [{min(window):.2f},{max(window):.2f}] T, "
          f"N {N}, straps {strap_default}, tied-0 inputs {len(kinds['tied0'])}")


if __name__ == "__main__":
    main()
