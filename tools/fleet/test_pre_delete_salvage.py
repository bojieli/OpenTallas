import tarfile

import pre_delete_export as PX


def test_salvage_keeps_verdict_plan_config_and_log_tail(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_PREDELETE_DIR", str(tmp_path / "state"))
    t = tmp_path / "build"
    (t / "run" / "logs").mkdir(parents=True)
    (t / "run" / "logs" / "3_5.log").write_text("x" * 200000 + "ERROR DPL-0036\n")
    (t / "plan_v2.json").write_text('{"a": 1}')
    (t / "config.mk").write_text("export A=1\n")
    (t / "KIT_RC").write_text("2\n")
    (t / "run" / "big.odb").write_bytes(b"0" * 100000)
    assert PX.record(str(t)) is None          # no routed database: no export row, the evidence is still saved
    (out,) = list((tmp_path / "state" / "evidence").rglob("*.tar.gz"))
    with tarfile.open(out) as tf:
        names = set(tf.getnames())
        tail = tf.extractfile("run/logs/3_5.log").read()
    assert names == {"run/logs/3_5.log", "plan_v2.json", "config.mk", "KIT_RC"}
    assert len(tail) == 65536 and tail.endswith(b"ERROR DPL-0036\n")


def test_salvage_empty_tree_writes_nothing(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_PREDELETE_DIR", str(tmp_path / "state"))
    (tmp_path / "t").mkdir()
    assert PX.salvage(str(tmp_path / "t")) is None
