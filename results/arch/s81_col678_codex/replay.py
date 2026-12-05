"""Replay a sealed column plan with the LOCKSTEP678B reference and vectors."""
from pathlib import Path
import re
import subprocess
import sys

root = Path(sys.argv[1]).resolve()
arm = sys.argv[2]
if arm not in ("old", "fixed"):
    raise ValueError(arm)
src = root / "input"
out = root / arm
out.mkdir(exist_ok=True)
tb = (src / "tb_stg.sv").read_text()

def insert_before(marker, addition):
    global tb
    if tb.count(marker) != 1:
        raise ValueError(marker)
    tb = tb.replace(marker, addition + "\n" + marker)

insert_before("    integer m_r2_u_e13_cfg", "    integer cfg2 = 0, checked = 0;")
insert_before("        if (edges >= T0 && dut.u_r2.u_e13.cfg", """
        if (edges >= T0) begin
            checked = checked + 1;
            if (dut.u_r2.u_e13.cfg !== h_r2_u_e13_cfg[1]) cfg2 = cfg2 + 1;
        end""")
insert_before('        $display("STAGE_LOCKSTEP', """
        $display("CFG samples=%0d toggles=%0d mismatches_plus2=%0d mismatches_plus3=%0d",
                 checked, t_r2_u_e13_cfg, cfg2, m_r2_u_e13_cfg);""")
(out / f"tb_{arm}.sv").write_text(tb)
(out / f"{arm}.sv").write_bytes((src / f"{arm}.sv").read_bytes() + (src / "btop.sv").read_bytes())
if not (out / "base_renamed.sv").exists():
    (out / "base_renamed.sv").symlink_to(src / "base_renamed.sv")
(out / "vec").mkdir(exist_ok=True)
args = (src / "vec/ARGS").read_text()
(out / "vec/ARGS").write_text(re.sub(r"\+OT_ROM_DIR=\S+", "+OT_ROM_DIR=" + str(src / "vec"), args))
script = (root / "harness/frame_station_stage_bench.sh").read_text()
marker = "-f tools/s81_dv/frame_bench.f "
assert script.count(marker) == 1
script = script.replace(marker, f"-f {root}/harness/frame_bench.f -y rtl/v41rom -y rtl/common -y rtl/lib -y rtl/hdc +libext+.sv ")
(out / "bench.sh").write_text(script)
subprocess.run(["bash", str(out / "bench.sh"), "lock", arm, str(out)], cwd=root / "design", check=True)
log = (out / f"lock_{arm}/run.log").read_text()
print(re.search(r"^CFG .+$", log, re.M)[0])
passed = arm == "fixed"
assert re.search(r"^STAGE_LOCKSTEP " + ("PASS" if passed else "FAIL") + r" edges=1500 compared_pins=325 ", log, re.M)
samples, toggles, two, three = map(int, re.search(r"CFG samples=(\d+) toggles=(\d+) mismatches_plus2=(\d+) mismatches_plus3=(\d+)", log).groups())
assert samples > 0 and toggles > 0
assert (two > 0 and three == 0) if passed else (two == 0 and three > 0)
