#!/usr/bin/env python3
"""With OT_KV_PEER_DIEID off the changed RTL must be what it was.

    python3 check_off_identity.py BASE_TREE NEW_TREE [--verilator V] [--r3 ORIG_DIR]

--r3: also compare the files of rtl/qwen_sys/peer_rf_r3_1105 with the unchanged copies in ORIG_DIR
(main results/kv_peer_rf_1105/rtl/qkd_hr_core_peer), with a planted change of their own.

Each changed file is preprocessed without the define in both trees; the token streams must be equal (equal
preprocessed source gives an equal elaborated netlist).  Control: one planted change in the root mux must be found.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

H = "rtl/qwen_sys/host_integrated_20261014/"
K = "physical/die_plan/qwen_kvsys/bind/"
FILES = [H + "qkd_host_peer_rank_codec.sv", H + "qkd_host_peer_root_mux.sv",
         "rtl/qwen_sys/kv_host_obs_20261019/qkd_host_root_admission_obsx.sv",
         "rtl/qwen_sys/kv_host_obs_20261019/qkd_host_root_admission_obsx_bo1.sv",
         K + "kv45/qkd_host_root_admission_obsx_bo1_c45.sv",
         K + "kv_host_wi/wrappers_s/qkd_hr_core_peer/qkd_hr_core_peer.sv",
         K + "kv_host_wi/parent.sv", K + "kv_host_wi/parent_src.sv"]


def tokens(verilator, path, define=()):
    r = subprocess.run([verilator, "-E", "-P", *define, str(path)], capture_output=True, text=True, check=True)
    return re.findall(r"\w+|[^\w\s]", r.stdout)


def main():
    base, new = Path(sys.argv[1]), Path(sys.argv[2])
    v = sys.argv[sys.argv.index("--verilator") + 1] if "--verilator" in sys.argv else "verilator"
    bad = 0
    for f in FILES:
        a, b = tokens(v, base / f), tokens(v, new / f)
        on = tokens(v, new / f, ("-DOT_KV_PEER_DIEID",))
        print(f"{'SAME' if a == b else 'DIFF'} off={len(b)} base={len(a)} on_differs={on != a} {f}")
        bad += a != b or on == a or not a
    text = (new / FILES[1]).read_text()
    old = "rr<=3'(chosen%7);"
    assert text.count(old) >= 1
    planted = Path(tempfile.mkdtemp()) / "planted_root_mux.sv"
    planted.write_text(text.replace(old, "rr<=3'(chosen%6);", 1))
    found = tokens(v, planted) != tokens(v, base / FILES[1])
    print(f"planted difference found: {found}")
    bad += not found
    if "--r3" in sys.argv:
        orig, d = Path(sys.argv[sys.argv.index("--r3") + 1]), new / "rtl/qwen_sys/peer_rf_r3_1105"
        names = ["qkd_host_peer_rank_codec_r3.sv", "qkd_host_peer_root_mux_r3.sv", "qkd_host_peer_link_r3.sv",
                 "qkd_hr_core_peer.sv"]
        for f in sorted(p.name for p in orig.glob("*.sv")):
            a, b = tokens(v, orig / f), tokens(v, d / f)
            on = tokens(v, d / f, ("-DOT_KV_PEER_DIEID",))
            print(f"{'SAME' if a == b else 'DIFF'} off={len(b)} base={len(a)} on_differs={on != a} r3/{f}")
            bad += a != b or (on != a) != (f in names) or not a
        text = (d / names[1]).read_text()
        assert "rr_hit=rr_hit|({3{g[r]}}&3'(r%7));" in text
        planted.write_text(text.replace("&3'(r%7));", "&3'(r%6));", 1))
        found = tokens(v, planted) != tokens(v, orig / names[1])
        print(f"r3 planted difference found: {found}")
        bad += not found
    print("OFF-IDENTITY", "FAIL" if bad else "PASS")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
