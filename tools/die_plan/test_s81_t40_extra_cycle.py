import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s81_t40_extra_cycle as R  # noqa: E402

T = R.TYPE


def toy():
    kids = [("p%d" % i, i, "rst_n_t%d" % (40 + i), 40 + i, [float(i), 8.608]) for i in range(6)]
    pkids = [("p%d" % i, i, "rst_n_t%d" % (44 + i), 44 + i, [float(i) + (172.8 if i else 0.0), 8.608]) for i in range(6)]
    mk = lambda ks: [dict(part=p, index=i, node=n, tap=t, xy_um=xy) for p, i, n, t, xy in ks]  # noqa: E731
    sc = {"collector": {"types": {T: {"collector_root_node": "rst_n_t40", "children": mk(kids),
                                      "local_sources": [dict(name="ft1_i", node="rst_n_t28", tap=28), dict(name="leafdn_i0", node="rst_n_t16", tap=16)]}}}}
    pl = {"partition_types": {T: {"note": "x", "clock": {"landing_contract": {"collector_root_node": "rst_n_t44", "collector_children": mk(pkids),
          "collector_local_sources": [dict(name="ft1_i", node="rst_n_t32", tap=32), dict(name="leafdn_i0", node="rst_n_t20", tap=20)]}}}}}
    return sc, pl


def test_changed_fields_21_root_separate():
    sc, pl = toy()
    out, pout, ch, roots = R.apply_row(sc, pl)
    # 6 children x (node, tap) = 12 + xy of children 1..5 = 5 + 2 sources x (node, tap) = 4  -> 21
    assert len(ch) == 21
    assert roots == ("rst_n_t40", "rst_n_t44")
    row = out["collector"]["types"][T]
    assert row["collector_root_node"] == "rst_n_t44"
    assert row["children"][5]["node"] == "rst_n_t49" and row["local_sources"][0]["node"] == "rst_n_t32"
    assert "one extra cycle on t40 (12-03 rule)" in pout["partition_types"][T]["note"]
    assert "one extra cycle on t40 (12-03 rule)" in row["note_extra_cycle"]


def test_inputs_not_modified_and_idempotent():
    sc, pl = toy()
    s0 = json.dumps(sc, sort_keys=True)
    out, _, ch, _ = R.apply_row(sc, pl)
    assert json.dumps(sc, sort_keys=True) == s0
    _, _, ch2, roots2 = R.apply_row(out, pl)
    assert ch2 == [] and roots2[0] == roots2[1]


def test_child_mismatch_refused():
    sc, pl = toy()
    pl["partition_types"][T]["clock"]["landing_contract"]["collector_children"][2]["part"] = "other"
    try:
        R.apply_row(sc, pl)
    except ValueError:
        return
    raise AssertionError("mismatch not refused")
