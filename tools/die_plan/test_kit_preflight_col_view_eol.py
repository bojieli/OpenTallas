"""C-LEGACY-VIEW-EOL (S81-COL-EOL 11-26): COL kits staging a porous M4/M5 view with pin line-end OBS stubs are refused by kit_preflight; porous_views never applies them."""
import gzip
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_preflight as KP
import porous_views as PV

LEF_CLEAN = """MACRO m
  SIZE 10 BY 10 ;
  PIN a
    USE SIGNAL ;
    PORT
      LAYER M5 ;
        RECT 1.0 1.0 1.2 1.048 ;
    END
  END a
  OBS
    LAYER M5 ;
      RECT 3.0 3.0 4.0 3.1 ;
  END
END m
"""
# own-wire OBS stub: the pin ends at x=1.2, the OBS continues to 1.231 (< 0.048 past the pin end) on the pin track
LEF_STUB = LEF_CLEAN.replace("RECT 3.0 3.0 4.0 3.1 ;", "RECT 1.0 1.0 1.231 1.048 ;")


def _kit(tmp, design, lefs):
    (tmp / "macros").mkdir()
    (tmp / "config.mk").write_text(f"export DESIGN_NAME = {design}\n")
    for n, t in lefs.items():
        (tmp / "macros" / n).write_text(t)
    return tmp


def test_counter_separates_clean_and_stub():
    assert KP.lef_m5_eol_pins(LEF_CLEAN) == 0
    assert KP.lef_m5_eol_pins(LEF_STUB) == 1


def test_col_kit_with_known_porous_sha_is_refused(tmp_path):
    row = PV.rows()["dsfd_qbank_N.lef"]
    raw = gzip.decompress((PV.DATA / row["file"]).read_bytes())
    assert hashlib.sha256(raw).hexdigest()[:8] in KP.EOL_STALL_SHA8
    kit = _kit(tmp_path, "col_h9_r2__t1__clx", {})
    (kit / "macros" / "dsfd_qbank_N.lef").write_bytes(raw)
    err = KP.col_view_eol(kit)
    assert err and "C-LEGACY-VIEW-EOL" in err[0] and "6e387979" in err[0]


def test_col_kit_with_clean_views_passes_and_stub_count_fails(tmp_path):
    kit = _kit(tmp_path, "col_h10_r2__t1__cl1", {"a.lef": LEF_CLEAN})
    assert KP.col_view_eol(kit) == []
    kit2 = _kit(tmp_path / "k2" if (tmp_path / "k2").mkdir() is None else tmp_path, "col_h9_r1__t1", {f"s{i}.lef": LEF_STUB for i in range(20)})
    assert any("20 M5 signal pins" in e for e in KP.col_view_eol(kit2))


def test_non_col_kit_is_not_judged(tmp_path):
    kit = _kit(tmp_path, "ot_s81sl_leaf__t5", {f"s{i}.lef": LEF_STUB for i in range(40)})
    assert KP.col_view_eol(kit) == []


def test_every_listed_stall_sha_is_a_porous_row_and_select_skips_it(tmp_path, monkeypatch):
    rows = {r["sha256"][:8]: n for n, r in PV.rows().items()}
    for sha8, mod in PV.EOL_STALL_SHA8.items():
        assert rows.get(sha8, "").startswith(mod), (sha8, mod)
    assert PV.EOL_STALL_SHA8 == KP.EOL_STALL_SHA8
    name = "dsfd_qbank_N.lef"
    row = PV.rows()[name]
    plan = tmp_path / name
    plan.write_text("base")
    monkeypatch.setitem(row, "base_sha256", hashlib.sha256(b"base").hexdigest())
    monkeypatch.setenv(PV.ENV, "all")
    monkeypatch.delenv(PV.ALLOW_EOL_ENV, raising=False)
    PV.SKIPPED.clear()
    logs = []
    assert PV.select(str(plan), lambda p: p, log=logs.append) == str(plan)
    assert PV.SKIPPED[name]["reason"].startswith("C-LEGACY-VIEW-EOL")


