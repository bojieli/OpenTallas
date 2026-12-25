"""KV-PV-STRAP 12-16: kv_cland_pghalo_overlay (PG-EDGE-HALO-1 type overlay for the kv_cland *_ns cores).
python3 -m pytest -q tools/die_plan/test_kv_cland_pghalo_overlay.py

The core records are the real hard_cores rows of plan_row_KV-AREA-C5 (type kv3_pv_v6n: its four kv_cland_w259_ns_fce84
cores and cl_i_vport_E_N_vo, kv_cland_w909_ns_e56d0; the pv group-0 join; the kv_cland_w257_ew_69586 core of kv3_hg_v3; and,
as the sibling type, the cl_i_pvw__u_TNQN_N_rN_b core of kv3_pv_v1), with inst / physical_inst / physical_master / module /
outline_um / orient / track_offset_um copied verbatim.  They are seated in the 864 x 864 'mid' and 'sink' types of
examples/tiny_plan.json; the origins that lie outside that outline in the C5 plan are moved inside it (noted per row).
`lef` points at a per-test PG view: the kv_cland_w259_ns_fce84 one is the PG section (SIZE, VDD/VSS M5 straps, OBS) of the
signed view kvhg1_views_1116/kv_cland_w259_ns_fce84.lef (sha256 4b25c2cf5300...) verbatim, signal pins dropped; the other
masters get the same M5 PG form at their real SIZE (their views are not in this checkout)."""
import copy
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import adv_pg_halo_applied as ADV  # noqa: E402
import kv_cland_pghalo_overlay as KO  # noqa: E402
import type_overlay as TO  # noqa: E402

TOOL = HERE / "kv_cland_pghalo_overlay.py"
HDR = 'VERSION 5.8 ;\nBUSBITCHARS "[]" ;\nDIVIDERCHAR "/" ;\nUNITS\n    DATABASE MICRONS 1000 ;\nEND UNITS\n\n'
W259_PG = """  PIN VDD
    DIRECTION INOUT ;
    USE POWER ;
    PORT
      LAYER M5 ;
        RECT  42.156 1.071 42.276 48.609 ;
        RECT  37.836 1.071 37.956 48.609 ;
        RECT  33.516 1.071 33.636 48.609 ;
        RECT  29.196 1.071 29.316 48.609 ;
        RECT  24.876 1.071 24.996 48.609 ;
        RECT  20.556 1.071 20.676 48.609 ;
        RECT  16.236 1.071 16.356 48.609 ;
        RECT  11.916 1.071 12.036 48.609 ;
        RECT  7.596 1.071 7.716 48.609 ;
        RECT  3.276 1.071 3.396 48.609 ;
    END
  END VDD
  PIN VSS
    DIRECTION INOUT ;
    USE GROUND ;
    PORT
      LAYER M5 ;
        RECT  41.964 1.057 42.084 48.623 ;
        RECT  37.644 1.057 37.764 48.623 ;
        RECT  33.324 1.057 33.444 48.623 ;
        RECT  29.004 1.057 29.124 48.623 ;
        RECT  24.684 1.057 24.804 48.623 ;
        RECT  20.364 1.057 20.484 48.623 ;
        RECT  16.044 1.057 16.164 48.623 ;
        RECT  11.724 1.057 11.844 48.623 ;
        RECT  7.404 1.057 7.524 48.623 ;
        RECT  3.084 1.057 3.204 48.623 ;
    END
  END VSS
  OBS
    LAYER RVTN ;
     RECT  1.08 0 45.576 49.68 ;
    LAYER RVTP ;
     RECT  1.08 0 45.576 49.68 ;
    LAYER M1 ;
     RECT  1.08 0 45.576 49.68 ;
    LAYER M2 ;
     RECT  1.08 0 45.576 49.68 ;
    LAYER M3 ;
     RECT  1.08 0 45.576 49.68 ;
    LAYER M4 ;
     RECT  1.08 0 45.576 49.68 ;
    LAYER M5 ;
     RECT  1.08 0 45.576 49.68 ;
  END
"""


def _pg(w, h, layer):
    """the w259 view's PG form (one VDD and one VSS strap of `layer`, OBS M1-M5) at another SIZE"""
    pins = "".join(f"  PIN {n}\n    DIRECTION INOUT ;\n    USE {u} ;\n    PORT\n      LAYER {layer} ;\n"
                   f"        RECT  {x:.3f} 1.071 {x + 0.12:.3f} {h - 1.071:.3f} ;\n    END\n  END {n}\n"
                   for n, u, x in (("VDD", "POWER", 3.276), ("VSS", "GROUND", 3.084)))
    obs = "".join(f"    LAYER M{i} ;\n     RECT  1.08 0 {w - 1.08:.3f} {h:.3f} ;\n" for i in range(1, 6))
    return pins + "  OBS\n" + obs + "  END\n"


def lef_text(master, w, h, layer="M5"):
    body = W259_PG if master == W259 and layer == "M5" else _pg(w, h, layer)
    return (HDR + f"MACRO {master}\n  FOREIGN {master} 0 0 ;\n  CLASS BLOCK ;\n  SIZE {w:g} BY {h:g} ;\n" + body
            + f"END {master}\nEND LIBRARY\n")


def _cland(inst, master, orient, origin, outline):
    return {"inst": inst, "physical_inst": "u_bound.u_cland_" + inst[3:], "physical_master": master, "module": master,
            "origin_um": origin, "outline_um": outline, "orient": orient, "track_offset_um": [0.012, 0.012]}


W259 = "kv_cland_w259_ns_fce84"
NS = ["cl_i_pvw__u_TNQN_N_rN_b", "cl_i_pvw__u_TNQN_N_rN_b_d1", "cl_i_pvw__u_TNQN_N_rN_b_d2", "cl_i_pvw__u_TNQN_N_rN_b_d3",
      "cl_i_vport_E_N_vo"]
