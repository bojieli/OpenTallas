#!/usr/bin/env python3
"""landing_pads: keep the block's own wires out of the space above its landing pins (fclk_*, cland_*).

DIE-S81 12-26: the die reaches these M7 pins only from M8 or above.  stack13.keepout_tcl frees M8..M11 over the clock taps (clk, ck) and the
reset pins, but over no pin named fclk_* or cland_*, so a block wire above such a pin locks the die out.

The value is LAYERS:HX,HY, e.g. M8,M9,M10,M11:0.2,0.2 = layers, half width and half height in um around the pin centre.
Only the supply grid step (2_4) and the block abstract read it; netlist and floorplan do not depend on it.

  new S81 kits               gen_phys.py puts the block with its value into pdn.tcl (S81_DEFAULT below; OT_LANDING_PIN_PADS at generation = another value)
  a kit that exists already  python3 -I landing_pads.py apply KIT M8,M9,M10,M11:0.2,0.2      at any time before 2_4, before or after synthesis.
                             It changes pdn.tcl and the kit's stack13.py, never config.mk: a finished synthesis stays valid for a restart
  config.mk                  override export OT_LANDING_PIN_PADS = VALUE | off        wins over the value in the block
  the step's log             "LANDING-PADS on: N of N landing pins kept free on ..." or "LANDING-PADS off: ..."; no such line = the kit has no block
  the database after 2_4     LP_ODB=x.odb LP_SPEC=M8,M9,M10,M11:0.2,0.2 [LP_JSON=out.json] openroad -no_init -python -exit landing_pads.py
                             judged from the ports of the database, never from the kit.  exit 0 = every landing pin is free,
                             3 = not; the lines name the pins and, in a routed database, the wires above them

The step stops when the switch is on and the block has no landing pin, or one without M7 metal, or one whose pad is outside the die."""
import json
import os
import re
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(os.environ.get("LP_TOOLS") or Path(__file__).resolve().parent)))
import stack13 as S  # noqa: E402

VERSION = "landing_pads.v1"
BLOCK = re.compile(r"(?s)\n*# LANDING-PADS BEGIN.*?# LANDING-PADS END\n")
# the value every new S81 kit gets: the pad the die uses over clock and reset taps too (stack13.TAP_HALF), measured by DIE-S81 12-26.  Not taller: the pin is
# 768 nm high, and the block's own router lands on its ends on M8
S81_DEFAULT = "M8,M9,M10,M11:0.2,0.2"

TCL = r"""
# LANDING-PADS BEGIN @VERSION@: the die lands on the M7 pins fclk_* / cland_* from above; no block wire over them
apply {{} {
  set blk [ord::get_db_block]; set u [$blk getDbUnitsPerMicron]; set d [$blk getDieArea]
  set spec "@SPEC@"
  if {[info exists ::env(OT_LANDING_PIN_PADS)] && [string trim $::env(OT_LANDING_PIN_PADS)] ne ""} { set spec [string trim $::env(OT_LANDING_PIN_PADS)] }
  set pins {}
  foreach t [$blk getBTerms] { if {[regexp {^(fclk|cland)_} [$t getName]]} { lappend pins $t } }
  if {$spec in {"" off}} { puts "LANDING-PADS off: [llength $pins] landing pins have no free space above them"; return }
  if {![regexp {^(M(?:8|9|10|11)(?:,M(?:8|9|10|11))*):([0-9.]+),([0-9.]+)$} $spec -> layers hx hy]} { error "LANDING-PADS: OT_LANDING_PIN_PADS '$spec' is not LAYERS:HX,HY" }
  set layers [split $layers ,]
  set tls {}
  foreach l $layers { set tl [[ord::get_db_tech] findLayer $l]; if {$tl eq "NULL"} { error "LANDING-PADS: the technology has no layer $l" }; lappend tls $tl }
  set hx [expr {round($hx * $u)}]; set hy [expr {round($hy * $u)}]
  if {$hx <= 0 || $hy <= 0} { error "LANDING-PADS: size 0 in '$spec'" }
  set n 0
  foreach t $pins {
    set hit 0
    foreach p [$t getBPins] { foreach b [$p getBoxes] {
      if {[[$b getTechLayer] getName] ne "M7"} continue
      set x [expr {([$b xMin] + [$b xMax]) / 2}]; set y [expr {([$b yMin] + [$b yMax]) / 2}]
      set x0 [expr {max($x - $hx, [$d xMin])}]; set y0 [expr {max($y - $hy, [$d yMin])}]
      set x1 [expr {min($x + $hx, [$d xMax])}]; set y1 [expr {min($y + $hy, [$d yMax])}]
      if {$x1 <= $x0 || $y1 <= $y0} { set hit 0; break }
      foreach tl $tls { odb::dbObstruction_create $blk $tl $x0 $y0 $x1 $y1 }
      set hit 1 } }
    if {$hit} { incr n } else { puts "LANDING-PADS [$t getName]: no M7 metal inside the die" } }
  puts "LANDING-PADS on: $n of [llength $pins] landing pins kept free on [join $layers ,], half size [expr {double($hx)/$u}] x [expr {double($hy)/$u}] um"
  if {$n == 0 || $n != [llength $pins]} { error "LANDING-PADS: only $n of [llength $pins] landing pins kept free" }
}}
# LANDING-PADS END
""".replace("@VERSION@", VERSION)


