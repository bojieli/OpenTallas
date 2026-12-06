from pathlib import Path
import os
import re

lane = Path(__file__).resolve().parent
old = lane.parents[1] / "CODEX2-QCSEAM"
measure = old / "integrate/reset125/measure"
inputs = old.parent / "PARENT-HOLD/qc"
prefixes = {str(measure): "model", str(inputs): "library"}

def pin(source):
    path = Path(source)
    for root, name in prefixes.items():
        if path.is_relative_to(root):
            destination = lane / name / path.relative_to(root)
            break
    else:
        raise ValueError(source)
    if not destination.exists():
        destination.parent.mkdir(parents=True, exist_ok=True)
        os.link(path.resolve(strict=True), destination)
    return str(destination)

def replace(match):
    return pin(match.group())

for corner in ("TT", "FF"):
    original = (measure / f"sta_ilm_{corner}.tcl").read_text()
    init, _, follow = original.partition("set fh [open ")
    if not follow:
        raise ValueError("Missing STA readout boundary")
    for root in prefixes:
        init = re.sub(re.escape(root) + r"[^\s{}\[\]]+", replace, init)
    for name in ("seams.tcl", "bits.tsv"):
        pin(str(measure / f"sta_ilm_{corner}_{name}"))
    clock_v = Path("clock/fullrefine/ctree.v")
    init = init.replace(str(old / clock_v), str(lane / "inherited" / clock_v))
    inventory = lane / "model" / f"sta_ilm_{corner}_seams.tcl"
    bit_table = lane / "model" / f"sta_ilm_{corner}_bits.tsv"
    # Readout is regenerated below in the job. The input bit table remains immutable.
    body = follow.split("\n", 1)[1]
    body = body.replace(str(measure) + f"/sta_ilm_{corner}_seams.tcl", str(inventory))
    body = body.replace(str(measure / bit_table.name), str(lane / corner / "bits.tsv"))
    out = lane / corner
    out.mkdir(exist_ok=True)
    (out / "init.tcl").write_text(init + f"source {{{inventory}}}\n")
    witness = (
        f"\nsource {{{lane / 'cppr.tcl'}}}\n"
        f"qc_clock_witnesses {{{out / 'bits.tsv'}}} {corner} {{{out / 'cppr.tsv'}}}\n"
    )
    (out / "replay.tcl").write_text(
        init + f"set fh [open {{{out / 'groups.txt'}}} w]\n" + body + witness
    )

for relative in ("integrate/reset125/proof.json", "integrate/reset125/spec.json",
                 "integrate/reset125/targets.json", "clock/fullrefine/ctree.v",
                 "clock/fullrefine/ctree.spef", "clock/refined_electrical/drv.json",
                 "skew/readout/winner.tcl"):
    dest = lane / "inherited" / relative
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists():
        os.link((old / relative).resolve(strict=True), dest)