EW = "cl_i_astk_Q__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data"
JOIN = "pv__u_g0_j"
CORES = [
    _cland(NS[0], W259, "R0", [466.56, 17.28], [46.656, 49.68]),
    _cland(NS[1], W259, "R0", [535.68, 17.28], [46.656, 49.68]),
    _cland(NS[2], W259, "R0", [594.0, 4.32], [46.656, 49.68]),
    _cland(NS[3], W259, "R0", [665.28, 17.28], [46.656, 49.68]),                  # C5: [1667.52, 17.28]
    _cland(NS[4], "kv_cland_w909_ns_e56d0", "MX", [691.2, 777.6], [142.992, 56.592]),   # C5: [1995.84, 1425.6]
    _cland(EW, "kv_cland_w257_ew_69586", "MY", [25.92, 25.92], [41.04, 59.616]),        # C5 kv3_hg_v3: [3741.12, 25.92]
    {"inst": JOIN, "physical_inst": "u_bound.u_pv_u_g0_j", "physical_master": "ot_qwen_tp8_pv_join_t",
     "module": "ot_qwen_tp8_pv_join_t", "origin_um": [449.28, 604.8], "outline_um": [172.8, 172.8], "orient": "MX",
     "track_offset_um": [-1.296, 0.0]},
]
SIB = _cland(NS[0], W259, "R0", [466.56, 17.28], [46.656, 49.68])         # kv3_pv_v1's copy of the same w259 core


def _seat(cores, tmp_path, layer=None):
    """the records with lef = a PG view of their master under tmp_path (layer: override the PG layer of one master)"""
    out = copy.deepcopy(cores)
    for hc in out:
        m, (w, h) = hc["module"], hc["outline_um"]
        lay = (layer or {}).get(m, "M5")
        p = tmp_path / "views" / lay / f"{m}.lef"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(lef_text(m, w, h, lay))
        hc["lef"] = str(p)
    return out


@pytest.fixture
def plan(tmp_path):
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    raw["partition_types"]["mid"]["hard_cores"] = _seat(CORES, tmp_path)
    return raw


@pytest.fixture
def sib_plan(plan, tmp_path):
    plan["partition_types"]["sink"]["hard_cores"] = _seat([SIB], tmp_path)
    plan["partition_types"]["sink"]["hard_cores"][0]["pg_halo_um"] = 0     # explicit off: a keyless sibling takes the PG-EDGE-HALO-2 default
    return plan


def _dump(raw, path):
    path.write_text(json.dumps(raw, indent=1) + "\n")
    return path


def _run(*args):
    return subprocess.run([sys.executable, "-I", str(TOOL), *map(str, args)], capture_output=True, text=True)


def _refused(r, why):
    assert r.returncode == 2, r.stdout + r.stderr
    assert "KV_CLAND_PGHALO REFUSED" in r.stdout and why in r.stdout, r.stdout
    assert "Traceback" not in r.stderr + r.stdout


def _no_tmp(d):
    return [p.name for p in Path(d).rglob(".*.tmp")] == []


# ---------------------------------------------------------------- the ns set
def test_exactly_the_ns_cores_get_the_halo(plan):
    ov, done = KO.make_overlay(plan, "mid")
    assert done == []
    assert ov == {"format": "type-overlay-1", "type": "mid", "base_plan_sha256": TO.plan_sha(plan),
                  "hard_cores": {i: {"pg_halo_um": 1.296} for i in NS}}
    new = TO.apply_overlay(plan, ov)
    got = {hc["inst"]: hc.get("pg_halo_um") for hc in new["partition_types"]["mid"]["hard_cores"]}
    assert got == {**{i: 1.296 for i in NS}, EW: None, JOIN: None}


def test_ns_regex_contract():
    assert KO.NS_MODULE.pattern == r"^kv_cland_w[0-9]+_ns_"
    hit = ["kv_cland_w259_ns_fce84", "kv_cland_w909_ns_e56d0", "kv_cland_w1_ns_x"]
    miss = ["kv_cland_w257_ew_69586", "ot_qwen_tp8_pv_join_t", "kv_cland_wx_ns_a", "kv_cland_w259_nsx", "xkv_cland_w259_ns_a",
            "kv_cland_w259_n_d8", "kv_cland_ns_fce84"]
    assert [m for m in hit if KO.NS_MODULE.match(m)] == hit
    assert [m for m in miss if KO.NS_MODULE.match(m)] == []


def test_make_cli_output_passes_type_overlay_check(plan, tmp_path):
    p, out = _dump(plan, tmp_path / "plan.json"), tmp_path / "ov.json"
    r = _run("make", p, "--type", "mid", "--out", out)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "KV_CLAND_PGHALO OK" in r.stdout and "on 5 core(s)" in r.stdout and "UNCOVERED" not in r.stdout
    ov = json.loads(out.read_text())
    assert ov["base_plan_sha256"] == TO.plan_sha(TO.load_json(p))
    assert sorted(ov["hard_cores"]) == sorted(NS)
    c = subprocess.run([sys.executable, "-I", str(HERE / "type_overlay.py"), "check", str(p), str(out)],
                       capture_output=True, text=True)
    assert c.returncode == 0, c.stdout + c.stderr
    assert c.stdout.startswith("TYPE_OVERLAY OK")
    rec = json.loads(c.stdout.split("TYPE_OVERLAY OK", 1)[1])
    assert rec["changed"] == {"hard_cores": sorted(NS)}
    assert ADV.findings(TO.apply_overlay(TO.load_json(p), ov)) == []
    assert _no_tmp(tmp_path)


