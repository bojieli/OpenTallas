import pytest

import delta_svc_lo_mpl_1203 as D


def plan():
    types = {}
    for k in range(D.TYPES):
        rows = [dict(inst=f"u_bound.u_a_{k}_g_land_{i}_u_h0.g_768x256.u_mem", module=D.RULES[0][1]) for i in range(4)]
        rows += [dict(inst=f"u_bound.u_a_{k}_{suffix}", module=master) for suffix, master, _, _ in D.RULES[1:]]
        rows += [dict(inst=f"u_bound.u_a_{k}_u_h1.g_256x256.u_mem", module="ot_sram_1r1w_256x256_m1_r0c0")]
        types[f"svc_lo_x__t{k}"] = dict(contents=rows)
    return dict(partition_types=types)


def test_renames_seven_per_type_and_keeps_first_branch():
    p = plan()
    changes = D.apply(p)
    assert len(changes) == 7 * D.TYPES
    names = [r["inst"] for r in p["partition_types"]["svc_lo_x__t0"]["contents"]]
    assert "u_bound.u_a_0_u_iq.genblk2.genblk1.g_1024x35.u_mem" in names
    assert "u_bound.u_a_0_u_mq.genblk2.genblk1.genblk1.genblk1.g_128x23.u_mem" in names
    assert "u_bound.u_a_0_u_sq.genblk2.genblk1.genblk1.g_1024x39.u_mem" in names
    assert "u_bound.u_a_0_g_land_0_u_h0.genblk2.g_768x256.u_mem" in names
    assert "u_bound.u_a_0_u_h1.g_256x256.u_mem" in names


def test_refuses_second_application_and_missing_name():
    p = plan()
    D.apply(p)
    with pytest.raises(AssertionError):
        D.apply(p)
    q = plan()
    q["partition_types"]["svc_lo_x__t3"]["contents"].pop(0)
    with pytest.raises(AssertionError):
        D.apply(q)
