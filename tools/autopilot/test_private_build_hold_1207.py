import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import autopilot as AP  # noqa: E402

K = "/s/kit-wave/s81/e/items/ot_s81sl_leaf__t2/attempt_%d/gen/ot_s81sl_leaf__t2"


def test_a_private_resume_of_the_same_unit_holds_the_wave_submit():
    ps = " 101 5 python3 /x/ot-run --mem 48 --threads 8 --dir %s -- bash run\n" % (K % 3)
    assert AP.private_build_of(dict(type="ot_s81sl_leaf__t2", path=K % 4), ps) == 101
    assert AP.private_build_of(dict(type="ot_s81sl_leaf__t2", path=K % 3), ps) == 0
    assert AP.private_build_of(dict(type="ot_s81sl_leaf__t21", path=K % 4), ps) == 0
