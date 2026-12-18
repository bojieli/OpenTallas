#!/usr/bin/env python3
"""gen_stubs.py MACRO_DIR OUT_DIR : combinational stand-ins for the hard memory macros, for the yosys default-form identity proofs
(run_eq.sh).  The macro blackboxes (physical/asap7_memory_macros_v2/<m>/<m>_bb.v) have no SAT model, so equiv_simple cannot prove anything
whose cone crosses one.  Each stand-in has the macro's exact port list and drives EVERY output bit with the XOR-reduction of EVERY input
bit: both designs under comparison get the same stand-in, so the proof covers all logic around the macros, and a change in what drives a
macro input (or in how a macro output is used) shows up as unproven cells when the change alters WHICH signals feed a macro (an added or removed driver, or a changed value).  A pure
permutation of a macro's input bits is invisible to the proof (the XOR is symmetric), and run_eq.sh does not test that: its negative
controls are the XOUT1 builds.  The macros
themselves (their contents and timing) are NOT covered.  Needs only the _bb.v files; the three macros of ot_s81sl_xs4 are generated."""
import os
import re
import sys

MACROS = ["ot_rom_4096x72_m8", "ot_sram_1r1w_128x256_m1_r2c2", "ot_sram_1r1w2c_128x64_m1"]


def stub(src):
    m = re.search(r"module\s+(\w+)\s*(#\s*\((.*?)\))?\s*\((.*?)\)\s*;", src, re.S)
    if not m:
        sys.exit("gen_stubs: no module header found")
    name, params, body = m.group(1), m.group(3), m.group(4)
    ports = re.findall(r"(input|output)\s+(?:wire|reg)?\s*(\[[^\]]*\])?\s*(\w+)", body)
    ins = [p[2] for p in ports if p[0] == "input"]
    outs = [p[2] for p in ports if p[0] == "output"]
    if not ins or not outs:
        sys.exit(f"gen_stubs: {name}: no inputs or no outputs parsed")
    o = f"module {name}" + (f" #({params})" if params else "") + "(" + ", ".join(p[2] for p in ports) + ");\n"
    for d, rng, n in ports:
        o += f"  {d} wire {rng} {n};\n"
    x = "^{" + ",".join(ins) + "}"
    for n in outs:
        o += f"  assign {n} = {{$bits({n}){{{x}}}}};\n"
    return name, o + "endmodule\n"


def main(macro_dir, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    for mac in MACROS:
        f = os.path.join(macro_dir, mac, mac + "_bb.v")
        name, text = stub(open(f).read())
        if name != mac:
            sys.exit(f"gen_stubs: {f} defines {name}, expected {mac}")
        open(os.path.join(out_dir, mac + ".v"), "w").write(text)
        print("gen_stubs:", mac)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
