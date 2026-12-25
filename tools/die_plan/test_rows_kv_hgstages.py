import json, sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind as B
import rows_kv_hgstages as R

T = "kv3_hg_v1p2"
MASTER = {T: R.EP_MASTERS[0]}


def plan():
    return dict(partition_types={T: {}, "kv3_hg_v1p3": {}})


def test_default_off_types_untouched():
    p = plan()
    assert R.apply(p, "^kv3_hg_v1p2$", R.DEFAULT, MASTER) == [T]
    assert p["partition_types"]["kv3_hg_v1p3"] == {}


def test_binder_reads_the_rows():
    p = plan()
    R.apply(p, "^kv3_hg_v1p2$", R.DEFAULT, MASTER)
    m = B.relay_depth_sink_map(p, T)
    assert m[(R.EP, "qi")] == [(6, 0, None)]
    assert m[(R.EP, "so")] == [(5, 13, 411)]          # the e-row read request so[12:0] is not staged
    assert [m[(R.EX.format(k), "xa")][0][0] for k in range(4)] == [8, 6, 4, 1]
    assert m[("ectl", "kgo")][0][0] == m[(R.EP, "qi")][0][0]
    assert B.relay_depth_map(p, T) == {}
    assert p["partition_types"][T]["leaf_params"][0]["params"] == dict(EX_ADD0=8, EX_ADD1=6, EX_ADD2=4, EX_ADD3=1)


def test_second_application_and_bad_values_fail():
    p = plan()
    R.apply(p, "^kv3_hg_v1p2$", R.DEFAULT, MASTER)
    with pytest.raises(SystemExit):
        R.apply(p, "^kv3_hg_v1p2$", R.DEFAULT, MASTER)
    with pytest.raises(SystemExit):
        R.apply(plan(), "^kv3_hg_v1p2$", (1, 2, 3), MASTER)
    with pytest.raises(SystemExit):
        R.apply(plan(), "^nothing$", R.DEFAULT, MASTER)


def test_declare_keeps_existing_and_is_idempotent():
    ab = dict(param_regen=dict(declare={"qkd_astk_ep_s_e": {"EO_E": 9}}))
    assert R.declare(ab) and not R.declare(ab)
    assert ab["param_regen"]["declare"]["qkd_astk_ep_s_e"] == dict(EO_E=9, EX_ADD0=0, EX_ADD1=0, EX_ADD2=0, EX_ADD3=0)


def test_schema_accepts_rows():
    jsonschema = pytest.importorskip("jsonschema")
    import schema as S
    p = plan()
    R.apply(p, "^kv3_hg_v1p2$", R.DEFAULT, MASTER)
    props = S.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]
    jsonschema.validate(p["partition_types"][T]["relay_depth"], props["relay_depth"])
    jsonschema.validate(p["partition_types"][T]["leaf_params"], props["leaf_params"])
