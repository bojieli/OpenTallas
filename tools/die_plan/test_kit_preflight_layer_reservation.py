"""ATTEND 12-08: a kit the export would refuse for its M9 reservation is refused before the launch."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_preflight as K  # noqa: E402

GRANT = "set lay [$tech findLayer M8]\nodb::dbObstruction_create $blk $lay 0 0 9 9\n"


def kit(tmp_path, top, pdn):
    (tmp_path / "config.mk").write_text("export MAX_ROUTING_LAYER = %s\n" % top)
    (tmp_path / "pdn.tcl").write_text(pdn)
    return tmp_path


def test_m9_kit_with_only_the_old_m8_stripes_is_refused(tmp_path):
    got = K.layer_reservation(kit(tmp_path, "M9", "# M8 GRANT x\n" + GRANT))
    assert got and "obstructs no M9 track" in got[0]


def test_a_kit_that_does_not_route_m9_is_not_judged(tmp_path):
    assert K.layer_reservation(kit(tmp_path, "M7", GRANT)) == []