def test_halo_reaches_the_pdn_grid(plan):
    import gen_phys as GP
    import schema as S
    ov, _ = KO.make_overlay(plan, "mid")
    P = S.Plan(TO.apply_overlay(plan, ov))
    assert GP.core_pg_halos(P, "mid") == {"u_bound.u_cland_" + i[3:]: 1.296 for i in NS}
    txt = "\n".join(GP.core_pg_grids(P, "mid", GP.type_macros(P, "mid")))
    grid = [ln for ln in txt.splitlines() if "core_pg_M5_h1296" in ln and ln.startswith("define_pdn_grid")]
    assert len(grid) == 1 and "-halo {1.296}" in grid[0]


# ---------------------------------------------------------------- halo range
def test_custom_halo_value(plan):
    ov, _ = KO.make_overlay(plan, "mid", 2.592)
    assert {v["pg_halo_um"] for v in ov["hard_cores"].values()} == {2.592}


@pytest.mark.parametrize("h", [0.0, 0.3, 0.2999, -1.296, 8.6401, 10.0, 12.96, float("nan"), float("inf"), True, "1.296"])
def test_halo_out_of_range_refused(plan, h):
    with pytest.raises(KO.Refused, match="outside"):
        KO.make_overlay(plan, "mid", h)


@pytest.mark.parametrize("h", [0.3001, 1.296, 8.64])
def test_halo_range_edges_accepted(plan, h):
    ov, _ = KO.make_overlay(plan, "mid", h)
    assert len(ov["hard_cores"]) == 5


def test_range_matches_adv_pg_halo_defaults():
    assert (KO.MIN_HALO_UM, KO.MAX_HALO_UM, KO.DEFAULT_HALO_UM) == (0.3, 8.64, 1.296)
    assert KO.MAX_HALO_UM <= TO.PG_HALO_MAX_UM


# ---------------------------------------------------------------- core_pg_connect
def test_core_pg_connect_false_refused(plan):
    plan["partition_types"]["mid"]["core_pg_connect"] = False
    with pytest.raises(KO.Refused, match="core_pg_connect is false.*HALO-INERT"):
        KO.make_overlay(plan, "mid")


@pytest.mark.parametrize("v", [True, None])
def test_core_pg_connect_true_or_unset_accepted(plan, v):
    if v is None:
        plan["partition_types"]["mid"].pop("core_pg_connect", None)
    else:
        plan["partition_types"]["mid"]["core_pg_connect"] = v
    assert len(KO.make_overlay(plan, "mid")[0]["hard_cores"]) == 5


def test_no_matching_core_refused(plan):
    t = plan["partition_types"]["mid"]
    t["hard_cores"] = [hc for hc in t["hard_cores"] if hc["inst"] not in NS]     # the _ew core and the join stay
    with pytest.raises(KO.Refused, match="no hard core"):
        KO.make_overlay(plan, "mid")
    with pytest.raises(KO.Refused, match="no hard core"):
        KO.make_overlay(plan, "src")                                             # a type without hard cores
    with pytest.raises(KO.Refused, match="not a partition type"):
        KO.make_overlay(plan, "nope")


# ---------------------------------------------------------------- existing halos, NOOP
def test_conflicting_existing_halo_refused(plan):
    plan["partition_types"]["mid"]["hard_cores"][2]["pg_halo_um"] = 2.592
    with pytest.raises(KO.Refused, match=r"cl_i_pvw__u_TNQN_N_rN_b_d2.*2\.592 != 1\.296"):
        KO.make_overlay(plan, "mid")


def test_equal_existing_halo_skipped_and_zero_is_unset(plan):
    hcs = plan["partition_types"]["mid"]["hard_cores"]
    hcs[0]["pg_halo_um"] = 1.296
    hcs[1]["pg_halo_um"] = 0
    ov, done = KO.make_overlay(plan, "mid")
    assert done == [NS[0]]
    assert sorted(ov["hard_cores"]) == sorted(NS[1:])


@pytest.mark.parametrize("bad", [-1.0, "1.296", float("nan")])
def test_bad_existing_halo_refused(plan, bad):
    plan["partition_types"]["mid"]["hard_cores"][0]["pg_halo_um"] = bad
    with pytest.raises(KO.Refused, match="existing pg_halo_um"):
        KO.make_overlay(plan, "mid")


def test_noop_writes_nothing_and_removes_a_stale_overlay(plan, tmp_path):
    p, out = _dump(plan, tmp_path / "plan_a.json"), tmp_path / "ov.json"
    assert _run("make", p, "--type", "mid", "--out", out).returncode == 0 and out.exists()   # run 1, plan A
    for hc in plan["partition_types"]["mid"]["hard_cores"]:                                # plan B: halo folded in
        if hc["inst"] in NS:
            hc["pg_halo_um"] = 1.296
    assert KO.make_overlay(plan, "mid") == (None, NS)
    r = _run("make", _dump(plan, tmp_path / "plan_b.json"), "--type", "mid", "--out", out)
    assert r.returncode == KO.EXIT_NOOP == 3, r.stdout + r.stderr          # distinct from OK: `make && gen.py phys` stops
    assert "NOOP" in r.stdout and "stale file removed" in r.stdout
    assert not out.exists()
    r = _run("make", tmp_path / "plan_b.json", "--type", "mid", "--out", out)             # nothing stale: still 3
    assert r.returncode == 3 and "NOOP" in r.stdout and "stale" not in r.stdout and not out.exists()


def test_refusal_removes_a_stale_overlay(plan, tmp_path):
    p, out = _dump(plan, tmp_path / "plan.json"), tmp_path / "ov.json"
    assert _run("make", p, "--type", "mid", "--out", out).returncode == 0 and out.exists()
    _refused(_run("make", p, "--type", "mid", "--halo", "9", "--out", out), "outside")
    assert not out.exists()


