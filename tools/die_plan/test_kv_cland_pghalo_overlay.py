"""KV-PV-STRAP 12-16: kv_cland_pghalo_overlay (PG-EDGE-HALO-1 type overlay for the kv_cland *_ns cores).
python3 -m pytest -q tools/die_plan/test_kv_cland_pghalo_overlay.py

The core records are the real hard_cores rows of plan_row_KV-AREA-C5 (type kv3_pv_v6n: its four kv_cland_w259_ns_fce84
cores and cl_i_vport_E_N_vo, kv_cland_w909_ns_e56d0; the pv group-0 join; the kv_cland_w257_ew_69586 core of kv3_hg_v3), with
inst / physical_inst / module / lef / outline_um / orient / track_offset_um copied verbatim.  They are seated in the
864 x 864 'mid' type of examples/tiny_plan.json; the origins of the cores that lie outside that outline in the C5 plan are
moved inside it (noted per row), nothing else is changed."""
import copy
import json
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
VIEWS = "physical/die_plan/qwen_kvsys/kvhg1_views_1116"


def _cland(inst, master, orient, origin, outline):
    return {"inst": inst, "physical_inst": "u_bound.u_cland_" + inst[3:], "module": master,
            "lef": f"{VIEWS}/{master}/{master}.lef", "origin_um": origin, "outline_um": outline, "orient": orient,
            "track_offset_um": [0.012, 0.012]}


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
    {"inst": JOIN, "physical_inst": "u_bound.u_pv_u_g0_j", "module": "ot_qwen_tp8_pv_join_t",
     "lef": "physical/die_plan/qwen_kvsys/pvview_1103/views/ot_qwen_tp8_pv_join_t/ot_qwen_tp8_pv_join_t.lef",
     "origin_um": [449.28, 604.8], "outline_um": [172.8, 172.8], "orient": "MX", "track_offset_um": [-1.296, 0.0]},
]


@pytest.fixture
def plan():
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    raw["partition_types"]["mid"]["hard_cores"] = copy.deepcopy(CORES)
    return raw


def _dump(raw, path):
    path.write_text(json.dumps(raw, indent=1) + "\n")
    return path


def _run(*args):
    return subprocess.run([sys.executable, "-I", str(TOOL), *map(str, args)], capture_output=True, text=True)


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
    assert "KV_CLAND_PGHALO OK" in r.stdout and "on 5 core(s)" in r.stdout
    ov = json.loads(out.read_text())
    assert ov["base_plan_sha256"] == TO.plan_sha(TO.load_json(p))
    assert sorted(ov["hard_cores"]) == sorted(NS)
    c = subprocess.run([sys.executable, "-I", str(HERE / "type_overlay.py"), "check", str(p), str(out)],
                       capture_output=True, text=True)
    assert c.returncode == 0, c.stdout + c.stderr
    assert c.stdout.startswith("TYPE_OVERLAY OK")
    rec = json.loads(c.stdout.split("TYPE_OVERLAY OK", 1)[1])
    assert rec["changed"] == {"hard_cores": sorted(NS)}
    # the overlaid plan carries the halo on the ns cores only, and the PG-HALO advisory sees nothing wrong with it
    new = TO.apply_overlay(TO.load_json(p), ov)
    assert ADV.findings(new) == []


def test_halo_reaches_gen_phys_core_pg_halos(plan):
    import gen_phys as GP
    import schema as S
    ov, _ = KO.make_overlay(plan, "mid")
    halos = GP.core_pg_halos(S.Plan(TO.apply_overlay(plan, ov)), "mid")
    assert halos == {"u_bound.u_cland_" + i[3:]: 1.296 for i in NS}


def test_custom_halo_value(plan):
    ov, _ = KO.make_overlay(plan, "mid", 2.592)
    assert {v["pg_halo_um"] for v in ov["hard_cores"].values()} == {2.592}


@pytest.mark.parametrize("h", [0.0, 0.3, 0.2999, -1.296, 10.0001, 12.96, float("nan"), float("inf"), True, "1.296"])
def test_halo_out_of_range_refused(plan, h):
    with pytest.raises(KO.Refused, match="outside"):
        KO.make_overlay(plan, "mid", h)


@pytest.mark.parametrize("h", [0.3001, 1.296, 10.0])
def test_halo_range_edges_accepted(plan, h):
    ov, _ = KO.make_overlay(plan, "mid", h)
    assert len(ov["hard_cores"]) == 5


def test_range_floor_matches_adv_pg_halo_default():
    assert KO.MIN_HALO_UM == 0.3 and KO.DEFAULT_HALO_UM == 1.296
    assert TO.PG_HALO_MAX_UM == 10.0


def test_core_pg_connect_false_refused(plan):
    plan["partition_types"]["mid"]["core_pg_connect"] = False
    with pytest.raises(KO.Refused, match="core_pg_connect is false"):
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


def test_all_already_set_is_noop_and_writes_nothing(plan, tmp_path):
    for hc in plan["partition_types"]["mid"]["hard_cores"]:
        if hc["inst"] in NS:
            hc["pg_halo_um"] = 1.296
    assert KO.make_overlay(plan, "mid") == (None, NS)
    out = tmp_path / "ov.json"
    r = _run("make", _dump(plan, tmp_path / "plan.json"), "--type", "mid", "--out", out)
    assert r.returncode == 0 and "NOOP" in r.stdout and not out.exists()


@pytest.mark.parametrize("bad", [-1.0, "1.296", float("nan")])
def test_bad_existing_halo_refused(plan, bad):
    plan["partition_types"]["mid"]["hard_cores"][0]["pg_halo_um"] = bad
    with pytest.raises(KO.Refused, match="existing pg_halo_um"):
        KO.make_overlay(plan, "mid")


@pytest.mark.parametrize("args, why", [(["--halo", "0.2"], "outside"), (["--halo", "11"], "outside"),
                                       (["--type", "src"], "no hard core")])
def test_cli_refusals_exit_2_and_write_nothing(plan, tmp_path, args, why):
    out = tmp_path / "ov.json"
    argv = ["make", _dump(plan, tmp_path / "plan.json"), "--out", out] + (args if "--type" in args else ["--type", "mid"] + args)
    r = _run(*argv)
    assert r.returncode == 2 and "KV_CLAND_PGHALO REFUSED" in r.stdout and why in r.stdout
    assert not out.exists()


def test_cli_core_pg_connect_false_refused(plan, tmp_path):
    plan["partition_types"]["mid"]["core_pg_connect"] = False
    out = tmp_path / "ov.json"
    r = _run("make", _dump(plan, tmp_path / "plan.json"), "--type", "mid", "--out", out)
    assert r.returncode == 2 and "HALO-INERT" in r.stdout and not out.exists()


def test_list_names_the_ns_cores_only(plan, tmp_path):
    rows = KO.list_rows(plan)
    assert [(tn, [c[0] for c in cores]) for tn, _conn, cores in rows] == [("mid", NS)]
    assert KO.list_rows(plan, "^src$") == []
    r = _run("list", _dump(plan, tmp_path / "plan.json"), "--types-re", "mid")
    assert r.returncode == 0
    assert all(i in r.stdout for i in NS) and EW not in r.stdout and JOIN not in r.stdout
    assert "KV_CLAND_PGHALO LIST 1 type(s), 5 core(s)" in r.stdout
