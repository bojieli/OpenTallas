#!/usr/bin/env python3
"""txdp_sel_check.py: the TX capture delays (TXDP) of the QC <-> KV pair link as BOUND on both dies, against the one shared
pair image.  A hard stop of the bind (exit 1), for the constant form and for the strap-selected form (OT_TXDP_SEL).

  txdp_sel_check.py --image d2d_cal_image_qc_pair.svh --qc PART.sv[:STRAPS.json[:INSTANCE]] --kv PART.sv[:STRAPS.json[:INSTANCE]]

PART.sv      the bound partition that instantiates the die's link master (qfd_d2d_static* / qkd_d2d_static*)
STRAPS.json  bind_parent_id_straps.json of that bind: instances.<INSTANCE>.strap_<leaf>_txdp_sel = {width 32, value}; needed when
             the master is built with TXDP_MAX > 0 (INSTANCE may be left out if only one instance has the strap)
--one-side   only one die is bound yet: the other is reported NOT CHECKED (exit 0 only with this option)

Refused: a port delay of 0; a selected delay above TXDP_MAX; a master with a select port but no tie, or a tie without the
port; any port that differs from the image (QC = D2D_TXDP_C, KV = D2D_TXDP_K); no or several masters in the part.
A KV master built with NTX 3 has no port 3: that byte is not compared."""
import argparse, json, re, sys
from pathlib import Path

STRAP = re.compile(r"strap_(\w+_)?txdp_sel")     # the partition port bind.py makes: strap_<leaf>_txdp_sel


class Bad(Exception):
    pass


def num(s):
    s = s.strip().replace("_", "")
    m = re.fullmatch(r"(?:\d+)?'[sS]?([hHdDbB])([0-9a-fA-F]+)", s)
    if m:
        return int(m[2], dict(h=16, d=10, b=2)[m[1].lower()])
    if re.fullmatch(r"\d+", s):
        return int(s)
    raise Bad(f"value {s!r} is not a literal")


def ports(w):
    return [(w >> (8 * p)) & 255 for p in range(4)]


def image(path):
    t, o = Path(path).read_text(), {}
    for e in "CK":
        m = re.findall(r"\bD2D_TXDP_%s\s*=\s*([^;]+);" % e, t)
        if len(m) != 1:
            raise Bad(f"{path}: {len(m)} definitions of D2D_TXDP_{e}")
        o[e] = num(m[0])
    return o


def master(path, die):
    t = re.sub(r"//[^\n]*|/\*.*?\*/", "", Path(path).read_text(), flags=re.S)
    hit = list(re.finditer(r"\b(%s_d2d_static\w*)\s*#\s*\(" % dict(QC="qfd", KV="qkd")[die], t))
    if len(hit) != 1:
        raise Bad(f"{path}: {len(hit)} link masters found, expected one")
    i, d = hit[0].end(), 1
    while d:                                   # end of the parameter list
        d += {"(": 1, ")": -1}.get(t[i], 0); i += 1
    par = dict(re.findall(r"\.(\w+)\s*\(([^()]*)\)", t[hit[0].end():i]))
    j = t.index("(", i) + 1; d, k = 1, j
    while d:
        d += {"(": 1, ")": -1}.get(t[k], 0); k += 1
    sel = re.search(r"\.txdp_sel\s*\(\s*([^()]*?)\s*\)", t[j:k])
    # the select net: the whole strap port; any other slice keeps its name and is refused
    return dict(module=hit[0][1], txdp=num(par["TXDP"]) if "TXDP" in par else 0, max=num(par.get("TXDP_MAX", "0")),
                sel=re.sub(r"\s*\[31:0\]$", "", sel[1]) if sel else None, ntx=num(par.get("NTX", "4")))


def tie(path, inst, net):
    m = json.loads(Path(path).read_text())["instances"]
    hit = [(q, n, v) for q, p in m.items() for n, v in p.items() if STRAP.fullmatch(n) and (inst is None or q == inst)]
    if len(hit) != 1:
        raise Bad(f"{path}: a delay strap is tied on {len(hit)} instances, expected one")
    q, n, v = hit[0]
    if n != net:
        raise Bad(f"{path}: the tie is on {q}.{n}, the block selects with {net}")
    if v["width"] != 32 or not 0 <= int(v["value"]) < 2 ** 32:
        raise Bad(f"{path}: {q}.{n} is not a 32-bit value: {v}")
    return int(v["value"])


def end(spec, die, want):
    part, straps, inst = (spec.split(":") + [None, None])[:3]
    m = master(part, die)
    if m["max"] > 0:
        if not 2 <= m["max"] <= 255:
            raise Bad(f"{die}: TXDP_MAX {m['max']} is outside 2..255")
        if m["sel"] is None or not straps:
            raise Bad(f"{die}: {m['module']} selects its delays (TXDP_MAX {m['max']}) but "
                      + ("txdp_sel is not connected" if m["sel"] is None else "no strap file is given"))
        if re.fullmatch(r"(\d+'[hdbHDB][0-9a-fA-F_]+|\d+)", m["sel"]):
            raise Bad(f"{die}: txdp_sel is tied to {m['sel']} inside the block; it must come from a strap of the block")
        w, how = tie(straps, inst, m["sel"]), f"strap, maximum {m['max']}"
    else:
        if m["sel"] is not None or (straps and any(STRAP.fullmatch(n) for p in json.loads(Path(straps).read_text())["instances"].values() for n in p)):
            raise Bad(f"{die}: a delay strap exists but {m['module']} is built with TXDP_MAX 0 (it would be ignored)")
        w, how = m["txdp"], "constant"
    n, err = min(4, m["ntx"]), []
    for p in range(n):
        g, s = ports(w)[p], ports(want)[p]
        if g == 0:
            err.append(f"port {p} is 0")
        elif m["max"] and g > m["max"]:
            err.append(f"port {p} is {g}, above the maximum {m['max']}")
        if g != s:
            err.append(f"port {p} is {g}, the image says {s}")
    print(f"TXDP {die} {m['module']} {how}: 32'h{w:08x} ports {ports(w)[:n]} image {ports(want)[:n]} " + ("FAIL " + "; ".join(err) if err else "OK"))
    return not err


def main(argv=None):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--image", required=True); a.add_argument("--qc"); a.add_argument("--kv"); a.add_argument("--one-side", action="store_true")
    o = a.parse_args(argv); ok = True
    try:
        im = image(o.image)
        for die, spec, k in (("QC", o.qc, "C"), ("KV", o.kv, "K")):
            if spec:
                ok &= end(spec, die, im[k])
            else:
                print(f"TXDP {die} NOT CHECKED: no bind given"); ok &= o.one_side
        if not (o.qc or o.kv):
            ok = False
    except (Bad, OSError, KeyError, ValueError) as e:
        print(f"TXDP FAIL {e}"); ok = False
    print("TXDP_SEL_CHECK", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