# ---------------------------------------------------------------- HALO GRID (the halo must reach pdngen)
def test_publish_view_core_refused_halo_grid(tmp_path):
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    raw["partition_types"]["mid"]["hard_cores"] = _seat(CORES, tmp_path, layer={"kv_cland_w909_ns_e56d0": "M7"})
    with pytest.raises(KO.Refused, match=r"HALO GRID: 1 core\(s\).*cl_i_vport_E_N_vo: no halo grid.*PG-CORECONN-3"):
        KO.make_overlay(raw, "mid")
    st = KO.halo_grid_status(raw, "mid", NS, 1.296)
    assert {i for i, w in st.items() if w} == {"cl_i_vport_E_N_vo"}


def test_unreadable_view_refused_halo_grid(plan, tmp_path):
    plan["partition_types"]["mid"]["hard_cores"][1]["lef"] = str(tmp_path / "gone" / "x.lef")
    with pytest.raises(KO.Refused, match="HALO GRID"):
        KO.make_overlay(plan, "mid")


def test_grid_without_the_halo_is_not_a_halo_grid(plan, monkeypatch):
    """a gen_phys that put the core in a plain core_pg_M5 grid (halo dropped on the way) must not pass"""
    import gen_phys as GP
    monkeypatch.setattr(GP, "core_pg_halos", lambda P, tn: {})
    with pytest.raises(KO.Refused, match=r"HALO GRID: 5 core\(s\)"):
        KO.make_overlay(plan, "mid")


def test_kit_macro_failure_refused_halo_grid(plan):
    """type_macros itself refuses (physical_inst without physical_master): no grid can be proven"""
    del plan["partition_types"]["mid"]["hard_cores"][6]["physical_master"]        # the join, not an edited core
    with pytest.raises(KO.Refused, match=r"HALO GRID: 5 core\(s\).*kit macros of mid unreadable"):
        KO.make_overlay(plan, "mid")


def test_list_marks_cores_without_a_halo_grid(tmp_path):
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    raw["partition_types"]["mid"]["hard_cores"] = _seat(CORES, tmp_path, layer={"kv_cland_w909_ns_e56d0": "M7"})
    r = _run("list", _dump(raw, tmp_path / "plan.json"))
    assert r.returncode == 0, r.stdout + r.stderr
    lines = {ln.split()[0]: ln for ln in r.stdout.splitlines() if ln.startswith("  ")}
    assert "NO-HALO-GRID" in lines["cl_i_vport_E_N_vo"]
    assert all("halo-grid ok" in lines[i] for i in NS[:4])


# ---------------------------------------------------------------- sibling types (one overlay per type)
def test_sibling_type_with_the_same_module_is_listed_uncovered(sib_plan, tmp_path):
    for hc in sib_plan["partition_types"]["mid"]["hard_cores"]:
        hc["pg_halo_um"] = 0                     # explicit off on both types: nothing is covered by the PG-EDGE-HALO-2 default
    assert KO.uncovered_types(sib_plan, "mid") == {"sink": [(NS[0], W259)]}
    assert KO.uncovered_types(sib_plan, "sink") == {"mid": [(i, W259) for i in NS[:4]]}
    ov, _ = KO.make_overlay(sib_plan, "mid")
    adv = ADV.findings(TO.apply_overlay(sib_plan, ov))
    dropped = {ln.split()[3].rstrip(":") for ln in adv if ln.startswith("WARN") and " HALO-DROPPED " in ln}
    assert dropped == set(KO.uncovered_types(sib_plan, "mid")) == {"sink"}            # the advisory agrees
    r = _run("make", _dump(sib_plan, tmp_path / "plan.json"), "--type", "mid", "--out", tmp_path / "ov.json")
    assert r.returncode == 0 and "KV_CLAND_PGHALO UNCOVERED sink: 1 core(s)" in r.stdout and "--type sink" in r.stdout
    assert "1 other type(s) UNCOVERED" in r.stdout


def test_sibling_with_its_own_halo_is_covered(sib_plan):
    sib_plan["partition_types"]["sink"]["hard_cores"][0]["pg_halo_um"] = 1.296
    assert KO.uncovered_types(sib_plan, "mid") == {}
    ov, _ = KO.make_overlay(sib_plan, "mid")
    assert ADV.findings(TO.apply_overlay(sib_plan, ov)) == []


# ---------------------------------------------------------------- CLI refusals: exit 2, no traceback, no temp file
@pytest.mark.parametrize("args, why", [(["--halo", "0.2"], "outside"), (["--halo", "11"], "outside"),
                                       (["--halo", "9"], "outside"), (["--type", "src"], "no hard core")])
def test_cli_refusals_exit_2_and_write_nothing(plan, tmp_path, args, why):
    out = tmp_path / "ov.json"
    argv = ["make", _dump(plan, tmp_path / "plan.json"), "--out", out] + (args if "--type" in args else ["--type", "mid"] + args)
    _refused(_run(*argv), why)
    assert not out.exists()


def test_cli_core_pg_connect_false_refused(plan, tmp_path):
    plan["partition_types"]["mid"]["core_pg_connect"] = False
    out = tmp_path / "ov.json"
    _refused(_run("make", _dump(plan, tmp_path / "plan.json"), "--type", "mid", "--out", out), "HALO-INERT")
    assert not out.exists()


def test_cli_bad_inputs_refused(plan, tmp_path):
    p = _dump(plan, tmp_path / "plan.json")
    _refused(_run("make", tmp_path / "missing.json", "--type", "mid", "--out", tmp_path / "ov.json"), "cannot read plan")
    (tmp_path / "bad.json").write_text("{not json")
    _refused(_run("make", tmp_path / "bad.json", "--type", "mid", "--out", tmp_path / "ov.json"), "cannot read plan")
    (tmp_path / "list.json").write_text("[]")
    _refused(_run("make", tmp_path / "list.json", "--type", "mid", "--out", tmp_path / "ov.json"), "no partition_types")
    _refused(_run("list", p, "--types-re", "("), "is not a regex")
    _refused(_run("list", tmp_path / "missing.json"), "cannot read plan")


