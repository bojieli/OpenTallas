#!/usr/bin/env python3
"""Registers of the lep that survive synthesis merging with OT_S81SL_LEP_RXQ1 / OT_S81SL_LEP_TXP<n>.

  lep_stage_count.py TOP [DEFINE ...]     TOP = ab_idxq (lepw_mu_LP t2), ab_tpr (lepw_mus_LP t2), a_nrt, ...; slice instance parameters
Flatten + opt_merge with keep_hierarchy honoured, once without and once with the defines; the kept stage bits must equal the added
bits planned here (exit 1 if not): TXP n x 4 lanes x (valid + 553 data); RXQ1 the head bundle (reported, must be > 0).
"""
import json, os, re, subprocess, sys, tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RTL = ROOT / "physical/die_plan/s81/bind/source_modules/portfix178/ot_s81sl_slice_lep.sv"
YOSYS = os.environ.get("YOSYS") or os.path.expanduser("~/.local/opentallas-tools/yosys-0.68/bin/yosys")
LIB = " ".join(f"{ROOT}/rtl/lib/{f}.sv" for f in ("ot_rst_relay", "ot_rst_relay_tree3", "ot_sram_oldread_wreg", "ot_sram_showahead_1r1w"))
PAR = dict(CRED=12, DR=12, DT=512, IN_PIPE=1, NATIVE32=1, NB=80, RX_SRAM=1, SRAM=1)


def count(top, defines):
    with tempfile.TemporaryDirectory(dir=os.environ.get("OT_CENSUS_TMP")) as d:
        d = Path(d)
        (d / "r.ys").write_text(f"read_verilog -sv -defer -DSYNTHESIS {' '.join('-D' + x for x in defines)} {LIB} {RTL}\n"
                                f"hierarchy -top ot_s81sl_lep_mu_{top} {' '.join(f'-chparam {k} {v}' for k, v in PAR.items())}\n"
                                f"proc\nflatten\nopt_expr\nopt_merge\nopt_clean -purge\nwrite_json {d}/n.json\n")
        r = subprocess.run([YOSYS, "-q", "-s", str(d / "r.ys")], capture_output=True, text=True)
        if r.returncode:
            sys.exit((r.stderr or r.stdout)[-600:])
        mods = json.loads((d / "n.json").read_text())["modules"]
    kept = Counter()

    def walk(n):
        s = 0
        for c, v in mods[n]["cells"].items():
            if v["type"] in mods:
                w = walk(v["type"]); s += w
                if "ot_s81sl_lep_rxq" in v["type"]:
                    kept["TXP" if "g_txp" in c else "RXQ1"] += w
            elif re.fullmatch(r"\$_?\w*dff\w*", v["type"]):
                s += len(v["connections"]["Q"])
        return s
    return walk(next(n for n, m in mods.items() if int(str(m["attributes"].get("top", "0")), 2))), kept


def main(top, *defines):
    (b, kb), (n, k) = count(top, []), count(top, defines)
    txp = next((int(d[-1]) for d in defines if re.fullmatch(r"OT_S81SL_LEP_TXP[1-4]", d)), 0)
    ok = not kb and k["TXP"] == txp * 4 * 554 and (k["RXQ1"] > 0) == ("OT_S81SL_LEP_RXQ1" in defines) and n - b >= sum(k.values())
    print(f"LEP_STAGE_COUNT {top} {' '.join(defines)} registers {b} -> {n}, kept stage bits {dict(k)} {'PASS' if ok else 'FAIL'}")
    return not ok


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