def _free_lef(n, obs_extra=""):
    pins = "".join(f"  PIN p{i}\n    USE SIGNAL ;\n    PORT\n      LAYER M4 ;\n        RECT 0 {i}.0 0.084 {i}.024 ;\n    END\n  END p{i}\n" for i in range(n))
    stubs = "".join(f"      RECT 0.084 {i}.0 0.179 {i}.024 ;\n" for i in range(n))
    return f"MACRO m\n  SIZE 10 BY 100 ;\n{pins}  OBS\n    LAYER M4 ;\n{stubs}{obs_extra}  END\nEND m\n"


def test_free_stub_abut_is_advised_and_wall_or_long_wire_is_not(tmp_path, capsys):
    assert KP.lef_free_stub_pins(_free_lef(40)) == (40, 40) and KP.lef_m5_eol_pins(_free_lef(40)) == 0
    assert KP.lef_free_stub_pins(_free_lef(40, "      RECT 0.179 0 1.5 99 ;\n")) == (0, 40)           # the stubs run into a wall
    longer = _free_lef(40).replace("0.179", "0.5")
    assert KP.lef_free_stub_pins(longer) == (0, 40)
    kit = _kit(tmp_path, "col_h9_r2__t1", {"c.lef": _free_lef(40)})
    assert KP.col_view_eol(kit) == []
    assert "40 of 40 signal pins abut a free OBS stub" in capsys.readouterr().out
    assert not KP.free_stub_refused(13, 1172)


def test_leaf_porous_view_m4_stub_refused(tmp_path, monkeypatch):
    """C-POROUS-VIEW-EOL-STALL (leaf): a porous-applied view with an M4 pin line-end stub is refused; the same LEF without porous_views.json is not counted"""
    monkeypatch.setenv("OT_KIT_EOL_M5_MAX", "0")
    kit = _kit(tmp_path, "s81p_ot_s81sl_leaf__t27", {"v.lef": LEF_STUB.replace("M5", "M4")})
    assert KP.col_view_eol(kit) == []
    (kit / "porous_views.json").write_text(json.dumps(dict(rows=[dict(lef="v.lef", module="v")])))
    err = KP.col_view_eol(kit)
    assert err and "v.lef=M4:1,M5:0" in err[0]
    (kit / "macros" / "v.lef").write_text(LEF_CLEAN)
    assert KP.col_view_eol(kit) == []


def test_eolfix_moves_stub_into_pin(tmp_path):
    data = tmp_path / "data"
    data.mkdir()
    (data / "v.gz").write_bytes(gzip.compress(LEF_STUB.replace("M5", "M4").encode(), mtime=0))
    (data / "v.receipt.json").write_text(json.dumps(dict(check_ok=True)))
    (data / "map.json").write_text(json.dumps({"v.lef": dict(file="v.gz", receipt="v.receipt.json", module="v", die="s81", sha256="0" * 64)}))
    r = PV.eol_fix("v.lef", tmp_path / "out", data=data)
    assert r["moved"] == 1 and r["before"] == {"M4": 1}
    assert KP.lef_m5_eol_pins((tmp_path / "out" / "v.lef").read_text(), "M4") == 0
    assert json.loads((tmp_path / "out" / "v.lef.receipt.json").read_text())["out_sha256"] == r["out_sha256"]


def test_stored_leaf_views_are_eol_clean():
    """the eight S81 leaf porous rows stay free of M4/M5 pin line-end stubs"""
    m = json.loads((HERE / "porous_views_data" / "map.json").read_text())
    for n in ("dsfd_su_t_rxsb.lef", "ot_s81sl_vn_a_tpl.lef", "ot_s81sl_vn_b_tpl.lef", "ot_s81sl_vs.lef", "ot_s81sl_ve_m_tpl.lef",
              "ot_s81sl_ve_s_tpl_w1728.lef", "ot_s81sl_vq_tpl.lef", "ot_dsrom_su_hcpost_lane_pr.lef"):
        text = gzip.decompress((HERE / "porous_views_data" / m[n]["file"]).read_bytes()).decode()
        assert (KP.lef_m5_eol_pins(text, "M4"), KP.lef_m5_eol_pins(text, "M5")) == (0, 0), n