def grid_done(kit):
    """the supply grid step has already run in this kit"""
    return any(Path(kit).glob("run/results/*/*/base/2_4_floorplan_pdn.odb")) or any(Path(kit).glob("run/results/*/*/base/2_floorplan.odb"))


def _put(p, new, ref):
    """a new file with the old times: kits hardlink their files, and the re-synthesis guard compares times.  ref None: with the present time"""
    st = ref and (os.stat(p) if p.exists() else ref)
    t = p.with_name(p.name + ".lp_tmp")
    t.write_text(new)
    if st:
        os.utime(t, (st.st_atime, st.st_mtime))
    os.replace(t, p)


def install(kit, spec, pins=None):
    """the pdn.tcl block with its value (spec "" or "off" = switched off) -> number of landing pins of the plan"""
    kit = Path(kit)
    if not (kit / "stack13_kit.json").is_file():
        raise ValueError("landing pads: no stack13 kit; the pads need its layers and its abstract step")
    spec, n = str(spec or "off").strip(), 0
    if spec != "off":
        S.landing_spec(spec)
        n = len(S.landing_pins(S._pins(kit, pins)))
    pdn, ref = (kit / "pdn.tcl").read_text(), os.stat(kit / "config.mk")
    _put(kit / "pdn.tcl", BLOCK.sub("\n", pdn).rstrip("\n") + "\n" + TCL.replace("@SPEC@", spec), None if grid_done(kit) else ref)
    return n


def generate(kit, spec, pins):
    """gen_phys, S81 only: the block always, switched on when the type has landing pins and there is a value -> a line for the log"""
    spec = str(spec or "").strip() or S81_DEFAULT
    has = sum(1 for p in pins if S.LANDING_PIN_RE.match(str(p.get("name", ""))))
    install(kit, spec if has else "off", pins)
    return f"{has} landing pins, " + (f"kept free on {spec}" if spec and spec != "off" else "OFF, no free space above them") if has else ""


def apply(kit, spec):
    kit = Path(kit)
    n = install(kit, spec)
    s13 = Path(S.__file__).read_text()
    if not (kit / "stack13.py").is_file() or (kit / "stack13.py").read_text() != s13:
        _put(kit / "stack13.py", s13, os.stat(kit / "config.mk"))          # the kit's own copy opens the abstract over the pads
    return n


def uncovered(rect, obs):
    """is a part of rect (dbu) outside the union of obs?"""
    xs = sorted({rect[0], rect[2]} | {v for o in obs for v in (o[0], o[2]) if rect[0] < v < rect[2]})
    ys = sorted({rect[1], rect[3]} | {v for o in obs for v in (o[1], o[3]) if rect[1] < v < rect[3]})
    return any(not any(o[0] <= a and o[2] >= b and o[1] <= c and o[3] >= d for o in obs) for a, b in zip(xs, xs[1:]) for c, d in zip(ys, ys[1:]))


