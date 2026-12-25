"""Install the opt-in exact site and tap checks for existing DLY lockup latches."""
from pathlib import Path
import re
import shutil


FLOP = re.compile(r"^(.*_sg[0-9]+)\.(?:q|r\\?\[0\\?\])(\$_DFF_P_)$")


def neutral_flop(name):
    """DLY-SITE-SPELL: a D1 dly_keep flop is `.q$_DFF_P_` or `.r[0]$_DFF_P_` depending on the synthesis image, and the plan
    is written before synthesis.  The table carries the spelling-neutral `.q` key; dly_latch_sites.tcl resolve() maps it to the
    spelling the netlist has (exact match first, loud on two different instances)."""
    m = FLOP.match(name)
    return f"{m[1]}.q{m[2]}" if m else name


def install(kd, row, type_name, spread, lockup):
    records = row["dly_latch_sites"]
    if not records or not (spread and lockup):
        raise ValueError(f"type {type_name}: dly_latch_sites needs a nonempty DLY spread and lockup")
    width, height = row["outline_um"]
    seen = set()
    lines = []
    for entry in records:
        fields = [entry[k] for k in ("latch", "master", "launch", "capture", "launch_tap", "capture_tap")]
        latch = fields[0]
        if not all(isinstance(v, str) and re.fullmatch(r"[^\s]+", v) for v in fields):
            raise ValueError(f"type {type_name}: invalid DLY latch branch identity {fields!r}")
        if not latch.startswith("u_bound.u_fl_") or latch in seen:
            raise ValueError(f"type {type_name}: invalid or duplicate DLY latch {latch!r}")
        x, y = entry["origin_um"]
        if not (0 <= x < width and 0 <= y < height
                and abs(x * 1000 - round(x * 1000)) < 1e-6 and abs(y * 1000 - round(y * 1000)) < 1e-6):
            raise ValueError(f"type {type_name}: DLY latch {latch!r} outside outline or off the database grid")
        seen.add(latch)
        fields = [fields[0], fields[1], neutral_flop(fields[2]), neutral_flop(fields[3]), *fields[4:]]
        lines.append("\t".join([*fields, f"{x:.3f}", f"{y:.3f}"]))

    phase = kd / "pre_cts.tcl"
    marker = "source /work/clock_taps.tcl\n"
    prior = phase.read_text()
    if prior.count(marker) != 1:
        raise ValueError(f"type {type_name}: missing unique clock tap phase hook for DLY latch sites")
    shutil.copyfile(Path(__file__).with_suffix(".tcl"), kd / "dly_latch_sites.tcl")
    (kd / "dly_latch_sites.tsv").write_text("\n".join(lines) + "\n")
    commands = "source /work/dly_latch_sites.tcl\not_dly_site::run {} /work/dly_latch_sites.tsv\n"
    phase.write_text(prior.replace(marker, marker + commands.format("phase"), 1))
    release = kd / "face_flops_release.tcl"
    text = release.read_text()
    # DLY-SEAT-CHECK: judge every seat BEFORE the spread (it burns the place runtime); without a spread hook, just ahead of the seating
    check = "source /work/dly_latch_sites.tcl\not_dly_site::validate /work/dly_latch_sites.tsv\n"
    spread = "source /work/dly_spread.tcl\n"
    if spread in text:
        text = text.replace(spread, check + spread, 1)
    else:
        text += ("" if text.endswith("\n") or not text else "\n") + check
    release.write_text(text + commands.format("place"))
