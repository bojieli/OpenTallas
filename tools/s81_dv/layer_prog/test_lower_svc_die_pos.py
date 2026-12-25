"""CFG frame: the die position field [57:55] that dsdv_svc_att reads with -DOT_SVC_DIEPOS."""
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lower_svc as L  # noqa: E402

RTL = Path(__file__).resolve().parents[3] / 'rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_att.sv'


def test_field():
    old = L.cfg_spec(allq=True, owner=(1 << 18) | (L.USER << 8) | 3, tag=3)
    assert old >> 55 == 0                                       # not sent: the frame is the old one
    for p in range(4):
        new = L.cfg_spec(allq=True, owner=(1 << 18) | (L.USER << 8) | 3, tag=3, die_pos=p)
        assert new ^ old == (4 | p) << 55                       # only [57:55] change


@pytest.mark.parametrize('bad', [4, -1, True, '1', 1.0])
def test_bad_position(bad):
    with pytest.raises(ValueError):
        L.cfg_spec(die_pos=bad)


def test_same_bits_as_the_rtl():
    t = RTL.read_text()
    assert re.search(r"h_type == 4'd12 && q_d\[57\]\) dp_r <= q_d\[56:55\];", t)
    assert re.search(r"sid_g\[5:4\] == \(DPX \? dp_r", t)


def test_frame_of_a_job():
    for f in ('_frames', '_frames_passes'):                      # both ways to build a job send the job's position
        src = Path(L.__file__).read_text().split(f'def {f}(self):')[1].split('\n    def ')[0]
        if 'cfg_spec(' in src:
            assert src.count('cfg_spec(') == src.count('die_pos=self.die_pos')
