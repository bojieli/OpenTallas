#!/usr/bin/env python3
"""dly_trim_kit.py -- gen_phys entry of kit_dly_trim.py (delay lines built with their read bits only); off unless asked for.

On for a type by the plan (partition_types[t].dly_trim: true or {"min_d": n}) or by the environment (OT_DLY_TRIM_TYPES: comma-separated
type names; for a kit whose plan row must stay as its bind saw it).  An environment name that is no type of the plan is an error.
plan_kit works on copies of the bound sources in a scratch folder, so kit_dly_ram plans its rings on the narrow lines; apply_kit then
puts the same text into the kit's staged copy, which must still be the text that was planned.  The bound files are never written.

A narrowed line has NEW bit numbers (kept bits 128..255 become 0..127).  Register places are given by name, so one rule holds for every key of
partition_types[t].relay_sites, dly_latch_sites and OT_RELAY_SITES_FILE: the bit number is the one of the BOUND SOURCE.  kit_istations translates the keys
(rename_keys) and writes the tag of the lines it translated for; gen_phys stops when that tag is not the one of the lines it narrows (check_sites).
"""
import hashlib
import json
import os
import re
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


def trimmed(planned):
    """the narrowed lines of a plan_kit result"""
    return [x for _src, _new, r in planned.values() for x in r["trimmed"]]


def lines_of(raw, tn, bound, others=(), environ=None):
    """the lines gen_phys will narrow in this bound text ([] = off)"""
    c = cfg_of(raw["partition_types"][tn], tn, raw["partition_types"], environ)
    return T.trim(bound, others, c)[1]["trimmed"] if c else []


def tag(lines):
    return hashlib.sha256(json.dumps(sorted([x["inst"], x["bits"]] for x in lines)).encode()).hexdigest()[:16]


def _pat(lines):
    """an instance of a narrowed line or of one of its pieces (kit_dly_lockup / kit_dly_ap / kit_dly_ram: u_fl_X, X_ramld, X_sgN, X_i, X_o, X_pl) + the rest"""
    names = "|".join(sorted((re.escape(x["inst"][2:]) for x in lines if x["inst"].startswith("u_")), key=len, reverse=True))
    return re.compile(r"((?:.*[./])?u_(?:fl_)?(%s)(?:_ramld)?(?:_sg\d+|_i|_o|_pl)?)(?:([./])(.*))?" % names) if names else None


REG = re.compile(r"(r\[\d+\]|q)\[(\d+)\](\$_\w+_)?")


def rename(key, lines, pat=None):
    """a register or latch name in the bound source's bit numbers -> the kit's name; a name that cannot be translated is an error"""
    p = pat or _pat(lines)
    m = p.fullmatch(key) if p else None
    if not m or m.group(3) is None:             # another line, or the whole instance
        return key
    x = next(x for x in lines if x["inst"][2:] == m.group(2))
    r = REG.fullmatch(m.group(4))
    if not r:
        raise T.TrimError(f"dly_trim: {key}: names {x['inst']}, a line with new bit numbers, in a form that cannot be translated")
    if int(r.group(2)) not in x["bits"]:
        raise T.TrimError(f"dly_trim: {key}: bit {r.group(2)} of {x['inst']} has no reader and no register")
    b = "" if x["n"] == 1 and r.group(1) == "q" else f"[{x['bits'].index(int(r.group(2)))}]"      # a one-bit q has no index in the netlist
    return m.group(1) + m.group(3) + r.group(1) + b + (r.group(3) or "")


def rename_keys(sites, lines):
    """{key: site} -> (the same with the kit's names, {old key: new key})"""
    p = _pat(lines)
    out, ren = {}, {}
    for k, v in sites.items():
        new = rename(k, lines, p) if p else k
        if new != k or (p and (m := p.fullmatch(k)) and m.group(3)):
            ren[k] = new
        if new in out:
            raise T.TrimError(f"dly_trim: two register places for {new}")
        out[new] = v
    return out, ren


def latch_row(t, lines):
    """partition_types[t] with the names of dly_latch_sites translated the same way (the row itself when there is nothing to do)"""
    p = _pat(lines)
    if p is None or not t.get("dly_latch_sites"):
        return t
    return dict(t, dly_latch_sites=[dict(e, **{k: rename(e[k], lines, p) for k in ("latch", "launch", "capture")}) for e in t["dly_latch_sites"]])


TAG = "# DLY-TRIM places translated for lines "


def check_sites(tcl, planned):
    """istations.tcl was written for the same narrowed lines (or names none of them)"""
    lines = trimmed(planned)
    have = set(re.findall(r"(?m)^%s(\w+)" % re.escape(TAG), tcl))
    p = _pat(lines)
    named = [] if p is None else [k for k in re.findall(r"[^\s{}*]+", tcl) if (m := p.fullmatch(k)) and m.group(3)]
    want = {tag(lines)} if lines else set()
    if have - want or (named and not have):
        raise T.TrimError(f"dly_trim: istations.tcl was written for other delay lines than this kit narrows (first name {named[0] if named else '-'}): "
                          "run the kit-rtl step again with the same option")


def write_record(kd, c, rec):
    (Path(kd) / "dly_trim.json").write_text(json.dumps(dict(cfg=c, files=rec), indent=1) + "\n")
    return {n: {k: r[k] for k in ("lines", "stage_bits_before", "stage_bits_after")} for n, r in rec.items()}
