"""CHECK-REGCAP: fixtures are the three measured failures (QC 11-29) cut to their geometry, each with its passing twin."""
import json

import kit_regcap as K

CFG = """export CORE_AREA = 4.32 4.32 1231.2 2535.84
export OT_CLAND_PINSLOT = 1
export OT_CLAND_STRIP_DENS = 1
export OT_CLAND_STRIP_ROWS = 3
"""


def _kit(tmp_path, name="t", cfg=CFG, groups=(), bound="", pins=(), sites=None, stations="", plan=None, tool=False):
    kd = tmp_path / name
    (kd / "rtl").mkdir(parents=True)
    (kd / "config.mk").write_text(cfg)
    if groups:
        body = "".join(f"  {{u_cland_{b} {{{' '.join(str(v) for v in r)}}} ring:{b}+ff}}\n" for b, r in groups)
        (kd / "landing_placement.tcl").write_text("set cland_groups {\n" + body + "}\n")
    (kd / "rtl" / f"{name}_bound.sv").write_text(bound)
    (kd / "pins.json").write_text(json.dumps([dict(bus=b, bit=i, x=x, y=y) for b, i, x, y in pins]))
    if sites:
        lines = ["set ff_bit_sites {}"]
        for (slot, stage), (x0, y0, w, rows, bits) in sites.items():
            lines.append(f"dict set ff_bit_site_cells {{{slot}}} {{1.404 0.27}}")
            per = -(-bits // rows)
            for k in range(bits):
                x = x0 + (k % per) * (w - 1.404) / max(1, per - 1)
                y = y0 + (k // per) * 0.27
                lines.append(f"dict set ff_bit_sites {{{slot},{stage},{k}}} {{{x:.4f} {y:.4f}}}")
        (kd / "ft_bit_sites.tcl").write_text("\n".join(lines) + "\n")
        (kd / "ft_stations.txt").write_text(stations)
    if plan is not None:
        (kd / "kit_plan.json").write_text(json.dumps(dict(partition_types={name: plan})))
    if tool:
        (kd / "pad_chain_site.tcl").write_text("regexp {(?:_sg[0-9]+)?}\n")
    return kd


def _ring(tmp_path, name, depth, pin_x=94.3):
    # cbn_q11 cl49ae4555 na_i22/bc_i22: 51.84 x 105.84 um S-face band, pins along x below it
    bound = (f"ot_dp_clk_landing_cas #(.W(517), .DEPTH({depth}), .STATUS_REG(1)) u_cland_bc_i22 (.clk(c));\n")
    pins = [("bc_i22", i, pin_x + i * (0.17 if pin_x > 60 else 0.1), 0.1) for i in range(517)]
    return _kit(tmp_path, name, groups=[("bc_i22", (19.44, 108.288, 71.28, 214.128))], bound=bound, pins=pins)


def test_ring_flop_count_matches_the_place_logs():
    assert abs(K.ring_flops(517, 8) - 5426) / 5426 < 0.01
    assert abs(K.ring_flops(517, 4) - 2993) / 2993 < 0.01


def test_strip_law_replays_the_kit_log():
    law = K.strip_law(5426, (19.44, 108.288, 71.28, 214.128), 4.32, 1.0, 3)
    assert (law["nc"], law["need"], law["fit"], law["rows"]) == (43, 3, 2, 2)   # "needs 3, band fits 2, 43 columns"
    assert abs(law["dens"] - 2.68) < 0.01                                       # "2.68 flops/um2 at rows 1"


def test_overfull_ring_flags_and_the_fix_clears_it(tmp_path):
    kd = _ring(tmp_path, "q11", 8)
    rows = []
    lines = K.findings(kd, fix_rows=rows)
    assert len(lines) == 1 and "RING q11 bc_i22" in lines[0] and rows
    law = K.strip_law(K.ring_flops(517, 8), rows[0]["new"], 4.32, 1.0, 3)
    assert law["fit"] >= law["need"] and law["final"] <= K.RING_FINAL_MAX


def test_same_ring_under_its_own_pins_is_silent(tmp_path):
    # the signed twin: slice_station__t25 ft2_i / sle_hc0 rsf_i have the same short strip, pins over the band, GRT 0
    assert K.findings(_ring(tmp_path, "t25", 8, pin_x=19.5)) == []


def test_depth4_sibling_ring_is_silent(tmp_path):
    assert K.findings(_ring(tmp_path, "q11s", 4)) == []


def test_ring_with_no_clear_space_reports_plan_change(tmp_path):
    kd = _ring(tmp_path, "q11p", 8)
    box = dict(inst="m", origin_um=[0, 0], outline_um=[1200, 105])
    box2 = dict(inst="n", origin_um=[75, 105], outline_um=[1000, 100])
    box3 = dict(inst="o", origin_um=[0, 217], outline_um=[1200, 900])
    (kd / "kit_plan.json").write_text(json.dumps(dict(partition_types=dict(q11p=dict(hard_cores=[box, box2, box3])))))
    rows = []
    lines = K.findings(kd, fix_rows=rows)
    assert "NEEDS PLAN CHANGE" in lines[0] and not rows


def _bank(tmp_path, name, w):
    # x_fe_stm_p1 st3 (545 flops, 29.5 x 18.6, horizontal lane) with x_ctl_su_c_p1 st1 overlapping and turning south
    sites = {("fe", 3): (287.28, 1507.41, w, 69, 545), ("su", 1): (272.16, 1517.4, 25.16, 88, 553)}
    stations = ("fe 4 E W 613.4 1532.6 461.7 1528.5 380.0 1520.0 301.0 1516.0\n"
                "su 3 N S 284.0 1900.0 284.0 1529.0 250.0 1253.0\n")
    pins = [("fe_o", i, 0.0, 1510.0) for i in range(4)] + [("su_o", i, 250.0, 0.0) for i in range(4)]
    return _kit(tmp_path, name, sites=sites, stations=stations, pins=pins)


def test_dense_bank_with_turning_bus_flags_and_wider_bank_is_silent(tmp_path):
    rows = []
    lines = K.findings(_bank(tmp_path, "sc", 29.48), fix_rows=rows)
    assert len(lines) == 1 and "BANK (advisory) sc fe st3" in lines[0] and "su" in lines[0]
    assert K.stoppers(lines) == [] and K.main([str(tmp_path / "sc"), "--stop"]) == 0
    assert rows and rows[0]["new_x"][1] - rows[0]["new_x"][0] > 50
    assert K.findings(_bank(tmp_path, "sc_wide", rows[0]["new_x"][1] - rows[0]["new_x"][0])) == []


def _pad(tmp_path, name, seg, mode, seats=False):
    chains = []
    for i in range(515):
        for s in (("_sg0", "_sg1") if seg else ("",)):
            chains.append(f"ot_dp_dly #(.W(1), .D({6 if seg else 12})) u_pd12_na_i00_{i}{s} (.clk(clk));")
    plan = dict(relay_sites={f"u_pd12_na_i00_{i}.r[0]": [1, 1] for i in range(515)} if seats else {})
    return _kit(tmp_path, name, cfg=CFG + (f"export OT_PAD_CHAIN_SITE = {mode}\n" if mode else ""),
                bound="\n".join(chains), pins=[("na_i00", i, 94.46 + i * 0.173, 2566.0) for i in range(515)],
                plan=plan, tool=bool(mode))


def test_collapsed_segmented_pad_flags(tmp_path):
    for name, mode, tool in (("off", "", ""), ("oldtool", "auto", "# no segment support\n")):
        kd = _pad(tmp_path, f"q00{name}", True, mode)
        if tool:
            (kd / "pad_chain_site.tcl").write_text(tool)
        lines = K.findings(kd)
        assert len(lines) == 1 and "PAD" in lines[0] and "6180 flops" in lines[0]


def test_sited_pads_are_silent(tmp_path):
    assert K.findings(_pad(tmp_path, "f", True, "auto")) == []     # the fix: segment-aware tool enabled
    assert K.findings(_pad(tmp_path, "n", False, "")) == []        # unsegmented unsited: signed types route with it
    assert K.findings(_pad(tmp_path, "s", True, "auto", seats=True)) == []


def test_report_only_by_default_and_stop_is_per_kit(tmp_path, capsys):
    kd = _ring(tmp_path, "q11", 8)
    assert K.main([str(kd)]) == 0
    assert K.main([str(kd), "--stop"]) == 1
    assert K.main([str(_ring(tmp_path, "ok", 4)), "--stop"]) == 0
    assert "WARN REGCAP" in capsys.readouterr().out


def test_empty_kit_is_silent(tmp_path):
    assert K.findings(_kit(tmp_path, "e")) == []


def test_gen_lint_reports_and_stops_only_on_request(tmp_path, monkeypatch):
    import kit_gen_lint
    kd = _ring(tmp_path, "q11", 8)
    monkeypatch.delenv("OT_REGCAP", raising=False)
    rec = kit_gen_lint.lint(kd, yosys=False)
    assert any("REGCAP RING" in w for w in rec["regcap"]) and "regcap" not in rec["checks"]
    assert not any(i.startswith("regcap") for i in rec["issues"])
    monkeypatch.setenv("OT_REGCAP", "stop")
    rec = kit_gen_lint.lint(kd, yosys=False)
    assert rec["checks"]["regcap"]["verdict"] == "FAIL" and rec["verdict"] == "FAIL"
    monkeypatch.setenv("OT_REGCAP", "off")
    assert kit_gen_lint.lint(kd, yosys=False)["regcap"] == []
