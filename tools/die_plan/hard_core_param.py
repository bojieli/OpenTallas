"""GENBUG (FABLE-PD-QCC-0740): a plan hard-core row with param_wrap {base, params} names ONE paramod of the bound module.
The QC S4PQ bind passed with 0 errors while the plan rows said SKEW_N 6 / SKEW_S 7/8 and the bound RTL instances held 8/9 and
8/10; only the kit-rtl step (param_wrap.wrap_bound) looked, one type at a time.  This check reads the BOUND RTL text of the type
(the emitted <module>.sv, after every parameter regeneration of the bind) and compares each planned hard-core row that carries
param_wrap with the instance `<base> #(.P(v), ...) <inst> (` the row's physical_inst names: base module and every planned
parameter value must be equal.  Binder.cmd_bind adds HARD_CORE_PARAM_WRAP errors (the bind fails); the CLI is the report mode:
  python3 tools/die_plan/hard_core_param.py PLAN.json BINDDIR [MANIFEST.json]   (every mismatch, exit 1 if any)"""
import json
import re
import sys
from pathlib import Path

_PARAM = re.compile(r"\.(\w+)\s*\(\s*([^()]*?)\s*\)")


def _int(v):
    try:
        return int(str(v).replace("_", ""), 0)
    except ValueError:
        return None


def check_bound_text(tn, text, hard_cores):
    """-> [str]: one line per planned param_wrap row whose bound instance differs (missing instance, base module, a parameter)."""
    out = []
    for hc in hard_cores or []:
        pw = hc.get("param_wrap")
        if not pw:
            continue
        inst = (hc.get("physical_inst") or "").removeprefix("u_bound.")
        where = f"type {tn} row {hc.get('inst')}"
        if not inst or "." in inst:
            out.append(f"{where}: physical_inst must be u_bound.<local> (got {hc.get('physical_inst')})")
            continue
        pat = re.compile(r"^([ \t]+)(\w+)[ \t]+(#\([^\n]*?\))[ \t]+" + re.escape(inst) + r"[ \t]*\(", re.M)
        hits = list(pat.finditer(text))
        if len(hits) != 1:
            out.append(f"{where}: expected one bound instance {inst}, found {len(hits)}")
            continue
        h = hits[0]
        if h.group(2) != pw["base"]:
            out.append(f"{where} ({inst}): bound module {h.group(2)}, plan param_wrap base {pw['base']}")
            continue
        have = {k: v for k, v in _PARAM.findall(h.group(3))}
        for k, v in pw["params"].items():
            got = have.get(k)
            if got is None or _int(got) != int(v):
                out.append(f"{where} ({inst}): parameter {k} bound {got}, plan param_wrap {v}")
    return out


_NAME = re.compile(r"^sta_region_nb0_h(\d+)_n(\d+)_s(\d+)_bt(\d+)$")
_NAME_KEYS = ("HI_PAD", "SKEW_N", "SKEW_S", "BT_LAT")


def check_names(tn, hard_cores):
    """-> [str]: a station-region master name carries its parameters (sta_region_nb0_h<HI_PAD>_n<SKEW_N>_s<SKEW_S>_bt<BT_LAT>);
    the plan row's param_wrap must say the same, else the row names one netlist and builds another (bt2 vs bt3 case, 12-23)."""
    out = []
    for hc in hard_cores or []:
        pw = hc.get("param_wrap")
        if not pw:
            continue
        for fld in ("module", "physical_master"):
            m = _NAME.match(str(hc.get(fld) or ""))
            if not m:
                continue
            for k, v in zip(_NAME_KEYS, m.groups()):
                got = _int(pw["params"].get(k))
                if got != int(v):
                    out.append(f"type {tn} row {hc.get('inst')}: {fld} {hc[fld]} says {k} {v}, plan param_wrap {k} {pw['params'].get(k)}")
    return out


def check_counted_text(tn, hard_cores, text):
    """-> [str]: every param_wrap row's physical_master must be instantiated as <master> <...inst> in the counted netlist text
    (the signed 6_final.v of the unit); a row whose master the counted netlist does not hold would be re-built, not reused."""
    out = []
    for hc in hard_cores or []:
        if not hc.get("param_wrap"):
            continue
        master = hc.get("physical_master") or hc.get("module") or ""
        inst = (hc.get("physical_inst") or "").removeprefix("u_bound.")
        if not master or not inst:
            out.append(f"type {tn} row {hc.get('inst')}: no physical_master/physical_inst to compare")
            continue
        if not re.search(r"(?m)^\s*" + re.escape(master) + r"\s+\\?\S*" + re.escape(inst) + r"(?=[\s(])", text):
            other = sorted(set(re.findall(r"(?m)^\s*(\w+)\s+\\?\S*" + re.escape(inst) + r"(?=[\s(])", text)))
            out.append(f"type {tn} row {hc.get('inst')}: counted netlist has no {master} instance {inst}; it holds {other or 'none'}")
    return out


def main(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    if "--counted" in argv:
        # report mode against signed netlists:  hard_core_param.py PLAN.json --counted TYPE=6_final.v [TYPE=6_final.v ...]
        i = argv.index("--counted")
        plan = json.load(open(argv[0]))
        rows = []
        for spec in argv[i + 1:]:
            tn, _, f = spec.partition("=")
            rows += check_counted_text(tn, plan["partition_types"][tn].get("hard_cores"), Path(f).read_text(errors="replace"))
        for r in rows:
            print("HARD_CORE_COUNTED", r)
        return 1 if rows else 0
    if len(argv) not in (2, 3):
        sys.exit(__doc__)
    plan = json.load(open(argv[0]))
    rtl = Path(argv[1])
    rtl = rtl / "rtl" if (rtl / "rtl").is_dir() else rtl
    rows, types, missing = [], 0, []
    for tn, t in plan["partition_types"].items():
        if not any(h.get("param_wrap") for h in t.get("hard_cores", []) or []):
            continue
        f = rtl / f"{t['module']}.sv"
        types += 1
        if not f.is_file():
            missing.append(tn)
            continue
        rows += check_bound_text(tn, f.read_text(errors="replace"), t.get("hard_cores"))
        rows += check_names(tn, t.get("hard_cores"))
    for r in rows:
        print("HARD_CORE_PARAM_WRAP", r)
    for tn in missing:
        print("HARD_CORE_PARAM_NORTL", tn)
    print("HARD_CORE_PARAM_SUM", argv[0], "types_with_param_wrap", types, "no_bound_rtl", len(missing), "mismatches", len(rows))
    return 1 if rows else 0


if __name__ == "__main__":
    sys.exit(main())