def test_cli_unwritable_output_refused(plan, tmp_path):
    p = _dump(plan, tmp_path / "plan.json")
    _refused(_run("make", p, "--type", "mid", "--out", tmp_path / "no_such_dir" / "ov.json"), "cannot write")
    assert _no_tmp(tmp_path)


def test_failed_rename_leaves_no_temp_file(plan, tmp_path, monkeypatch, capsys):
    p, out = _dump(plan, tmp_path / "plan.json"), tmp_path / "ov.json"

    def boom(self, target):
        raise OSError(28, "No space left on device")
    monkeypatch.setattr(KO.Path, "replace", boom)
    assert KO.main(["make", str(p), "--type", "mid", "--out", str(out)]) == 2
    assert "REFUSED cannot write" in capsys.readouterr().out
    assert not out.exists() and _no_tmp(tmp_path)


# ---------------------------------------------------------------- list
def test_list_names_the_ns_cores_only(sib_plan, tmp_path):
    rows = KO.list_rows(sib_plan)
    assert [(tn, [c[0] for c in cores]) for tn, _conn, cores in rows] == [("mid", NS), ("sink", [NS[0]])]
    assert KO.list_rows(sib_plan, "^src$") == []
    r = _run("list", _dump(sib_plan, tmp_path / "plan.json"), "--types-re", "mid")
    assert r.returncode == 0
    assert all(i in r.stdout for i in NS) and EW not in r.stdout and JOIN not in r.stdout
    assert "KV_CLAND_PGHALO LIST 1 type(s), 5 core(s)" in r.stdout


@pytest.mark.parametrize("kind", ["same", "symlink", "hardlink"])
@pytest.mark.parametrize("tn", ["mid", "missing"])
def test_output_cannot_replace_or_unlink_input(plan, tmp_path, kind, tn):
    p = _dump(plan, tmp_path / "plan.json")
    before = p.read_bytes()
    out = tmp_path / "alias.json"
    if kind == "same":
        out = p
    elif kind == "symlink":
        out.symlink_to(p)
    else:
        out.hardlink_to(p)
    _refused(_run("make", p, "--type", tn, "--out", out), "aliases input plan")
    assert p.read_bytes() == before and out.samefile(p)


@pytest.mark.parametrize("kind", ["same", "symlink", "hardlink"])
def test_staging_never_claims_an_existing_path(plan, tmp_path, kind):
    import os
    out = tmp_path / "overlay.json"
    old = tmp_path / f".{out.name}.{os.getpid()}.tmp"
    p = _dump(plan, old if kind == "same" else tmp_path / "plan.json")
    if kind == "symlink":
        old.symlink_to(p)
    elif kind == "hardlink":
        old.hardlink_to(p)
    before = p.read_bytes()
    assert KO.main(["make", str(p), "--type", "mid", "--out", str(out)]) == 0
    assert p.read_bytes() == before and old.samefile(p)
    assert json.loads(out.read_bytes())["type"] == "mid"


# ---------------------------------------------------------------- review follow-ups (#195)
def _relative_views(plan, root):
    """the same views, moved under `root` and named repo-relative (views/M5/<master>.lef), as a plan in a tree names them"""
    for hc in plan["partition_types"]["mid"]["hard_cores"]:
        src = Path(hc["lef"])
        rel = Path("views") / src.parent.name / src.name
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(src.read_text())
        hc["lef"] = str(rel)
    return plan


def test_default_root_is_write_phys_root():
    """gen_phys.write_phys: root = Path(rtl_root) if rtl_root else Path(__file__).resolve().parent.parent.parent"""
    import gen_phys as GP
    assert KO.default_root() == Path(GP.__file__).resolve().parent.parent.parent == HERE.parent.parent
    src = Path(GP.__file__).read_text()
    assert "root = Path(rtl_root) if rtl_root else Path(__file__).resolve().parent.parent.parent" in src


def test_root_default_ignores_ot_repo_root_like_the_kit(plan, tmp_path):
    """views only under OT_REPO_ROOT: the kit (write_phys without --rtl-root) does not find them, so make must refuse;
    --root (= gen.py phys --rtl-root) finds them, and the root used is printed"""
    root = tmp_path / "tree"
    p, out = _dump(_relative_views(plan, root), tmp_path / "plan.json"), tmp_path / "ov.json"
    env = {**os.environ, "OT_REPO_ROOT": str(root)}
    r = subprocess.run([sys.executable, "-I", str(TOOL), "make", str(p), "--type", "mid", "--out", str(out)],
                       capture_output=True, text=True, env=env)
    _refused(r, "HALO GRID: 5 core(s)")
    assert not out.exists()
    r = _run("make", p, "--type", "mid", "--out", out, "--root", root)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "KV_CLAND_PGHALO OK type mid" in r.stdout and r.stdout.rstrip().endswith(f"; view root {root}")
    r = _run("list", p, "--root", root)
    assert r.returncode == 0 and f"; view root {root}" in r.stdout
    assert all("halo-grid ok" in ln for ln in r.stdout.splitlines() if ln.startswith("  "))
    r = _run("list", p)                                                          # default root: the tool checkout
    assert f"; view root {HERE.parent.parent}" in r.stdout and "NO-HALO-GRID" in r.stdout


