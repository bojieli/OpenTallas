"""reclass_next_iteration on the real c1x t7 / svc_hi rs t6 stops (GRT_KITS=<dir with t6,t7> + FAILFAST=old kit copy for the 'was' check).
A kit copy with macro LEFs needs its macros: review/macros.tsv in the copy, or <GRT_KITS>/<k>.macros.tsv dumped from its ODB
(post_place_review.tcl); without either the tool refuses (RECLASS-LOG-PATH 12-16: never classify as if there were no macros)."""
import os, shutil, sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import reclass_next_iteration as RC
K = os.environ.get("GRT_KITS")
@pytest.mark.skipif(not K, reason="real kit copies not provided")
@pytest.mark.parametrize("k,total", [("t7", 60546), ("t6", 48401)])
def test_reclass_real_kits(tmp_path, k, total):
    d = tmp_path / k; shutil.copytree(Path(K) / k, d)
    side = Path(K) / (k + ".macros.tsv")
    macros = str(side) if side.is_file() else None
    if not macros and not (d / "review/macros.tsv").is_file() and RC.macros_expected(d):
        with pytest.raises(RC.ReclassInputError, match="macros unknown"):
            RC.reclass(d)
        pytest.skip("kit copy %s has macro LEFs but no macros dump: provide %s" % (k, side))
    out = RC.reclass(d, macros=macros)
    assert out["was"]["cong_class"] == "NOT-CONGESTED" and out["was"]["cong_total"] == 0
    assert out["now"]["cong_total"] == total and out["now"]["cong_class"] != "NOT-CONGESTED"
    assert (d / "NEXT_ITERATION.reclass.json").exists() and "cong_class" in (Path(K) / k / "NEXT_ITERATION.json").read_text()
