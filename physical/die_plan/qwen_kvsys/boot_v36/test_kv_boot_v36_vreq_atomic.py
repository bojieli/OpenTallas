"""pvrq atomicity: a split arrival is refused; a sink-side input pipe (bind_core_input_pipe.json) is part of it."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kv_boot_v36 as B  # noqa: E402


def groups(tmp_path, pipes):
    m = lambda port, bits, stages, lane: dict(sink_port=port, sink_bits=[bits], source="pvw_1__u_ctl.req_" + port[3:],
                                              asbuilt_stages=1, landed_stages=stages, lane=lane)
    (tmp_path / "bus_groups.json").write_text(json.dumps(dict(landing=[dict(sink="vport_WN_0", members=[
        m("pr_t", [0, 13], 63, "L2693"), m("pr_valid", [0, 0], 62, "L1957")])])))
    if pipes is not None:
        (tmp_path / "bind_core_input_pipe.json").write_text(json.dumps(pipes))
    return B.Groups(tmp_path / "bus_groups.json")


def test_torn_face_refused(tmp_path):
    with pytest.raises(ValueError, match="split V request arrival"):
        B.path_members(groups(tmp_path, None), "pvrq_WN_0")


def test_sink_pipe_equalizes(tmp_path):
    got = B.path_members(groups(tmp_path, {"vport_WN_0.pr_valid[0]": 1}), "pvrq_WN_0")
    assert {m["bnd"] for m in got} == {63}


def test_uneven_pipe_refused(tmp_path):
    with pytest.raises(ValueError, match="uneven input pipe"):
        B.path_members(groups(tmp_path, {"vport_WN_0.pr_t[0]": 1}), "pvrq_WN_0")