def test_make_evaluates_the_overlaid_plan_not_a_simulation(plan, monkeypatch):
    """the grid check reads what type_overlay.apply_overlay returns: an apply step that dropped the halo must not pass"""
    for hc in plan["partition_types"]["mid"]["hard_cores"]:
        hc["pg_halo_um"] = 0                     # explicit 0 = off: the base plan has no halo (PG-EDGE-HALO-2 default would add one)
    real = TO.apply_overlay
    monkeypatch.setattr(KO.TO, "apply_overlay", lambda raw, ov: (real(raw, ov), copy.deepcopy(raw))[1])
    with pytest.raises(KO.Refused, match=r"HALO GRID: 5 core\(s\)"):
        KO.make_overlay(plan, "mid")
    assert all(w is None for w in KO.halo_grid_status(plan, "mid", NS, 1.296).values())   # `list` simulates: ok
    assert all(w for w in KO.grid_status(plan, "mid", NS, 1.296).values())                # the base plan has no halo


def _phy_plan(plan):
    """a die PHY domain around cl_i_vport_E_N_vo (type box [691.2, 777.6, 834.192, 834.192]) in both mid instances"""
    plan["die"]["pg"]["domains"] = [{"name": f"phy_{x:g}", "nets": ["VDDPHY", "VSS"],
                                     "rect_um": [x + 682.56, 768.96, x + 842.4, 842.4]} for x in (864.0, 1728.0)]
    return plan


def test_phy_domain_core_refused_like_the_kit_excludes_it(plan):
    import gen_phys as GP
    import schema as S
    _phy_plan(plan)
    doms = GP.phy_pg_domains(S.Plan(plan), "mid")
    assert {i for d in doms for i in d[4]} == {"u_bound.u_cland_i_vport_E_N_vo"}                # the kit's phy_insts
    with pytest.raises(KO.Refused, match=r"HALO GRID: 1 core\(s\).*cl_i_vport_E_N_vo: u_bound\.u_cland_i_vport_E_N_vo "
                                         r"is a PHY-domain macro"):
        KO.make_overlay(plan, "mid")
    st = KO.halo_grid_status(plan, "mid", NS, 1.296)
    assert {i for i, w in st.items() if w} == {"cl_i_vport_E_N_vo"}


@pytest.mark.parametrize("bad", ["missing", None, 5, "", ["x"]])
@pytest.mark.parametrize("row", [0, 6])                                          # an ns core / the join (not edited)
def test_hard_core_without_string_inst_refused(plan, tmp_path, bad, row):
    hc = plan["partition_types"]["mid"]["hard_cores"][row]
    if bad == "missing":
        del hc["inst"]
    else:
        hc["inst"] = bad
    with pytest.raises(KO.Refused, match=rf"hard_cores\[{row}\] has no non-empty string inst"):
        KO.make_overlay(plan, "mid")
    p, out = _dump(plan, tmp_path / "plan.json"), tmp_path / "ov.json"
    out.write_text("stale")
    _refused(_run("make", p, "--type", "mid", "--out", out), "has no non-empty string inst")
    assert not out.exists()
    _refused(_run("list", p), "has no non-empty string inst")


def test_ns_contents_reported_uncovered(plan, tmp_path):
    ct = plan["partition_types"]["sink"]["contents"]
    ct += [{"inst": "u_ns_mod", "module": W259, "lef": "views/x.lef"},
           {"inst": "u_ns_pm", "module": "wrap_t", "physical_master": "kv_cland_w909_ns_e56d0", "lef": "views/y.lef"},
           {"inst": "u_ns_nolef", "module": W259},
           {"inst": "u_ew", "module": "kv_cland_w257_ew_69586", "lef": "views/z.lef"}]
    assert KO.uncovered_contents(plan) == {"sink": [("u_ns_mod", W259), ("u_ns_pm", "kv_cland_w909_ns_e56d0")]}
    p, out = _dump(plan, tmp_path / "plan.json"), tmp_path / "ov.json"
    want = "KV_CLAND_PGHALO UNCOVERED-CONTENT sink: 2 contents[] row(s)"
    r = _run("make", p, "--type", "mid", "--out", out)
    assert r.returncode == 0 and want in r.stdout and "u_ns_nolef" not in r.stdout and "u_ew" not in r.stdout, r.stdout
    r = _run("list", p)
    assert r.returncode == 0 and want in r.stdout
    del ct[-4:-2]
    assert "UNCOVERED-CONTENT" not in _run("make", _dump(plan, p), "--type", "mid", "--out", out).stdout


# ------------------------------------------- PG-EDGE-HALO-2: the default (KV-PV-REBUILD 12-18)
def _pi(hc):
    return hc.get("physical_inst") or hc["inst"]


def _halos(plan):
    import gen_phys as GP
    import schema as S
    return GP.core_pg_halos(S.Plan(plan), "mid")


def test_default_halo_on_ns_cores_without_overlay(plan, capsys):
    """routed kv3_pv_v4: halo {0} left the tile M5 VSS strap 96 nm above the cland _ns top face -> M5 VSS/signal shorts"""
    import gen_phys as GP
    import schema as S
    P = S.Plan(plan)
    assert GP.core_pg_halos(P, "mid") == {"u_bound.u_cland_" + i[3:]: 1.296 for i in NS}     # EW and JOIN stay out
    txt = "\n".join(GP.core_pg_grids(P, "mid", GP.type_macros(P, "mid")))
    assert [ln for ln in txt.splitlines() if ln.startswith("define_pdn_grid") and "core_pg_M5_h1296" in ln and "-halo {1.296}" in ln]
    assert "PG-EDGE-HALO-2 type mid: pg_halo_um defaulted to 1.296 um: 5 of 5 kv_cland _ns core(s) landed in a halo grid" in capsys.readouterr().err


def test_explicit_halo_value_wins_over_default(plan, capsys):
    import gen_phys as GP
    import schema as S
    ns = [hc for hc in plan["partition_types"]["mid"]["hard_cores"] if KO.NS_MODULE.match(hc["module"])]
    ns[0]["pg_halo_um"] = 0          # opt out
    ns[1]["pg_halo_um"] = 2.16       # an overlay value
    got = _halos(plan)
    assert _pi(ns[0]) not in got and got[_pi(ns[1])] == 2.16
    assert sorted(got.values()) == [1.296, 1.296, 1.296, 2.16]
    GP.core_pg_grids(S.Plan(plan), "mid", GP.type_macros(S.Plan(plan), "mid"))
    assert "defaulted to 1.296 um: 3 of 3 kv_cland _ns core(s) landed" in capsys.readouterr().err


