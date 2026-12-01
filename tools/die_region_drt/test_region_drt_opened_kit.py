"""a --bay-openings kit counts as already opened; a plain kit does not"""
import json

import region_drt as R


def test_opened_kit(tmp_path):
    (tmp_path / "abstracts").mkdir()
    assert not R.opened_kit(tmp_path)
    (tmp_path / "kit.json").write_text(json.dumps(dict(die="x")))
    assert not R.opened_kit(tmp_path)
    (tmp_path / "kit.json").write_text(json.dumps(dict(bay_openings=dict(types=1))))
    assert R.opened_kit(tmp_path)
    (tmp_path / "kit.json").unlink()
    (tmp_path / "abstracts" / "a.lef.precut").write_text("")
    assert R.opened_kit(tmp_path)
