"""Scratch transfer fixtures must never supply a GAP-AUDIT candidate."""
import gap_collect


def test_candidates_skip_push_tmp(monkeypatch, tmp_path):
    monkeypatch.setattr(gap_collect, "COORD", tmp_path)
    (tmp_path / "lanes").mkdir()
    (tmp_path / "autopilot").mkdir()
    status = []
    stages = ["plan_current\titem\tkit"]
    for lane in (".push-tmp", ".push-tmp-backup"):
        root = "/scratch/" + lane
        stages.append(f"yes\tX\tepyc7:{root}/schedule")
        row = [""] * 15
        row[1], row[9], row[10], row[14] = "X", "epyc7", root + "/kit/", f"epyc7:{root}/hint extra"
        status.append("\t".join(row))
    (tmp_path / "lanes/TYPE-STATUS.tsv").write_text("\n".join(status))
    (tmp_path / "autopilot/kit_wave_stages.tsv").write_text("\n".join(stages))

    assert gap_collect.candidates([("S81", "X")])["epyc7"] == {
        "/scratch/.push-tmp-backup/" + name for name in ("kit", "hint", "schedule")
    }
