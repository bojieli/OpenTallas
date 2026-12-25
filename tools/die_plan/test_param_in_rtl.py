import json, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import param_in_rtl as P


def mk(d, with_param=True, hook_failed=True):
    d = Path(d)
    (d / "rtl").mkdir()
    (d / "rtl" / "kv3_hg_v1p2.sv").write_text("qkd_astk_ep_s_e #(%s) u_ep (.clk(clk));\n" % (".EX_ADD0(8), .EX_ADD1(6)" if with_param else ""))
    rec = dict(hook_failed="PARAM_REGEN kv_pv_col_regen_d24.py: pair image pair_image_txdp.json is stale for this bind", status="PENDING: pair image stale") if hook_failed else {}
    (d / "param_regen.json").write_text(json.dumps(dict(file="", changed=[], derived=[], record=rec,
                                                         plan_leaf_params=[dict(type="kv3_hg_v1p2", module="qkd_astk_ep_s_e", params={"EX_ADD0": 8, "EX_ADD1": 6})])))


def test_present_with_stale_hook():
    with tempfile.TemporaryDirectory() as d:
        mk(d)
        rc, miss, st = P.check(d)
        assert rc == 0 and not miss and st["status"] == "PENDING: pair image stale"


def test_missing_param_is_flagged():
    with tempfile.TemporaryDirectory() as d:
        mk(d, with_param=False)
        rc, miss, st = P.check(d)
        assert rc == 3 and "EX_ADD0" in miss[0]


def test_no_param_regen_file():
    with tempfile.TemporaryDirectory() as d:
        assert P.check(d)[0] == 2
