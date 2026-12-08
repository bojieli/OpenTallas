"""abut_g0 is report only: a referenced pins file that is not found is warned about, it must not stop G0"""
import abut_g0


class R:
    def __init__(self):
        self.msgs = []

    def warn(self, check, msg, **kw):
        self.msgs.append(msg)


def test_missing_pins_file_warns_and_does_not_raise(tmp_path):
    core = lambda i, x: dict(inst=i, module="m", origin_um=[x, 0], outline_um=[10, 10], pins_file="gone.json")
    raw = dict(die=dict(name="d"), partition_types=dict(T=dict(hard_cores=[core("a", 0), core("b", 10)])))
    rep = R()
    out = abut_g0.g0_check(raw, rep, tmp_path, repo=tmp_path)
    assert out["mode"] == "report" and any("gone.json" in m for m in rep.msgs)
    assert abut_g0.g0_check(dict(die=dict(name="d"), partition_types={}), R(), tmp_path, repo=tmp_path)["pairs"] == 0
    assert abut_g0.MISSING == []
