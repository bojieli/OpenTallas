"""PAD-HOP-FORM 12-25: pad_hop_forms.py (latch or buffer per pad hop) and its use in kit_dly_lockup.py."""
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_dly_lockup as dl  # noqa: E402
import pad_hop_forms as pf  # noqa: E402
from test_kit_dly_lockup import CELLS, RTL  # noqa: E402

LIM = {"status": "released", "rows": [{"dist_um": [0, 250], "w_max_ps": 100, "latch": [-50, 400], "buffer": [-400, -61], "prefer": "latch"},
                {"dist_um": [250, 400], "w_max_ps": 100, "latch": None, "buffer": [-200, 35], "prefer": "buffer"}]}
TAPS = {"clk_t1": {"w_ps": 72.8, "offset_ps": 0.0}, "clk_t2": {"w_ps": 60.0, "offset_ps": 10.0}, "clk_t3": {"w_ps": 60.0, "offset_ps": -80.0}}
HOPS = [("u_fl_a_i", "a", 120, "clk_t1", "clk_t2"), ("u_fl_a_sg1", "a", 90, "clk_t2", "clk_t2"), ("u_fl_b_i", "b", 300, "clk_t1", "clk_t2")]


def setup(tmp_path, hops=HOPS, lim=LIM, taps=TAPS, proof=True):
    (tmp_path / "proof.txt").write_text("hold report\n")
    lim = json.loads(json.dumps(lim))
    if proof:
        lim["buffer_proof"] = {"file": "proof.txt", "sha256": hashlib.sha256(b"hold report\n").hexdigest()}
    (tmp_path / "l.json").write_text(json.dumps(lim))
    (tmp_path / "t.json").write_text(json.dumps(taps))
    (tmp_path / "h.tsv").write_text("latch\tword\tkind\tdist_um\tpin_um\tfrom_tap\tto_tap\n" + "".join(
        "\t".join(map(str, h if len(h) == 7 else (h[0], h[1], "reg", h[2], h[2], *h[3:]))) + "\n" for h in hops))
    return [str(tmp_path / "h.tsv"), "--limits", str(tmp_path / "l.json"), "--taps", str(tmp_path / "t.json"), "--root", str(tmp_path)]


def build(tmp_path, **kw):
    a = setup(tmp_path, **kw)
    return pf.main(["build", *a, "--type", "kv3_x", "--out", str(tmp_path / "f.json"), "--pairs", str(tmp_path / "p.tsv"),
                    "--clock-targets", str(tmp_path / "c.txt")])


def forms(tmp_path):
    return json.loads((tmp_path / "f.json").read_text())["forms"]


def test_forms_pairs_and_clock_targets(tmp_path):
    assert build(tmp_path) == 0
    assert forms(tmp_path) == {"u_fl_a_i": "latch", "u_fl_a_sg1": "latch", "u_fl_b_i": "buffer"}
    rows = [x.split("\t") for x in (tmp_path / "p.tsv").read_text().splitlines()]
    assert rows[0][:3] == ["from_tap", "to_tap", "hops"] and ["clk_t1", "clk_t2", "1", "300", "300", "buffer"] in [r[:6] for r in rows]
    assert ["clk_t2", "clk_t2"] in [r[:2] for r in rows]
    assert (tmp_path / "c.txt").read_text() == "# cap_ps 50\nclk_t1 clk_t2 35.0\n"


@pytest.mark.parametrize("kw,msg", [
    (dict(proof=False), "hold proof is missing"),
    (dict(taps={**TAPS, "clk_t2": {"offset_ps": 10.0}}), "tap clk_t2: no w_ps"),
    (dict(taps={**TAPS, "clk_t2": {"w_ps": 60.0}}), "tap clk_t2: no offset_ps"),
    (dict(taps={k: v for k, v in TAPS.items() if k != "clk_t1"}), "tap clk_t1: no w_ps"),
    (dict(taps={**TAPS, "clk_t1": {"w_ps": 150.0, "offset_ps": 0.0}}), "no limit for 120 um at W 150.0"),
    (dict(hops=[("u_fl_b_i", "b", 500, "clk_t1", "clk_t2")]), "no limit for 500 um"),
    (dict(hops=HOPS + [("u_fl_a_i", "z", 10, "clk_t1", "clk_t2")]), "named twice"),
    (dict(hops=[("u_fl_a_i", "a", "", "clk_t1", "clk_t2")]), "dist_um: no value"),
    (dict(hops=HOPS[:1] + [("u_fl_a_x", "a", 300, "clk_t1", "clk_t2")]), "no form fits all 2 hops")])
