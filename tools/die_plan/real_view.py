#!/usr/bin/env python3
"""Real die view of a partition master from its routed block database (HEAD-REALVIEWS 2026-12-06).

Input: RAW = `write_abstract_lef -bloat_factor 0` of the block's signed 6_final.odb; DIE = the master the die database
uses (die_trial plan abstract); PG = {"VDD": [[x0,y0,x1,y1] nm], "VSS": [...]} M7 special wires of the same database.
Output: a LEF with the die master's MACRO name, CLASS / ORIGIN / SIZE / SYMMETRY and pin names / DIRECTION / USE;
signal PORTs and OBS = the real block metal; supply PORTs = PG exactly.  Pins of the database that the die master lacks
become OBS.  A die pin the database lacks is NOT invented: it is left out and listed.  OBS metal over one signal pin on
its layer moves into that PORT (abstract_pin_stub step 1 only: no pocket fill, no via shadow, nothing that is not metal).

  real_view.py compose RAW DIE PG.json MASTER OUT.lef REPORT.json
  real_view.py gate ABSTRACT.lef REAL.lef    (fail closed: exit 1 unless every abstract supply rect lies on same-net
                                              supply metal of the block's real exported LEF, at the same x on M5 / M7)
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    import abstract_pin_stub as APS                                       # flat copy next to this file
except ImportError:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "hier_contract"))
    import abstract_pin_stub as APS

NM = 1000
STUB_MAX_W_NM = 160          # widest shape that can be a pin's own route stub (lep0N_w clk_t37: 1984 nm area shape)
_NUM = re.compile(r"-?\d+(?:\.\d+)?")


def nm(v):
    return int(round(float(v) * NM))


def um(v):
    return ("%.3f" % (v / NM)).rstrip("0").rstrip(".")


def read_lef(path, obs_sink):
    """-> (head lines of MACRO before the first PIN, {pin: dict(dir, use, rects=[(layer, nm...)])}, order, macro name).
    OBS lines are streamed to obs_sink(layer, rect_nm, raw_line); raw_line None = a LAYER statement."""
    head, pins, order, name = [], {}, [], None
    state, pin, layer = "pre", None, None
    with open(path) as fh:
        for line in fh:
            s = line.split()
            if not s:
                continue
            k = s[0]
            if state == "obs":
                if k == "RECT":
                    if s[1] == "MASK":
                        raise ValueError("masked RECT in OBS: not handled")
                    obs_sink(layer, (nm(s[1]), nm(s[2]), nm(s[3]), nm(s[4])), line)
                elif k == "LAYER":
                    layer = s[1]
                elif k == "END":
                    state = "post"
                else:
                    raise ValueError(f"OBS statement not handled: {line.strip()[:80]}")
            elif k == "MACRO" and name is None:
                name, state = s[1], "head"
            elif k == "PIN" and state in ("head", "pins"):
                pin, state = s[1], "pin"
                pins[pin] = dict(dir=None, use="SIGNAL", rects=[])
                order.append(pin)
            elif state == "pin":
                if k == "DIRECTION":
                    pins[pin]["dir"] = " ".join(s[1:-1])
                elif k == "USE":
                    pins[pin]["use"] = s[1]
                elif k == "LAYER":
                    layer = s[1]
                elif k == "RECT":
                    pins[pin]["rects"].append((layer, nm(s[1]), nm(s[2]), nm(s[3]), nm(s[4])))
                elif k == "POLYGON":
                    raise ValueError(f"pin {pin}: POLYGON not handled")
                elif k == "END" and len(s) > 1 and s[1] == pin:
                    state = "pins"
            elif k == "OBS" and state in ("head", "pins"):
                state = "obs"
            elif state == "head":
                head.append(line.rstrip("\n"))
    return head, pins, order, name


def is_supply(p):
    return p["use"] in ("POWER", "GROUND")


def overlaps(a, b):
    """closed rectangles on one layer touch or overlap"""
    return a[0] <= b[2] and b[0] <= a[2] and a[1] <= b[3] and b[1] <= a[3]


def hits(sig, supply):
    """[(pin, net)] signal rects (layer, x0..) touching a supply rect (layer, x0..)"""
    by = {}
    for net, rects in supply.items():
        for r in rects:
            by.setdefault(r[0], []).append((r[1:], net))
    out = []
    for pin, rects in sig.items():
        for r in rects:
            for q, net in by.get(r[0], ()):
                if overlaps(r[1:], q):
                    out.append((pin, net))
    return sorted(set(out))


def compose(raw, die, pg, master, out):
    """write the view; -> report dict"""
    obs_other, obs_pin = [], {}                  # raw OBS: text lines; layers that can carry pins are held as rects
    _, dpins, dorder, dname = read_lef(die, lambda *a: None)
    dhead = []
    with open(die) as fh:                        # die master header: CLASS / ORIGIN / SIZE / SYMMETRY ...
        seen = False
        for line in fh:
            s = line.split()
            if not s:
                continue
            if s[0] == "MACRO":
                seen = True
            elif s[0] in ("PIN", "OBS"):
                break
            elif seen:
                dhead.append("  " + line.strip())
    if dname != master:
        raise ValueError(f"die LEF macro {dname} != {master}")
    sig_layers = {r[0] for p in dpins.values() if not is_supply(p) for r in p["rects"]}
    raw_layers = []

    def sink(layer, r, line):
        if layer not in raw_layers:
            raw_layers.append(layer)
        if layer.startswith("M"):
            obs_pin.setdefault(layer, []).append(r)
        else:
            obs_other.append((layer, r))
    rhead, rpins, _, rname = read_lef(raw, sink)

    def size(lines):
        m = next(re.search(r"SIZE\s+(\S+)\s+BY\s+(\S+)", x) for x in lines if "SIZE" in x)
        return nm(m[1]), nm(m[2])
    outline_equal = size(dhead) == size(rhead)
    dsig = {n: p for n, p in dpins.items() if not is_supply(p)}
    rsig = {n: p for n, p in rpins.items() if not is_supply(p)}
    exact, differ, missing, dirdiff = [], [], [], []
    for n, p in dsig.items():
        q = rsig.get(n)
        if q is None or not q["rects"]:
            missing.append(n)
            continue
        if q["dir"] != p["dir"]:
            dirdiff.append((n, p["dir"], q["dir"]))
        (exact if set(p["rects"]) == set(q["rects"]) else differ).append(n)
    extra = sorted(n for n in rsig if n not in dsig)
    sig = {n: list(rsig[n]["rects"]) for n in dorder if n in dsig and n not in missing}
    for n in extra:
        for r in rsig[n]["rects"]:
            obs_pin.setdefault(r[0], []).append(r[1:])
    supply = {net: [("M7", *r) for r in pg[net]] for net in ("VDD", "VSS")}
    # raw supply PORT shapes (database block terminals) that are not the special wire: not metal of this view
    realset = set(supply["VDD"]) | set(supply["VSS"])
    raw_pg = [r for p in rpins.values() if is_supply(p) for r in p["rects"]]
    raw_pg_not_wire = [r for r in raw_pg if r not in realset]
    # pin stubs (step 1 of abstract_pin_stub), on the signal pin layers only
    present = {r[0] for rs in sig.values() for r in rs}
    pins_um = {n: [(r[0], *(v / NM for v in r[1:])) for r in rs] for n, rs in sig.items()}
    text = ["  OBS"]
    for layer in sorted(present):
        text.append(f"    LAYER {layer} ;")
        text += ["      RECT %s %s %s %s ;" % tuple(um(v) for v in r) for r in obs_pin.get(layer, [])]
    _, new_obs, moved = APS.move_stubs("", "\n".join(text), pins_um)
    cur = None
    kept = {}
    for line in new_obs.split("\n"):
        s = line.split()
        if s[:1] == ["LAYER"]:
            cur = s[1]
        elif s[:1] == ["RECT"]:
            kept.setdefault(cur, []).append(tuple(nm(v) for v in s[1:5]))
    for layer in present:
        obs_pin[layer] = kept.get(layer, [])
    nstub, wide = 0, []
    for n, rs in moved.items():
        for layer, r in rs:
            q = tuple(nm(v) for v in r)
            if min(q[2] - q[0], q[3] - q[1]) > STUB_MAX_W_NM:       # not a route stub (an area shape): stays OBS
                obs_pin[layer].append(q)
                wide.append((n, layer, *q))
                continue
            sig[n].append((layer, *q))
            nstub += 1
    sup_hit = hits(sig, supply)
    die_hit = hits({n: p["rects"] for n, p in dsig.items()}, supply)
    # die pin rects under the view's own OBS on the pin layer (positive area): the die route to them would hit metal
    under = []
    idx = APS.pin_index({n: [(r[0], *(v / NM for v in r[1:])) for r in p["rects"]] for n, p in dsig.items()})
    names = list(dsig)
    for layer in sig_layers:
        for r in obs_pin.get(layer, []):
            for k in APS._candidates(idx, layer, tuple(v / NM for v in r)):
                if any(x[0] == layer and APS._ov(r, x[1:]) for x in dsig[names[k]]["rects"]):
                    under.append(names[k])
    under = sorted(set(under))
    die_rect_missing = sorted(n for n in sig if not set(dsig[n]["rects"]) <= set(sig[n]))

    def pin_block(n, direction, use, rects):
        L = [f"  PIN {n}", f"    DIRECTION {direction} ;", f"    USE {use} ;", "    PORT"]
        last = None
        for layer, *r in rects:
            if layer != last:
                L.append(f"      LAYER {layer} ;")
                last = layer
            L.append("        RECT %s %s %s %s ;" % tuple(um(v) for v in r))
        return L + ["    END", f"  END {n}"]
    nobs = 0
    with open(out, "w") as fh:
        fh.write("VERSION 5.8 ;\nBUSBITCHARS \"[]\" ;\nDIVIDERCHAR \"/\" ;\n")
        fh.write(f"MACRO {master}\n" + "\n".join(dhead) + "\n")
        for n in dorder:
            if n in sig:
                fh.write("\n".join(pin_block(n, dsig[n]["dir"], dsig[n]["use"], sig[n])) + "\n")
        for net, use in (("VDD", "POWER"), ("VSS", "GROUND")):
            fh.write("\n".join(pin_block(net, "INOUT", use, supply[net])) + "\n")
        fh.write("  OBS\n")
        other = {}
        for layer, r in obs_other:
            other.setdefault(layer, []).append(r)
        for layer in raw_layers + sorted(set(obs_pin) - set(raw_layers)):
            rects = obs_pin.get(layer) if layer.startswith("M") else other.get(layer)
            if not rects:
                continue
            fh.write(f"    LAYER {layer} ;\n")
            for r in rects:
                fh.write("      RECT %s %s %s %s ;\n" % tuple(um(v) for v in r))
            nobs += len(rects)
        fh.write(f"  END\nEND {master}\nEND LIBRARY\n")
    return dict(master=master, database_design=rname, outline_equal=outline_equal,
                die_signal_pins=len(dsig), pins_exact=len(exact), pins_differ=len(differ), pins_missing=len(missing),
                pins_die_rect_not_in_port=len(die_rect_missing), db_extra_pins_as_obs=len(extra),
                direction_differs=len(dirdiff), stub_rects_moved=nstub, stub_pins=len({n for n, rs in moved.items() if n in sig and len(sig[n]) > len(rsig[n]["rects"])}),
                wide_shapes_kept_obs=len(wide),
                signal_on_supply=len(sup_hit), die_pin_rect_on_supply=len(die_hit), die_pin_rect_under_obs=len(under),
                vdd_rects=len(supply["VDD"]), vss_rects=len(supply["VSS"]), raw_pg_port_rects=len(raw_pg),
                raw_pg_port_rects_not_special_wire=len(raw_pg_not_wire), obs_rects=nobs,
                lists=dict(wide_kept_obs=wide, differ={n: dict(die=dsig[n]["rects"], real=rsig[n]["rects"]) for n in differ},
                           missing=missing, die_rect_not_in_port=die_rect_missing, extra=extra, direction=dirdiff,
                           signal_on_supply=sup_hit, die_pin_rect_on_supply=die_hit, die_pin_rect_under_obs=under,
                           raw_pg_not_wire=raw_pg_not_wire[:200]))


def check(lef, die, pg, master):
    """independent re-read of the written LEF: supply PORTs equal PG, header and pin names those of the die master"""
    head, pins, _, name = read_lef(lef, lambda *a: None)
    _, dpins, _, _ = read_lef(die, lambda *a: None)
    sup_ok = all(sorted(pins[n]["rects"]) == sorted(("M7", *r) for r in pg[n]) for n in ("VDD", "VSS"))
    return dict(macro_ok=name == master, supply_equals_pg=sup_ok,
                no_foreign_pin_name=not (set(pins) - set(dpins)),
                signal_on_supply_reread=len(hits({n: p["rects"] for n, p in pins.items() if not is_supply(p)},
                                                 {n: pins[n]["rects"] for n in ("VDD", "VSS")})))


def gate(abstract, real):
    """{counts..., ok}: abstract supply rects against the real view's supply pins.  A plan abstract whose PDN assumption
    does not hold for the block (nets swapped, a half-pitch phase, another pitch, no die-phase) is refused here."""
    a = read_lef(abstract, lambda *x: None)[1]
    r = read_lef(real, lambda *x: None)[1]
    c = dict(same_net=0, other_net=0, no_real_metal=0)
    idx = {}
    for net in ("VDD", "VSS"):
        for layer, x0, y0, x1, y1 in r.get(net, dict(rects=[]))["rects"]:
            idx.setdefault((net, layer, x0, x1), []).append((y0, y1))
    for net, other in (("VDD", "VSS"), ("VSS", "VDD")):
        for layer, x0, y0, x1, y1 in a.get(net, dict(rects=[]))["rects"]:
            def on(n):
                return any(p < y1 and y0 < q for p, q in idx.get((n, layer, x0, x1), ()))
            c["same_net" if on(net) else "other_net" if on(other) else "no_real_metal"] += 1
    c["ok"] = c["same_net"] > 0 and not c["other_net"] and not c["no_real_metal"]
    return c


def main(argv):
    if len(argv) == 3 and argv[0] == "gate":
        g = gate(argv[1], argv[2])
        print("PG_VIEW_GATE", json.dumps(g))
        raise SystemExit(0 if g["ok"] else 1)
    if len(argv) != 7 or argv[0:1] != ["compose"]:
        raise SystemExit(__doc__)
    raw, die, pgj, master, out, rep = argv[1:]
    pg = json.loads(Path(pgj).read_text())[master]
    r = compose(raw, die, pg, master, out)
    r.update(check(out, die, pg, master))
    Path(rep).write_text(json.dumps(r, indent=1) + "\n")
    print(json.dumps({k: v for k, v in r.items() if k != "lists"}))


if __name__ == "__main__":
    main(sys.argv[1:])
