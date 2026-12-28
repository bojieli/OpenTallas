"""kv_boot_loader_check: the host's boot loader must accept the image lengths the KV boot dispatcher expects.

qkd_host_program_loader_target refuses an image whose word count differs from its built-in table, and the dispatcher
qkd_static_kv_boot_dispatch* has the same table.  Both depend on MU (target 1: 327 or 471 words) and AGES (target 10: 77 or
96 words).  If they differ, the loader refuses the first boot image and the die never starts.  Neither value is visible at a
die pin, so no other check sees it.  bind.py calls errors(b, out) in every bind.  It reads the sources: the host wrapper of
the hub_Wi part and, for the dispatcher, the library files the die was elaborated from.  Whether a hardened core was built
from these sources isn't checked here.
"""
import json
import re
from pathlib import Path

HOST = "physical/die_plan/qwen_kvsys/bind/kv_host_wi"
WRAPPER = f"{HOST}/wrappers_s/qkd_hr_core_prompt/qkd_hr_core_prompt.sv"
PART = "kv3_hub_Wi"
LOADER = r"qkd_host_program_loader_target(?:_rr)?"
DISPATCH = r"qkd_static_kv_boot_dispatch\w*"
NAMES = ("MU", "AGES")


def number(raw):
    """int of a Verilog constant; None if it isn't a plain one"""
    s = raw.strip().strip('"')
    m = re.fullmatch(r"(?:\d+)?'s?([bdhBDH])([0-9a-fA-F_]+)", s)
    if m:
        return int(m[2].replace("_", ""), {"b": 2, "d": 10, "h": 16}[m[1].lower()])
    return int(s) if re.fullmatch(r"-?\d+", s) else None


def params(text, module):
    """[{MU, AGES}] of every instance of `module`; a parameter that isn't set is 0, the default of both modules"""
    text = re.sub(r"//[^\n]*|/\*.*?\*/", "", text, flags=re.S)
    out = []
    for m in re.finditer(rf"(?<![\w.]){module}\s*(#\s*\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\))?\s*\w+\s*\(", text):
        if re.search(r"\bmodule\s+$", text[:m.start()]):
            continue
        out.append({n: number(v[1]) if (v := re.search(rf"\.{n}\s*\(([^()]*)\)", m[1] or "")) else 0 for n in NAMES})
    return out


def libs(b, out):
    """library files of the elaborated die: the elaborated path itself, and this tree's copy only if that path is gone"""
    p = Path(out) / "asbuilt_sources.json"
    d = json.loads(p.read_text()) if p.is_file() else {}
    for f in [*(d.get("lib") or []), *(d.get("full") or []), *(d.get("tops") or [])]:
        f = Path(f)
        m = re.search(r"/((?:rtl|physical|results)/.*)", str(f))
        here = Path(b.base) / m[1] if m else f
        for x in (f, here):
            if x.is_file():
                yield x
                break


def errors(b, out):
    if not any(t.startswith(PART) for t in (b.plan.get("partition_types") or {})):
        return []
    w = Path(b.base) / WRAPPER
    if not w.is_file():
        return [f"KV_BOOT_LOADER {WRAPPER} is missing, MU and AGES can't be compared with the dispatcher"]
    loader = params(w.read_text(), LOADER)
    if not loader:
        return [f"KV_BOOT_LOADER {WRAPPER}: no boot loader found, MU and AGES can't be compared with the dispatcher"]
    disp = [(f, q) for f in libs(b, out) for q in params(f.read_text(errors="replace"), DISPATCH)]
    if not disp:
        return ["KV_BOOT_LOADER no boot dispatcher found in the sources of the elaborated die (asbuilt_sources.json), "
                "MU and AGES can't be compared with the host's loader"]
    e = []
    for f, q in disp:
        for n in NAMES:
            for v in loader:
                if v[n] is None or q[n] is None or v[n] != q[n]:
                    e.append(f"KV_BOOT_LOADER {n}: host loader {v[n]}, boot dispatcher {q[n]} ({f.name}): the loader would refuse "
                             "the boot image and the die wouldn't start")
    return e