def test_stops_and_writes_nothing(tmp_path, capsys, kw, msg):
    assert build(tmp_path, **kw) == 2 and msg in capsys.readouterr().out
    assert not (tmp_path / "f.json").exists() and not (tmp_path / "p.tsv").exists()


def test_a_detour_does_not_help_the_buffer_hold(tmp_path, capsys):
    lim = {**LIM, "rows": [{"dist_um": [0, 250], "w_max_ps": 100, "latch": None, "buffer": [-400, 5], "prefer": "buffer"}, LIM["rows"][1]]}
    assert build(tmp_path, lim=lim, hops=[("u_fl_b_i", "b", "reg", 300, 300, "clk_t1", "clk_t2")]) == 0
    assert build(tmp_path, lim=lim, hops=[("u_fl_b_i", "b", "reg", 300, 200, "clk_t1", "clk_t2")]) == 2      # s +10: 35 at 300 um, 5 at 200 um
    assert "no form fits" in capsys.readouterr().out


@pytest.mark.parametrize("hop,core,rc,msg", [(("u_fl_c_o", "c", "core", 140, 90, "clk_t1", "clk_t2"), 150, 0, "1 core hops NOT CALCULATED"),
                                             (("u_fl_c_o", "c", "core", 160, 90, "clk_t1", "clk_t2"), 150, 2, "one more register"),
                                             (("u_fl_c_o", "c", "core", 140, 90, "clk_t1", "clk_t2"), None, 2, "no rule for hops to a core pin"),
                                             (("u_fl_c_o", "c", "x", 140, 90, "clk_t1", "clk_t2"), 150, 2, "is not reg or core"),
                                             (("u_fl_c_o", "c", "reg", 90, 140, "clk_t1", "clk_t2"), 150, 2, "is above the wire path")])
def test_core_hops_and_columns(tmp_path, capsys, hop, core, rc, msg):
    lim = {**LIM, "core": {"latch_max_um": core}} if core else LIM
    assert build(tmp_path, lim=lim, hops=[*HOPS, hop]) == rc and msg in capsys.readouterr().out
    if rc == 0:
        assert json.loads((tmp_path / "f.json").read_text())["not_calculated"] == ["u_fl_c_o"] and forms(tmp_path)["u_fl_c_o"] == "latch"


def test_word_gets_one_form(tmp_path):
    # t1 -> t3 is s -80: only a buffer fits the short hop, so the long hop of the word decides nothing else
    assert build(tmp_path, hops=[("u_fl_a_i", "a", 120, "clk_t1", "clk_t3"), ("u_fl_a_sg1", "a", 300, "clk_t1", "clk_t3")]) == 0
    assert set(forms(tmp_path).values()) == {"buffer"}
    t = (tmp_path / "c.txt").read_text()
    assert "# NOT SYMMETRIC clk_t1 clk_t3 buffer: s must be -200.0 .. -61.0 ps" in t and "\nclk_t1 clk_t3 " not in t


@pytest.mark.parametrize("cap_a,rc", [(400.0, 0), (440.0, 1), (None, 1)])
def test_check_reads_real_arrivals_per_hop(tmp_path, capsys, cap_a, rc):
    assert build(tmp_path) == 0
    arr = [("u_fl_a_i", 380.0, 390.0), ("u_fl_a_sg1", 380.0, 380.0)] + ([("u_fl_b_i", 395.0, cap_a)] if cap_a else [])
    (tmp_path / "a.tsv").write_text("latch\tlaunch_ps\tcapture_ps\n" + "".join("\t".join(map(str, x)) + "\n" for x in arr))
    a = setup(tmp_path)
    assert pf.main(["check", a[0], str(tmp_path / "f.json"), *a[1:], "--arrivals", str(tmp_path / "a.tsv")]) == rc
    out = capsys.readouterr().out
    assert (("PASS" in out) if rc == 0 else ("u_fl_b_i" in out))


