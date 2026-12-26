#!/usr/bin/env python3
"""dly_trim_kit.py -- gen_phys entry of kit_dly_trim.py (delay lines built with their read bits only); off unless asked for.

On for a type by the plan (partition_types[t].dly_trim: true or {"min_d": n}) or by the environment (OT_DLY_TRIM_TYPES: comma-separated
type names; for a kit whose plan row must stay as its bind saw it).  An environment name that is no type of the plan is an error.
plan_kit works on copies of the bound sources in a scratch folder, so kit_dly_ram plans its rings on the narrow lines; apply_kit then
puts the same text into the kit's staged copy, which must still be the text that was planned.  The bound files are never written.
"""
import json
import os
from pathlib import Path

import kit_dly_trim as T

ENV = "OT_DLY_TRIM_TYPES"


def cfg_of(t, tn, types=(), environ=None):
    """settings of type tn, or None (off)"""
    env = [x.strip() for x in ((environ if environ is not None else os.environ).get(ENV) or "").split(",") if x.strip()]
    bad = [x for x in env if types and x not in types]
    if bad:
        raise T.TrimError(f"{ENV}: no such type: {', '.join(bad)}")
    c = T.cfg_of(t)
    c = c if c else (dict(T.DEFAULTS) if tn in env else None)
    if c and (type(c["min_d"]) is not int or c["min_d"] < 2):
        raise T.TrimError("dly_trim: min_d is a whole number of at least 2")
    return c


def plan_kit(rtl_files, c, scratch):
    """-> (source list for kit_dly_ram, {bound file name: (old text, new text, record)}).  Without c: the list as given and {}."""
    files = [Path(f) for f in rtl_files]
    if not c:
        return list(rtl_files), {}
    text = {f: f.read_text(errors="replace") for f in files if f.suffix in (".sv", ".v", ".svh", ".vh") and f.is_file()}
    out, planned = [], {}
    for f in files:
        if f.name.endswith("_bound.sv") and f in text:
            src = f.read_text()
            new, rec = T.trim(src, [x for g, x in text.items() if g != f], c)
            planned[f.name] = (src, new, rec)
            if new != src:
                Path(scratch).mkdir(parents=True, exist_ok=True)
                f = Path(scratch) / f.name
                f.write_text(new)
        out.append(f)
    return out, planned


def apply_kit(rtl_dir, planned):
    """write the planned text into the staged bound files -> {file: record}"""
    rec = {}
    for name, (src, new, r) in planned.items():
        f = Path(rtl_dir) / name
        if f.read_text() != src:
            raise T.TrimError(f"kit_dly_trim: staged {name} differs from the planned source")
        if new != src:
            tmp = f.with_name(f.name + ".trim_tmp")
            tmp.write_text(new)
            tmp.replace(f)
        rec[name] = r
    return rec


def write_record(kd, c, rec):
    (Path(kd) / "dly_trim.json").write_text(json.dumps(dict(cfg=c, files=rec), indent=1) + "\n")
    return {n: {k: r[k] for k in ("lines", "stage_bits_before", "stage_bits_after")} for n, r in rec.items()}
