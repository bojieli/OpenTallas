#!/usr/bin/env python3
"""Self-checking benches of the DIECOMP constructs against the 1-cycle reference, with failing mutations.  iverilog.
The memory model's access cycles are READ FROM THE EMITTED SDC, so the bench checks RTL against the constraint itself.
usage: run_benches.py [--work DIR]   (exit 0 = every good case PASS and every mutation FAIL)"""
import argparse, json, os, re, subprocess, sys, tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import emit  # noqa: E402

MAC = {"module": "dc_tb_mac", "pins": {"clk": "clk", "r_ce": "r_ce_in", "r_addr": "r_addr_in", "rd": "rd_out",
                                        "w_ce": "w_ce_in", "w_addr": "w_addr_in", "wd": "wd_in"}}
COMMON = ["rtl/common/diecomp/ot_dc_mcp_port.sv", "rtl/common/diecomp/ot_dc_phase.sv", "rtl/common/diecomp/ot_dc_ilv.sv",
          "rtl/physical/a0_core/ot_a0_icg_hop.sv", "rtl/test/diecomp/tb_dc_slowmem.sv"]


def sdc_cycles(sdc):
    """(in, out) clocks the SDC grants around a memory core (1 where there is no exception)."""
    inc = [int(n) for n in re.findall(r"-setup (\d+) -to \$c", sdc)]
    out = [int(n) for n in re.findall(r"-setup (\d+) -from \$c(?! -to)", sdc)]
    loop = [int(n) for n in re.findall(r"-setup (\d+) -from \$c -to \$c", sdc)]
    if loop:
        return loop[0], loop[0]
    return (inc or [1])[0], (out or [1])[0]


def run(work, tb, spec, defines, tamper=0):
    d = os.path.join(work, spec["name"] if spec else "ring")
    files = []
    if spec:
        os.makedirs(d, exist_ok=True)
        sp = os.path.join(d, "spec.json")
        json.dump(spec, open(sp, "w"))
        emit.main(["emit", sp, "--out", d])
        assert emit.main(["check", sp, "--out", d]) == 0
        sdc = open(os.path.join(d, spec["name"] + ".sdc")).read()
        if tamper:                                      # hand-edited constraint: one cycle more than the RTL gives
            sdc = re.sub(r"-setup (\d+) -from", lambda m: "-setup %d -from" % (int(m[1]) + tamper), sdc)
            open(os.path.join(d, spec["name"] + ".sdc"), "w").write(sdc)
            if emit.main(["check", sp, "--out", d]) != 1:
                return "BROKEN drift not detected"
        inc, outc = sdc_cycles(sdc)
        defines = dict(defines, DC_DUT=spec["name"], DC_IN=inc, DC_OUT=outc)
        files = [os.path.join(d, spec["name"] + ".sv")]
    os.makedirs(d, exist_ok=True)
    exe = os.path.join(d, "sim.vvp")
    cmd = ["iverilog", "-g2012", "-o", exe, "-s", "tb"] + ["-D%s=%s" % kv for kv in defines.items()]
    cmd += [os.path.join(ROOT, f) for f in COMMON] + files + [os.path.join(ROOT, "rtl/test/diecomp", tb)]
    c = subprocess.run(cmd, capture_output=True, text=True)
    if c.returncode:
        return "BROKEN compile: " + c.stderr[-1500:]
    r = subprocess.run(["vvp", "-n", exe], capture_output=True, text=True)
    lines = [l for l in r.stdout.splitlines() if l.startswith(("PASS", "FAIL"))]
    return lines[-1] if r.returncode == 0 and lines else "BROKEN run: " + r.stdout[-800:] + r.stderr[-800:]


def mcp(name, i, o):
    return {"kind": "mcp_access", "name": name, "in_cycles": i, "out_cycles": o, "aw": 4, "dw": 16, "tw": 8, "macro": MAC}


def rate(name, c):
    return {"kind": "rate", "name": name, "c": c, "loop": {"id": "L1", "k": 4, "elastic": False}, "region": "u_loop",
            "icg": True}


def bank(name, c, i, o):
    return {"kind": "ilv_bank", "name": name, "c": c, "chains": c, "in_cycles": i, "out_cycles": o, "aw": 4, "dw": 16,
            "tw": 8, "macro": MAC}