def test_check_refuses_other_limits(tmp_path, capsys):
    assert build(tmp_path) == 0
    (tmp_path / "a.tsv").write_text("latch\tlaunch_ps\tcapture_ps\n")
    a = setup(tmp_path, lim={**LIM, "rows": LIM["rows"][::-1]})
    assert pf.main(["check", a[0], str(tmp_path / "f.json"), *a[1:], "--arrivals", str(tmp_path / "a.tsv")]) == 2
    assert "another limits file" in capsys.readouterr().out


def test_kit_entry_checks_type_and_proof(tmp_path):
    assert build(tmp_path) == 0
    assert pf.load_forms(tmp_path / "f.json", "kv3_x", tmp_path) == ["u_fl_b_i"]
    with pytest.raises(pf.FormError, match="not for kv3_y"):
        pf.load_forms(tmp_path / "f.json", "kv3_y", tmp_path)
    (tmp_path / "proof.txt").write_text("other\n")
    with pytest.raises(pf.FormError, match="missing or changed"):
        pf.load_forms(tmp_path / "f.json", "kv3_x", tmp_path)


def test_preliminary_limits_make_no_counting_kit(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_HOP_FORMS_TRIAL", raising=False)
    assert build(tmp_path, lim={**LIM, "status": "preliminary"}) == 0
    with pytest.raises(pf.FormError, match="no counting kit"):
        pf.load_forms(tmp_path / "f.json", "kv3_x", tmp_path)
    monkeypatch.setenv("OT_HOP_FORMS_TRIAL", "1")
    assert pf.load_forms(tmp_path / "f.json", "kv3_x", tmp_path) == ["u_fl_b_i"]


def test_limits_without_status_stop(tmp_path, capsys):
    assert build(tmp_path, lim={"rows": LIM["rows"]}) == 2 and "status must be" in capsys.readouterr().out


def test_plan_key(tmp_path, monkeypatch):
    import gen_phys
    assert build(tmp_path) == 0
    monkeypatch.setattr(gen_phys, "HOP_FORM_ROOT", tmp_path)
    b = {"r_dly_lockup": {"kv3": {"hop_forms": {"kv3_x": "f.json"}}}}
    assert gen_phys.dly_lockup_cfg(b, "kv3_x")["buf"] == ["u_fl_b_i"] and "buf" not in gen_phys.dly_lockup_cfg(b, "kv3_xe")
    b = {"r_dly_lockup": {"kv3": {"ring_stages": {"kv3_x": True, "kv3_y": False}}}}
    assert gen_phys.dly_lockup_cfg(b, "kv3_x")["ring_stages"] is True
    assert not any("ring_stages" in gen_phys.dly_lockup_cfg(b, t) for t in ("kv3_xe", "kv3_y"))


# ---- the kit pass
def lk(txt=RTL, **kw):
    return dl.apply(txt, seg=8, core_types={"core"}, **kw)


def test_absent_is_identity_and_buffer_replaces_the_latch(tmp_path):
    base = lk()
    assert lk(buf=None) == base and "ot_dp_pbuf" not in base[0]
    names = [next(x["inst"] for x in base[1] if x["kind"] == k) for k in ("in", "seg", "out")]
    txt, lat, st = lk(buf=names)
    assert st["buffer_names"] == sorted(names) and st["buffers_missing"] == [] and len(lat) == len(base[1]) - 3
    for n in names:
        assert not re.search(rf"\b{n}\b", txt) and re.search(rf"ot_dp_pbuf #\(\.W\(\d+\)\) u_fb_{n[5:]} \(", txt)
    assert txt.count("module ot_dp_pbuf ") == 1
    (tmp_path / "top_bound.sv").write_text(RTL)
    with pytest.raises(dl.LkError, match="no latch named"):
        dl.apply_kit(tmp_path, core_types={"core"}, buf=["u_fl_gone_i"])
    with pytest.raises(dl.LkError, match="do not go together"):
        lk(buf=names, guard="G")


RING = """    wire [1:0] r8b_x_i, r8b_x_o, r8b_x;
    ot_dp_dly #(.W(2), .D(9)) u_r8b_x_f (.clk(clk), .d(x_i), .q(r8b_x_i));  // strap_pads lead
    ot_dp_dly #(.W(2), .D(1)) u_ring (.clk(clk), .d(r8b_x_i), .q(r8b_x_o));
    ot_dp_dly #(.W(2), .D(10)) u_r8b_x_t (.clk(clk), .d(r8b_x_o), .q(r8b_x));  // strap_pads trail
endmodule"""


def test_ring_stages_untouched_without_the_key(capsys):
    t = RTL.replace("endmodule", RING)
    txt, lat, st = lk(t, pad_min_stations=8)
    base = lk(pad_min_stations=8)
    assert lat == base[1] and st == base[2] and all(x in txt for x in RING.splitlines()[1:4])
    assert "2 ring stage lines" in capsys.readouterr().err
    lk(t.replace("u_r8b_x_t ", "u_r8b_x_z "))          # no stop either: nothing changes for a kit without the key


def test_ring_stages_get_their_hop_latches():
    t = RTL.replace("endmodule", RING)
    _txt, lat, _st = lk(t, pad_min_stations=8, ring_stages=True)
    n = {x["inst"] for x in lat}
    assert {f"u_fl_r8b_x_f_sg{j}" for j in range(1, 9)} <= n and {f"u_fl_r8b_x_t_sg{j}" for j in range(1, 10)} <= n
    with pytest.raises(dl.LkError, match="would get no hop latch"):
        lk(t.replace("u_r8b_x_t ", "u_r8b_x_z "), ring_stages=True)
    with pytest.raises(dl.LkError, match="form not understood"):
        lk(t.replace(".q(r8b_x));", ".q({r8b_x[1], r8b_x[0]}));"), ring_stages=True)


@pytest.mark.skipif(shutil.which("iverilog") is None, reason="iverilog not installed")
@pytest.mark.parametrize("form,mutant", [("latch", False), ("buffer", False), ("buffer", True)])
def test_both_forms_same_cycles_iverilog_and_mutant(tmp_path, form, mutant):
    buf = [x["inst"] for x in lk()[1]] if form == "buffer" else None
    txt, lat, _st = lk(buf=buf)
    assert (len(lat) == 0) == (form == "buffer")
    if mutant:                                       # one stage dropped: must differ
        txt, n = re.subn(r"\.D\(3\)\) u_pd5_x_0_pvg0_p1_25_sg0 ", ".D(2)) u_pd5_x_0_pvg0_p1_25_sg0 ", txt)
        if not n:
            txt, n = re.subn(r"\.D\(1\)\) u_pd5_x_0_pvg0_p1_25_sg0 ", ".D(2)) u_pd5_x_0_pvg0_p1_25_sg0 ", txt)
        assert n == 1
    tb = """`timescale 1ps/1ps
module tb;
    reg clk = 0; reg [1:0] x = 0; wire [2:0] ya, yb; wire za, zb; integer n, bad = 0, act = 0;
    top_a a (.clk(clk), .x_i(x), .y_o(ya), .z_o(za));
    top_b b (.clk(clk), .x_i(x), .y_o(yb), .z_o(zb));
    always #416 clk = ~clk;
    initial begin
        for (n = 0; n < 600; n = n + 1) begin
            @(negedge clk); x = $random;
            @(posedge clk); #1;
            if (n > 60) begin if (ya !== yb || za !== zb) bad = bad + 1; if (^ya === 1'b1) act = act + 1; end
        end
        $display("EQ bad %0d act %0d", bad, act);
        $finish;
    end
endmodule
"""
    (tmp_path / "a.v").write_text(CELLS + RTL.replace("module top", "module top_a") + txt.replace("module top", "module top_b") + tb)
    subprocess.run(["iverilog", "-g2005", "-o", str(tmp_path / "a.out"), str(tmp_path / "a.v")], check=True)
    out = subprocess.run([str(tmp_path / "a.out")], check=True, capture_output=True, text=True).stdout
    bad, act = map(int, re.search(r"bad (\d+) act (\d+)", out).groups())
    assert act > 100 and (bad > 0) == mutant, out
