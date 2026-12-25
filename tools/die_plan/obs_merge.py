#!/usr/bin/env python3
"""obs_merge.py: add the missing OBS rectangles of a reference core view to a kit core LEF (core V3/V4/V5 cuts, M4 slivers: MDRC-CORES views).

  obs_merge.py --kit-lef KIT.lef --ref-lef REF.lef --out OUT.lef [--layers V3,V4,V5,M4] [--allow-size-diff]

REF is a view that carries the OBS (MDRC-CORES lanes/evidence/MDRC-CORES/views/<macro>.lef); KIT is the kit's own view (possibly with other pin bytes,
e.g. clipped pins).  Every OBS (layer, rect) of REF on the chosen layers (default: all) that KIT's OBS lacks is appended to KIT's OBS as one
LAYER block per layer; PIN, SIZE and all else stay byte-identical.  Refuses (exit 2) when the MACRO name or SIZE differ (unless --allow-size-diff), or
when KIT has no OBS section to extend and REF's layers are not appended as a new OBS (it then adds one).  Exit 0 = written (prints OBS_MERGE added N
rects on <layers>), 1 = nothing to add (KIT already has them; OUT is a byte copy), 2 = refused."""
import argparse
import re
import shutil
import sys
from pathlib import Path


def macro_of(text):
    m = re.search(r"^MACRO\s+(\S+)", text, re.M)
    s = re.search(r"^\s*SIZE\s+([\d.]+)\s+BY\s+([\d.]+)\s*;", text, re.M)
    return (m[1] if m else None), ((float(s[1]), float(s[2])) if s else None)


def obs_span(text):
    """-> (start, end) char offsets of the macro-level OBS body (after 'OBS' line, up to its closing '  END' line) or None"""
    m = re.search(r"^  OBS\s*\n", text, re.M)
    if not m:
        return None
    e = re.search(r"^  END\s*\n", text[m.end():], re.M)
    return (m.end(), m.end() + e.start()) if e else None


def obs_rects(body):
    out, layer = {}, None
    for ln in body.splitlines():
        s = ln.strip()
        lm = re.match(r"LAYER\s+(\S+)\s*;", s)
        if lm:
            layer = lm[1]
            continue
        r = re.match(r"RECT\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s*;", s)
        if r and layer:
            out.setdefault(layer, []).append(tuple(float(r[i]) for i in range(1, 5)))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kit-lef", required=True); ap.add_argument("--ref-lef", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--layers"); ap.add_argument("--allow-size-diff", action="store_true")
    a = ap.parse_args(argv)
    kt, rt = Path(a.kit_lef).read_text(), Path(a.ref_lef).read_text()
    (km, ks), (rm, rs) = macro_of(kt), macro_of(rt)
    if km != rm or (ks != rs and not a.allow_size_diff):
        print("OBS_MERGE REFUSED macro/size differ: kit %s %s, ref %s %s" % (km, ks, rm, rs))
        return 2
    rspan = obs_span(rt)
    if not rspan:
        print("OBS_MERGE REFUSED the reference view has no OBS")
        return 2
    ref = obs_rects(rt[rspan[0]:rspan[1]])
    want = set(a.layers.split(",")) if a.layers else set(ref)
    kspan = obs_span(kt)
    have = obs_rects(kt[kspan[0]:kspan[1]]) if kspan else {}
    add = {}
    for L, rs_ in ref.items():
        if L not in want:
            continue
        seen = {tuple(round(v, 4) for v in r) for r in have.get(L, [])}
        miss = [r for r in rs_ if tuple(round(v, 4) for v in r) not in seen]
        if miss:
            add[L] = miss
    n = sum(len(v) for v in add.values())
    if not n:
        shutil.copyfile(a.kit_lef, a.out)
        print("OBS_MERGE nothing to add (kit already has the reference OBS on %s)" % ",".join(sorted(want)))
        return 1
    block = "".join("    LAYER %s ;\n" % L + "".join("      RECT %s ;\n" % " ".join(("%.4f" % v).rstrip("0").rstrip(".") for v in r) for r in rs_) for L, rs_ in add.items())
    if kspan:
        out = kt[:kspan[1]] + block + kt[kspan[1]:]
    else:
        end = re.search(r"^END\s+%s\s*$" % re.escape(km), kt, re.M)
        out = kt[:end.start()] + "  OBS\n" + block + "  END\n" + kt[end.start():]
    Path(a.out).write_text(out)
    print("OBS_MERGE added %d rects on %s" % (n, ",".join("%s:%d" % (L, len(v)) for L, v in sorted(add.items()))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