def cases():
    out = []
    for i, o in ((1, 1), (1, 2), (2, 2), (1, 3), (3, 2)):
        out.append(("a in=%d out=%d" % (i, o), "PASS", "tb_dc_mcp.sv", mcp("dcw_a%d%d" % (i, o), i, o),
                    {"DC_MUT": 0, "DC_LAG": i + o - 2}, 0))
    for mut, why, i, o in ((1, "capture one edge early", 1, 2), (2, "sample one edge early", 2, 2),
                           (3, "issue interval one short", 1, 3)):
        out.append(("a MUT %s" % why, "FAIL", "tb_dc_mcp.sv", mcp("dcw_am%d" % mut, i, o),
                    {"DC_MUT": mut, "DC_LAG": i + o - 2}, 0))
    out.append(("a MUT hand-edited SDC (+1 cycle)", "FAIL", "tb_dc_mcp.sv", mcp("dcw_at", 1, 2), {"DC_MUT": 0, "DC_LAG": 1}, 1))
    z = {"DC_MUT": 0, "DC_BADREG": 0, "DC_BADCONS": 0}
    for c in (1, 2, 3, 4):
        out.append(("b rate 1/%d" % c, "PASS", "tb_dc_rate.sv", rate("dcw_r%d" % c, c), z, 0))
    out.append(("b MUT phase one short", "FAIL", "tb_dc_rate.sv", rate("dcw_rm1", 3), dict(z, DC_MUT=1), 0))
    out.append(("b MUT one loop reg ungated", "FAIL", "tb_dc_rate.sv", rate("dcw_rm2", 2), dict(z, DC_BADREG=1), 0))
    out.append(("b MUT consumer ignores rate", "FAIL", "tb_dc_rate.sv", rate("dcw_rm3", 2), dict(z, DC_BADCONS=1), 0))
    r = {"DC_P": 2, "DC_N": 5, "DC_PX": 0, "DC_MUTW": 0}
    for p, n in ((1, 4), (2, 5), (3, 3)):
        out.append(("c ring k=3 +%d N=%d" % (p, n), "PASS", "tb_dc_ring.sv", None, dict(r, DC_P=p, DC_N=n), 0))
    out.append(("c ring MUT stages != slots", "FAIL", "tb_dc_ring.sv", None, dict(r, DC_PX=1), 0))
    out.append(("c ring MUT chain id off by one", "FAIL", "tb_dc_ring.sv", None, dict(r, DC_MUTW=1), 0))
    for c, o in ((2, 2), (3, 3)):
        out.append(("c bank C=%d in=1 out=%d" % (c, o), "PASS", "tb_dc_bank.sv", bank("dcw_k%d" % c, c, 1, o),
                    {"DC_MUT": 0, "DC_C": c}, 0))
    out.append(("c bank MUT wrong bank", "FAIL", "tb_dc_bank.sv", bank("dcw_km4", 2, 1, 2), {"DC_MUT": 4, "DC_C": 2}, 0))
    out.append(("c bank MUT capture early", "FAIL", "tb_dc_bank.sv", bank("dcw_km1", 2, 1, 2), {"DC_MUT": 1, "DC_C": 2}, 0))
    return out


def refusals():
    bad = [dict(bank("x", 2, 1, 3)), dict(rate("x", 2), loop={"id": "L", "elastic": False}),
           dict(rate("x", 2), loop={"id": "L", "k": 4, "elastic": True}),
           {"kind": "ilv_ring", "name": "x", "loop": {"id": "L", "k": 3}, "stages": 2, "chains": 5, "chains_available": 2}]
    n = 0
    for s in bad:
        try:
            emit.gen(s)
        except SystemExit:
            n += 1
    return n, len(bad)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--work")
    x = a.parse_args()
    work = x.work or tempfile.mkdtemp(prefix="dcbench-")
    wrong = 0
    for label, want, tb, spec, defs, tamper in cases():
        res = run(work, tb, spec, defs, tamper)
        ok = res.startswith(want)
        wrong += not ok
        print("%-36s want %s  %s  | %s" % (label, want, "ok " if ok else "BAD", res), flush=True)
    n, m = refusals()
    print("emitter refusals %d/%d" % (n, m))
    wrong += n != m
    print("OT_DC_BENCH %s wrong=%d" % ("PASS" if not wrong else "FAIL", wrong))
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
