import kv_pvcol_applied as C


def cmds(asb_by_col, landed_by_col, bound_by_col):
    return [dict(sink=f"pvw_0__u_s{c}_b{b}", asb=asb_by_col[c], bound=bound_by_col[c], landed=landed_by_col[c]) for c in asb_by_col for b in range(8)]


ASB = {0: 56, 1: 50, 2: 36}
BOUND = {0: 68, 1: 61, 2: 39}


def test_applied_table_passes():
    ok, info = C.verdict(cmds(ASB, {c: a + 36 for c, a in ASB.items()}, BOUND))
    assert ok and info["distinct"] == 1 and info["off_the_common_depth"] == 0


def test_stale_table_ignored_fails():            # the bind dropped the table: every command lands at its bound depth
    ok, info = C.verdict(cmds(ASB, BOUND, BOUND))
    assert not ok and info["padded"] == 0 and info["distinct"] == 3


def test_one_column_off_by_one_fails():
    landed = {c: a + 36 for c, a in ASB.items()}
    landed[1] += 1
    ok, info = C.verdict(cmds(ASB, landed, BOUND))
    assert not ok and info["off_the_common_depth"] == 8


def test_no_commands_is_not_a_pass():
    assert not C.verdict([])[0]