def test_default_never_touches_other_modules(plan):
    for hc in plan["partition_types"]["mid"]["hard_cores"]:
        if not KO.NS_MODULE.match(hc["module"]):
            assert _pi(hc) not in _halos(plan)


def test_keyless_sibling_is_covered_by_the_default(plan):
    """overlay `uncovered_types` and the HALO-DROPPED advisory read the default too: a keyless sibling is not uncovered"""
    plan["partition_types"]["sink"]["hard_cores"] = _seat([SIB], Path(plan["partition_types"]["mid"]["hard_cores"][0]["lef"]).parents[2])
    assert KO.uncovered_types(plan, "mid") == {}
    ov, _ = KO.make_overlay(plan, "mid")
    assert ADV.findings(TO.apply_overlay(plan, ov)) == []


# ------------------------------------------- PG-EDGE-HALO-2: receipt denominator, null, module key, kit level
def test_null_halo_is_absent_like_the_overlay_tool(plan):
    """pg_halo_um: null = absent in kv_cland_pghalo_overlay._halo, so it takes the default; 0 stays an explicit off"""
    ns = [hc for hc in plan["partition_types"]["mid"]["hard_cores"] if KO.NS_MODULE.match(hc["module"])]
    for hc in ns:
        hc["pg_halo_um"] = None
    assert len(_halos(plan)) == 5
    assert KO._halo(ns[0]) == 0.0
    ns[0]["pg_halo_um"] = 0
    assert _pi(ns[0]) not in _halos(plan)


def test_default_keys_on_module_not_physical_master(plan):
    for hc in plan["partition_types"]["mid"]["hard_cores"]:
        if hc["inst"] == NS[0]:
            hc["physical_master"], hc["module"] = "other_master", "ot_something_else"
        if hc["inst"] == JOIN:
            hc["physical_master"] = W259          # an ns physical_master on a non-ns module: not matched
    got = _halos(plan)
    assert "u_bound.u_cland_" + NS[0][3:] not in got and "u_bound.u_pv_u_g0_j" not in got and len(got) == 4


def _census(plan, tn="mid", landed=(), why=None):
    import gen_phys as GP
    import schema as S
    return GP._halo_default_census(S.Plan(plan), tn, set(landed), why or {})


def test_census_names_every_defaulted_core_that_did_not_land(plan, capsys):
    """the receipt denominator is every defaulted core plus every _ns contents[] row: a silently inert default must show"""
    import gen_phys as GP
    import schema as S
    plan["partition_types"]["mid"]["contents"] = [{"inst": "cx", "module": W259, "lef": "x.lef"},
                                                  {"inst": "cy", "physical_master": W259, "lef": "y.lef"},
                                                  {"inst": "cn", "module": W259}]          # no lef: not placed, not counted
    lines = _census(plan)
    assert lines[0].startswith("PG-EDGE-HALO-2 type mid: pg_halo_um defaulted to 1.296 um: 0 of 7 kv_cland _ns core(s) landed")
    assert len([ln for ln in lines if "NOT LANDED" in ln]) == 7
    assert any("NOT LANDED cx: contents[] row" in ln for ln in lines) and not any("NOT LANDED cn" in ln for ln in lines)
    del plan["partition_types"]["mid"]["contents"]
    lines = _census(plan)
    assert lines[0].startswith("PG-EDGE-HALO-2 type mid: pg_halo_um defaulted to 1.296 um: 0 of 5 ")
    plan["partition_types"]["mid"].pop("core_pg_connect", None)
    # a PHY-domain macro (exclude) is named with its reason
    P = S.Plan(plan)
    pi = "u_bound.u_cland_" + NS[0][3:]
    GP.core_pg_grids(P, "mid", GP.type_macros(P, "mid"), exclude=(pi,))
    err = capsys.readouterr().err
    assert "4 of 5 kv_cland _ns core(s) landed" in err and f"NOT LANDED {pi}: PHY-domain macro" in err


def test_census_is_silent_without_ns_cores(plan, capsys):
    import gen_phys as GP
    import schema as S
    plan["partition_types"]["mid"]["hard_cores"] = [hc for hc in plan["partition_types"]["mid"]["hard_cores"]
                                                    if not KO.NS_MODULE.match(hc["module"])]
    P = S.Plan(plan)
    GP.core_pg_grids(P, "mid", GP.type_macros(P, "mid"))
    assert "PG-EDGE-HALO-2" not in capsys.readouterr().err


def _libs(plan, tmp_path):
    for hc in plan["partition_types"]["mid"]["hard_cores"]:
        lib = tmp_path / f"{hc['module']}_tt.lib"
        txt = "library(x) {\n cell(%s) { area : 200; }\n}\n" % hc["module"]
        lib.write_text(txt)
        (tmp_path / f"{hc['module']}_ff.lib").write_text(txt)
        hc["lib"] = str(lib)


def _own_views(plan):
    """OT_CORE_VIEW_UNPROVEN for exactly the PG views this test wrote (<name>.lef:<sha256>): they bear real core names, so the kit's core view check
    (core_view_db.stage_kit) rightly takes them for views nobody compared with a database"""
    views = {Path(hc["lef"]) for hc in plan["partition_types"]["mid"]["hard_cores"]}
    return ",".join(sorted(f"{v.name}:{hashlib.sha256(v.read_bytes()).hexdigest()}" for v in views))


