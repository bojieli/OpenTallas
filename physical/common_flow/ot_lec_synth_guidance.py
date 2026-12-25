#!/usr/bin/env python3
"""TOOL-LECGUIDE 2026-11-29: synthesis-recorded LEC guidance (the SVF equivalent).  ot_lec_synth_guidance.tcl (the
SYNTH_CANONICALIZE_TCL tail) writes the flattened, register-optimised copy of the design as JSON; this turns it into
opentallas.lec_guidance.v1 records, step "synth":
  merge     {keep, merged[]}   register bits that share one surviving flop
  constant  {reg, value}       register bits tied to 0 / 1
  rename    {from, to}         a surviving flop named after a non-register wire (gate key) -> the register bit
References are register bits relative to the top ('reg:u_a.q[3]'; a 1-bit register at offset 0 is 'reg:u_a.v').
Standalone (stdlib only): it runs inside the ORFS image at synthesis time.
    python3 -I ot_lec_synth_guidance.py REGMAP.json OUT.jsonl [--top TOP]"""
import argparse
import json
import os
import re
import sys

SCHEMA = "opentallas.lec_guidance.v1"
TOOL = "physical/common_flow/ot_lec_synth_guidance.py"
MARK = "ot_lsg_reg"
END_MARK = "# ot_lsg_end records="   # last line of lec_guidance_synth.jsonl; lec.py refuses a file without it
TYPE_SFX = re.compile(r"\$[A-Za-z0-9_]*$")   # rename -wire cell type suffix: 'q[3]$_DFF_P_' -> 'q[3]'


def _clean(n):
    return n.replace("\\", "").replace(" ", "")


def _marked(attrs):
    v = (attrs or {}).get(MARK)
    if v is None:
        return False
    s = str(v).strip()
    return s not in ("", "0") and set(s) != {"0"}


def bit_names(name, net):
    """netname entry -> [(bit position, register bit name)] in the lec.py key convention"""
    bits = net["bits"]
    w, off, upto = len(bits), int(net.get("offset", 0)), int(net.get("upto", 0))
    n = _clean(name)
    if w == 1 and off == 0:
        return [(0, n)]
    return [(i, f"{n}[{off + (w - 1 - i if upto else i)}]") for i in range(w)]


def _is_ff(typ):
    """yosys flip-flop cell types: fine $_DFF_P_ / $_SDFFE_PP0P_ / $_DFFSR_PPP_ / $_FF_ ..., coarse $dff / $adffe ..."""
    return bool(re.fullmatch(r"\$_[A-Z]*FF[A-Z]*_(?:[A-Z0-9]+_)?|\$[a-z]*ff[a-z]*", typ))


def records(js, top=None):
    """-> (records, stats)"""
    mods = js.get("modules", {})
    if top and top in mods:
        m = mods[top]
    else:
        tops = [k for k, v in mods.items() if str((v.get("attributes") or {}).get("top", "0")).strip("0") != ""]
        if len(tops) != 1 and len(mods) != 1:
            raise SystemExit(f"ot_lec_synth_guidance: no unique top module in {sorted(mods)[:5]}")
        m = mods[tops[0] if len(tops) == 1 else next(iter(mods))]
    q_of = {}                                   # bit id -> surviving flop's name (after rename -wire)
    for cn, c in m.get("cells", {}).items():
        if not _is_ff(c.get("type", "")):
            continue
        for b in c.get("connections", {}).get("Q", []):
            if isinstance(b, int):
                q_of[b] = _clean(cn)
    groups, consts, stats = {}, [], dict(register_bits=0, merged=0, constant=0, renamed=0, dropped=0, kept=0)
    alias = {}                                  # bit id -> public non-register wire names on it
    for name, net in m.get("netnames", {}).items():
        if name.startswith("$") or int(net.get("hide_name", 0)):
            continue
        reg = _marked(net.get("attributes"))
        for i, bn in bit_names(name, net):
            b = net["bits"][i]
            if not reg:
                if isinstance(b, int) and b in q_of:
                    alias.setdefault(b, set()).add(bn)
                continue
            stats["register_bits"] += 1
            if b in ("0", "1"):
                consts.append((bn, int(b)))
            elif isinstance(b, int) and b in q_of:
                groups.setdefault(b, set()).add(bn)
            else:
                stats["dropped"] += 1           # removed (no load), x, or now combinational: nothing to record
    out = []
    base = dict(schema=SCHEMA, step="synth", tool=TOOL)
    for b, regs in sorted(groups.items(), key=lambda x: min(x[1])):
        flop = TYPE_SFX.sub("", q_of[b])
        if len(regs) == 1:
            r = next(iter(regs))
            if flop != r and flop in alias.get(b, ()) and flop not in groups.get(b, ()):
                out.append(dict(base, kind="rename", **{"from": "reg:" + flop, "to": "reg:" + r},
                                note="synth: flop named after an alias wire of the register"))
                stats["renamed"] += 1
            else:
                stats["kept"] += 1
            continue
        keep = flop if flop in regs else min(regs, key=lambda x: (x.count("."), len(x), x))
        merged = sorted(regs - {keep})
        out.append(dict(base, kind="merge", keep="reg:" + keep, merged=["reg:" + x for x in merged],
                        note=f"synth: opt_merge folded {len(merged)} register bit(s) into one flop"))
        stats["merged"] += len(merged)
    for bn, v in sorted(consts):
        out.append(dict(base, kind="constant", reg="reg:" + bn, value=v, note="synth: opt_dff constant register"))
        stats["constant"] += 1
    return out, stats


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("regmap")
    ap.add_argument("out")
    ap.add_argument("--top", default="")
    a = ap.parse_args(argv)
    with open(a.regmap) as f:
        js = json.load(f)
    recs, st = records(js, a.top or None)
    # complete-or-nothing: write beside, end with the marker lec.py requires, rename only when everything is on disk
    tmp = a.out + ".tmp"
    with open(tmp, "w") as f:
        for r in recs:
            f.write(json.dumps(r, sort_keys=True) + "\n")
        f.write(f"{END_MARK}{len(recs)}\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, a.out)
    print(f"{len(recs)} records ({st['merged']} merged bits, {st['constant']} constant, {st['renamed']} renamed; "
          f"{st['register_bits']} register bits) -> {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