def judge(ports, obs, die, dbu, spec, wires=()):
    """ports: {name: [(layer, x0, y0, x1, y1)]}, obs: {layer: [rect]}, wires: [(layer, net, rect)], all in dbu -> record with state"""
    layers, hx, hy = S.landing_spec(spec)
    hx, hy = round(hx * dbu), round(hy * dbu)
    mine = {n: b for n, b in ports.items() if S.LANDING_PIN_RE.match(n)}
    near = lambda o, r: o[0] < r[2] and o[2] > r[0] and o[1] < r[3] and o[3] > r[1]  # noqa: E731
    bad, over = [], []
    for n, boxes in sorted(mine.items()):
        m7 = [b for b in boxes if b[0] == "M7"]
        if not m7:
            bad.append([n, "no M7 metal"])
        for _, a, b, c, d in m7:
            x, y = (a + c) // 2, (b + d) // 2
            r = (max(x - hx, die[0]), max(y - hy, die[1]), min(x + hx, die[2]), min(y + hy, die[3]))
            bad += [[n, ly] for ly in layers if uncovered(r, [o for o in obs.get(ly, ()) if near(o, r)])]
            over += [[n, ly, net] for ly, net, o in wires if ly in layers and near(o, r)]
    return dict(version=VERSION, spec=spec, landing_pins=len(mine), not_free=len({b[0] for b in bad}), first=bad[:20], wires_above=len(over),
                pins_with_wires_above=len({o[0] for o in over}), first_wires=over[:20],
                state="no landing pin" if not mine else "not free" if bad or over else "free")


def db_main():
    import odb
    spec = os.environ["LP_SPEC"]
    S.landing_spec(spec)
    db = odb.dbDatabase.create()
    r = odb.read_db(db, os.environ["LP_ODB"])
    blk = (r if r is not None and hasattr(r, "getChip") else db).getChip().getBlock()
    box = lambda b: (b.xMin(), b.yMin(), b.xMax(), b.yMax())  # noqa: E731
    ports = {t.getName(): [(b.getTechLayer().getName(),) + box(b) for p in t.getBPins() for b in p.getBoxes()] for t in blk.getBTerms() if S.LANDING_PIN_RE.match(t.getName())}
    obs, wires, up = {}, [], set(S.LANDING_LAYERS)
    for o in blk.getObstructions():
        b = o.getBBox()
        obs.setdefault(b.getTechLayer().getName(), []).append(box(b))
    it, path, sh = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
    for net in blk.getNets():
        w = net.getWire()
        if w is None:
            continue
        it.begin(w)
        while it.getNextPath(path):
            while it.getNextShape(sh):
                q = sh.shape
                if q.isVia():
                    p = q.getViaXY()
                    x, y = (p.x(), p.y()) if hasattr(p, "x") else p
                    via = q.getTechVia() or q.getVia()
                    for b in via.getBoxes() if via is not None else ():
                        if b.getTechLayer() is not None and b.getTechLayer().getName() in up:
                            wires.append((b.getTechLayer().getName(), net.getName(), (x + b.xMin(), y + b.yMin(), x + b.xMax(), y + b.yMax())))
                elif q.getTechLayer() is not None and q.getTechLayer().getName() in up:
                    wires.append((q.getTechLayer().getName(), net.getName(), box(q)))
    r = judge(ports, obs, box(blk.getDieArea()), blk.getDbUnitsPerMicron(), spec, wires)
    if os.environ.get("LP_JSON"):
        Path(os.environ["LP_JSON"]).write_text(json.dumps(r, indent=1) + "\n")
    print(f"LANDING-PADS {r['state']}: {r['landing_pins'] - r['not_free']} of {r['landing_pins']} landing pins kept free on {spec}; first not kept free {r['first'][:3]}; "
          f"wires above {r['pins_with_wires_above']} pins, first {r['first_wires'][:3]} ({len(wires)} wires on M8 to M11 read)", flush=True)
    return 0 if r["state"] == "free" else 3


def main(argv):
    if len(argv) != 3 or argv[0] != "apply":
        print(__doc__)
        return 2
    n = apply(argv[1], argv[2])
    print(f"LANDING-PADS {argv[1]}: " + ("switch off" if argv[2] == "off" else f"{n} landing pins in the plan, kept free on {argv[2]} from the supply grid step on"))
    if grid_done(argv[1]):
        print(f"LANDING-PADS {argv[1]}: the supply grid step has ALREADY RUN without this value; pdn.tcl is now newer than its result, so repeat from 2_4 on")
    return 0


if __name__ == "__main__":
    if os.environ.get("LP_ODB"):
        rc = db_main()
        sys.stdout.flush()
        os._exit(rc)
    sys.exit(main(sys.argv[1:]))