def _kit_pdn(plan, out, **kw):
    import gen_phys as GP
    with pytest.MonkeyPatch.context() as mp:
        mp.setenv("OT_CORE_VIEW_UNPROVEN", _own_views(plan))
        GP.write_phys(copy.deepcopy(plan), out, trial=True, skip_ir=True, types=["mid"], **kw)
    return (out / "mid" / "pdn.tcl").read_bytes().replace(str(out).encode(), b"<OUT>")


def test_kit_level_keyless_pdn_equals_overlay_kit_pdn(plan, tmp_path):
    """the default is locked at kit level: a keyless plan's pdn.tcl is byte-identical to the one built from the overlay"""
    _libs(plan, tmp_path)
    ov, _ = KO.make_overlay(plan, "mid")
    ovp = tmp_path / "ov.json"
    ovp.write_text(json.dumps(ov))
    keyless = _kit_pdn(plan, tmp_path / "a")
    overlaid = _kit_pdn(plan, tmp_path / "b", type_overlay=str(ovp))
    assert keyless == overlaid
    assert b"-halo {1.296}" in keyless
    off = copy.deepcopy(plan)
    for hc in off["partition_types"]["mid"]["hard_cores"]:
        hc["pg_halo_um"] = 0
    legacy = _kit_pdn(off, tmp_path / "c")                    # explicit 0 = the legacy -halo {0} kit
    assert legacy != keyless and b"-halo {1.296}" not in legacy


def test_kit_stops_on_the_test_views_without_the_exception(plan, tmp_path, monkeypatch):
    """the exception above is needed and stays narrow: without it, or with another sha, the kit stops on these views"""
    import gen_phys as GP
    _libs(plan, tmp_path)
    for i, accept in enumerate((None, f"{W259}.lef:" + "0" * 64)):
        monkeypatch.delenv("OT_CORE_VIEW_UNPROVEN", raising=False)
        if accept:
            monkeypatch.setenv("OT_CORE_VIEW_UNPROVEN", accept)
        with pytest.raises(ValueError, match="CORE-VIEW-UNPROVEN") as e:
            GP.write_phys(copy.deepcopy(plan), tmp_path / f"s{i}", trial=True, skip_ir=True, types=["mid"])
        assert f"{W259}.lef" in str(e.value)


def test_shared_class_and_value_exist_once():
    import gen_phys as GP
    import pg_halo_default as PHD
    assert KO.NS_MODULE is PHD.NS_MODULE and GP.KV_CLAND_NS_MODULE is PHD.NS_MODULE
    assert KO.DEFAULT_HALO_UM == GP.KV_CLAND_NS_HALO_UM == PHD.HALO_UM == 1.296
    import inspect                      # re.compile caches equal patterns, so identity alone cannot see a copied regex
    for mod in (KO, GP):
        assert 're.compile(r"^kv_cland' not in inspect.getsource(mod)


def test_adv_pg_edge_pin_skips_defaulted_cores(plan, monkeypatch):
    """ADV-PG-EDGE-PIN reads the raw pg_halo_um: a core that takes the default is haloed and must not be checked as 'no halo'"""
    import adv_geom_static as AG
    seen = []
    monkeypatch.setattr(AG, "pg_edge_pins", lambda hc, pdir: (seen.append(hc["inst"]), (0, []))[1])
    AG._pg_edge_pin(plan, None)
    assert NS[0] not in seen and EW in seen and JOIN in seen
    seen.clear()
    next(hc for hc in plan["partition_types"]["mid"]["hard_cores"] if hc["inst"] == NS[0])["pg_halo_um"] = 0
    AG._pg_edge_pin(plan, None)
    assert NS[0] in seen


def test_receipt_core_pg_connect_false_prints_through_write_phys(plan, tmp_path, capsys):
    """write_type_kit never calls core_pg_grids when core_pg_connect is false: the receipt must come from the kit path"""
    plan["partition_types"]["mid"]["core_pg_connect"] = False
    _libs(plan, tmp_path)
    _kit_pdn(plan, tmp_path / "k")
    err = capsys.readouterr().err
    assert "PG-EDGE-HALO-2 type mid: pg_halo_um defaulted to 1.296 um: 0 of 5 kv_cland _ns core(s) landed" in err
    assert err.count("core_pg_connect is false: no macro grid") == 5


def test_receipt_names_the_m7_publish_core(tmp_path, capsys):
    import gen_phys as GP
    import schema as S
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    raw["partition_types"]["mid"]["hard_cores"] = _seat(CORES, tmp_path, layer={"kv_cland_w909_ns_e56d0": "M7"})
    P = S.Plan(raw)
    GP.core_pg_grids(P, "mid", GP.type_macros(P, "mid"))
    err = capsys.readouterr().err
    pi = "u_bound.u_cland_" + NS[4][3:]
    assert "4 of 5 kv_cland _ns core(s) landed" in err and f"NOT LANDED {pi}: M7 publish path (PG-CORECONN-3)" in err


def test_halo_dropped_counts_a_defaulted_core_as_haloed(plan, tmp_path):
    """HALO-DROPPED needs a haloed sibling: the only haloed row is a keyless (defaulted) ns core, the other type's core has
    an explicit 0.  Without the default in the `haloed` map the advisory would stay silent."""
    plan["partition_types"]["sink"]["hard_cores"] = _seat([SIB], tmp_path)
    plan["partition_types"]["sink"]["hard_cores"][0]["pg_halo_um"] = 0
    for hc in plan["partition_types"]["mid"]["hard_cores"]:
        if KO.NS_MODULE.match(hc["module"]):
            hc["pg_halo_um"] = 0
    next(hc for hc in plan["partition_types"]["mid"]["hard_cores"] if hc["inst"] == NS[0]).pop("pg_halo_um")
    adv = [ln for ln in ADV.findings(plan) if " HALO-DROPPED " in ln]
    assert len(adv) == 2 and any(" sink" in ln for ln in adv)       # sink's core and mid's explicit-0 siblings share the module
