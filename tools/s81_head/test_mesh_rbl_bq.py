"""ot_s81hd_mesh_ep_core with RBL 1 must not build with a copy FIFO of fewer than 10 records."""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
CORE = ROOT / 'rtl/dsrom_sys/s81_head/ot_s81hd_mesh_ep_core.sv'
YOSYS = shutil.which('yosys') or next(
    iter(sorted(map(str, Path.home().glob('.local/opentallas-tools/yosys-*/bin/yosys')))), None)


def shell_with_guard():
    """The core's own parameter list and guard, without the logic around them."""
    s = CORE.read_text()
    core = s[s.index('module ot_s81hd_mesh_ep_core #('):]
    params = core[:core.index(') (')]
    guard = re.search(r'\n    if \(RBL != 0.*?\n    end\n', core, re.S)
    assert guard, 'no RBL / BQ guard in ot_s81hd_mesh_ep_core'
    return params + ') ();' + guard[0] + 'endmodule\n'


@pytest.mark.skipif(YOSYS is None, reason='no yosys')
@pytest.mark.parametrize('rbl,bq,ok', [(0, None, True), (0, 7, True), (1, None, False), (1, 7, False), (1, 9, False),
                                       (1, 10, True)])
def test_build_stops_for_short_fifo(tmp_path, rbl, bq, ok):
    (tmp_path / 'g.sv').write_text(shell_with_guard())
    par = f'-chparam RBL {rbl}' + ('' if bq is None else f' -chparam BQ {bq}')
    r = subprocess.run([YOSYS, '-q', '-p', f'read_verilog -sv {tmp_path}/g.sv; hierarchy -top ot_s81hd_mesh_ep_core {par}'],
                       capture_output=True, text=True)
    assert (r.returncode == 0) is ok, r.stdout + r.stderr
    if not ok:
        assert 'fatal' in (r.stdout + r.stderr).lower()
