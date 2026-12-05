"""Run the Qwen user-0 pair link at the compiled master-to-master phase."""
import argparse
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
RESULTS = ROOT / "results/rtl"
NEW = RESULTS / "kv_pair_cobind_d2_1205"
OLD = RESULTS / "kv_img_mu833_1203_onet"
DCAL = ROOT / "physical/die_plan/qwen_kvsys/dcal_rom"
OLD_PROFILE = DCAL / "profiles/cal_pair_onet_1203"
ROM_NAME = "kv_dcal_r0_c0.viamap.hex"


def build(out, depths):
    split = ROOT / "rtl/qwen_sys/split_20261014"
    d2d = ROOT / "rtl/qwen_sys/d2d_static_20261015"
    macros = ROOT / "physical/asap7_memory_macros_v2"
    sources = [HERE / "tb_pair_slot_link.sv", d2d / "ot_qwen_d2d_static.sv",
               d2d / "ot_qwen_d2d_cal_seq.sv", d2d / "ot_qwen_d2d_cal_seq_rom64_core.sv",
               DCAL / "bind/position2144b19/qkd_d2d_cal_seq_bc4_rom64.sv",
               *(split / (n + ".sv") for n in ("ot_qwen_crc_parallel",
                 "ot_qwen_static_slot_link", "ot_qkvd_d2d_llr")),
               *(macros / n / (n + ".v") for n in
                 ("ot_sram_1r1w_64x512_m1_r2c2", "ot_rom_64x32_m2"))]
    dest = out / f"obj_{depths[0]:x}_{depths[1]:x}"
    subprocess.run(["verilator", "--binary", "--timing", "-j", "4", "-Wno-fatal",
                    "-DOT_MEM_NO_INIT", "--top-module", "tb_pair_slot_link", "--Mdir", dest,
                    f"-I{out}", f"-GCTXD={depths[0]}", f"-GKTXD={depths[1]}", *sources], check=True)
    return dest / "Vtb_pair_slot_link"


def read_starts(lines):
    starts = {"SCS": [], "KCS": []}
    for line in lines:
        fields = line.split()
        if len(fields) >= 3 and fields[1] in starts:
            starts[fields[1]].append((int(fields[0]), int(fields[-1])))
    return starts


def compare_control_trace(actual_path, reference):
    actual = read_starts(actual_path.read_text().splitlines())
    with gzip.open(reference, "rt") as f:
        control = read_starts(f)
    shifts = {}
    for side, launches in actual.items():
        if len(launches) != 361 or len(control[side]) != 362:
            raise ValueError(f"{side}: incomplete two-frame replay")
        # The prior trace extends into the first start of the following frame.
        matched = zip(launches, control[side][:-1], strict=True)
        shifts_and_layers = {(edge - ctrl, layer == ctrl_layer)
                             for (edge, layer), (ctrl, ctrl_layer) in matched}
        if len(shifts_and_layers) != 1 or not next(iter(shifts_and_layers))[1]:
            raise ValueError(f"{side}: live starts differ from {reference}")
        shifts[side] = shifts_and_layers.pop()[0]
    return dict(starts_per_die=361, trace=str(reference.relative_to(ROOT)),
                live_minus_trace_edges=shifts)


def run(out):
    for prefix, record in (("old", OLD), ("new", NEW)):
        (out / f"{prefix}_pair.svh").write_bytes((record / "d2d_cal_image.svh").read_bytes())
    bound_compute = ROOT / "rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh"
    if bound_compute.read_bytes() != (out / "new_pair.svh").read_bytes():
        raise ValueError("candidate compute include differs from the bound file")
    binaries = {}
    rows = []
    # The December 5 old-KV control kept the new target11, reverting just
    # the tile ROM. Also exercise a full old KV side, with its own TXDP.
    cases = [
        ("matched", 0, NEW, NEW / "kv_profile", 11),
        ("old_compute", 1, NEW, NEW / "kv_profile", 11),
        ("old_kv_profile", 0, NEW, OLD_PROFILE, 11),
        ("wrong_compute_period", 2, NEW, NEW / "kv_profile", 11),
        ("record_1203", 1, OLD, OLD_PROFILE, 11),
        ("old_kv_entire", 0, OLD, OLD_PROFILE, 11),
        ("record_1203_shared_epoch", 1, OLD, OLD_PROFILE, 0)]
    for name, select, record, profile, delay in cases:
        calendar = json.loads((record / "link/pair_calendar.json").read_text())
        assert calendar["phy_compiled"] == 7 and calendar["txl"] == 6 and calendar["ofs"] == -8
        depths = tuple(int.from_bytes(bytes(calendar["txd"][s]), "little") for s in "CK")
        if depths not in binaries:
            binaries[depths] = build(out, depths)
        d = out / name
        d.mkdir(exist_ok=True)
        media = profile / ROM_NAME
        (d / "profile.viamap.hex").write_bytes(media.read_bytes())
        # Two F=5 frames, each token plays the token segment and 35 layer
        # segments. Check absolute frame totals as well as every payload.
        counts = Counter()
        for msg in calendar["messages"]:
            counts[msg["src"]] += {2: 1, 1: 10, 0: 350}[msg["seg"]]
        target = record / "target11.hex"
        args = [binaries[depths], f"+SEL={select}", f"+EP_DELAY={delay}", f"+OT_ROM_DIR={d}",
                f"+T11={target}", f"+STARTS={d / 'starts.log'}", "+END=2939700", f"+EC={counts['C']}", f"+EK={counts['K']}"]
        res = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
        (d / "run.log").write_text(res.stdout + res.stderr)
        print(name, res.stdout, res.stderr, flush=True)
        res.check_returncode()
        verdict, = [x for x in res.stdout.splitlines() if x.startswith("LINK_")]
        expected = "LINK_PASS" if name in ("matched", "record_1203") else "LINK_FAULT"
        if not verdict.startswith(expected):
            raise RuntimeError(f"{name}: {verdict}")
        if expected == "LINK_FAULT" and not re.search(r"(compute|kv)=0[48]", verdict):
            raise RuntimeError(f"{name}: expected a missing or unexpected frame: {verdict}")
        comparison = None
        if expected == "LINK_PASS":
            reference = (NEW / "cosim/pos/rec.log.gz" if select == 0 else
                         RESULTS / "kv_period_1203/cosim_after/logs/rec.log.gz")
            comparison = compare_control_trace(d / "starts.log", reference)
        rows.append(dict(case=name, epoch_delay=delay, compute_select=select,
                         kv_target=str(target.relative_to(ROOT)), kv_profile=str(media.relative_to(ROOT)),
                         kv_profile_sha256=hashlib.sha256(media.read_bytes()).hexdigest(),
                         control_trace=comparison, measurement=verdict))
        (out / "measurements.json").write_text(json.dumps(rows,indent=2)+"\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    dest = parser.parse_args().out.resolve()
    dest.mkdir(parents=True,exist_ok=True)
    run(dest)
