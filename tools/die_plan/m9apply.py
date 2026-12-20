#!/usr/bin/env python3
"""m9apply.py (S81-BLOCKS 12-08; OWNER 12-07 "+M8, +M9 for signals, top metal layers for clock and reset"): turn a kit into a signals-on-M2..M9 kit.
Die M8/M9 reservation removed (die PG / clock / reset move to the added top layers: stack14), only the die PG via-stack pads stay obstructed
on M8/M9 (stack14.pad_rects), PLUS 0.4 um pads over every clock-tap / reset pin (m9_tappads.tcl, read from the database at global
route; without them the stage-1 record fails "die_pads").  usage: m9apply.py KIT [--launch]   (--launch = resume from the furthest
saved stage).  Re-running it on a kit made by an older copy adds the missing pin pads and die-bay keepouts (m9_bays.tcl)."""
import glob, os, re, subprocess, sys
# LAYER-DEFAULT 12-17: a stack13 kit (default stack M1-M9) already carries this step (config.mk, pdn.tcl, grt_pre_nonport.tcl, tap pads): applying
# m9apply on top rewrites them again and adds m9stack.tcl.  Skip, loudly, rc 0, before anything is imported.  ONE part of m9apply is not in stack13: the
# cons signal cap.  A cons kit whose OT_CONS_SIGNAL_MAX is still below M9 (a kit made before the cons cap followed the stack13 top, or by an rt that
# clamped it to the kit top) is lifted to M9 here (config.mk, cons_kit.json, stack_ceiling.json), exactly what m9apply did to it.
if len(sys.argv) > 1 and os.path.exists(os.path.join(sys.argv[1], "stack13_kit.json")):
    import json as _json
    _k = sys.argv[1].rstrip("/")
    _cfg = open(_k + "/config.mk").read() if os.path.exists(_k + "/config.mk") else ""
    _cap = re.findall(r"(?m)^export\s+OT_CONS_SIGNAL_MAX\s*=\s*M(\d+)\s*$", _cfg)
    _lift = bool(_cap) and int(_cap[-1]) < 9
    if _lift:
        _st = os.stat(_k + "/config.mk")
        os.unlink(_k + "/config.mk")                     # kits hardlink their files: never write through
        open(_k + "/config.mk", "w").write(re.sub(r"(?m)^(export\s+OT_CONS_SIGNAL_MAX\s*=\s*)M\d+\s*$", r"\g<1>M9", _cfg))
        os.utime(_k + "/config.mk", (_st.st_atime, _st.st_mtime))
        for _f, _fix in (("cons_kit.json", lambda r: r.setdefault("signal_max_layer", {}).update(signal_max="M9", lifted_by="m9apply")),
                         ("stack_ceiling.json", lambda r: r.update(effective_signal_max="M9", pending_m9apply=False, lifted_by="m9apply"))):
            if os.path.exists(_k + "/" + _f):
                _r = _json.load(open(_k + "/" + _f))
                _fix(_r)
                open(_k + "/" + _f, "w").write(_json.dumps(_r, indent=1) + "\n")
    print("m9apply SKIP: %s is a stack13 kit (stack13_kit.json): the M9 step is already part of it, nothing changed%s"
          % (_k, "; OT_CONS_SIGNAL_MAX M%s -> M9 lifted (the one part stack13 does not do)" % _cap[-1] if _lift else ""))
    sys.exit(0)
RT = "/srv/opentallas-scratch2/claude/rt/current"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE if os.path.exists(os.path.join(HERE, "stack14.py")) else RT + "/tools/die_plan")
import stack14 as S14
BAYS = os.path.join(HERE, "m9_bays.tcl") if os.path.exists(os.path.join(HERE, "m9_bays.tcl")) else RT + "/tools/die_plan/m9_bays.tcl"
TAPS = next(p for p in (os.path.join(HERE, "m9_tappads.tcl"), RT + "/tools/die_plan/m9_tappads.tcl") if os.path.exists(p))
K = sys.argv[1].rstrip("/")
cfg = open(K + "/config.mk").read()
pdn = open(K + "/pdn.tcl").read()
def nums(key):
    return [float(x) for x in re.findall(r"(?m)^export %s\s*=\s*(.*)$" % key, cfg)[-1].split()]
die, core = nums("DIE_AREA"), nums("CORE_AREA")
rects = S14.pad_rects((die[2], die[3]), S14.m7_straps(pdn), core[0], [])
def wmt(path, text):
    st = os.stat(path) if os.path.exists(path) else None
    if st:
        os.chmod(path, st.st_mode | 0o200)
    open(path, "w").write(text)
    if st:
        os.utime(path, (st.st_atime, st.st_mtime))
        os.chmod(path, st.st_mode)
blocks = []
for L in ("M8", "M9"):
    blocks.append("set lay [[ord::get_db_tech] findLayer %s]\n" % L + "".join(
        "odb::dbObstruction_create $s81m_blk $lay [expr {round(%.3f*$s81m_u)}] [expr {round(%.3f*$s81m_u)}] [expr {round(%.3f*$s81m_u)}] [expr {round(%.3f*$s81m_u)}]\n" % r for r in rects))
head = "# m9stack: die PG via-stack pads on M8/M9 (die PG/clock/reset are on the added top layers)\nset s81m_blk [ord::get_db_block]\nset s81m_u [$s81m_blk getDbUnitsPerMicron]\n"
if not os.path.exists(K + "/m9stack.tcl"):
    open(K + "/m9stack.tcl", "w").write("set s81m_n 0\nforeach o [[ord::get_db_block] getObstructions] {\n  set ln [[[$o getBBox] getTechLayer] getName]\n"
        "  if {$ln eq \"M8\" || $ln eq \"M9\"} { odb::dbObstruction_destroy $o; incr s81m_n }\n}\n" + head + "".join(blocks) +
        "puts \"S81D m9stack: removed $s81m_n die-reservation obstructions on M8/M9; %d via-stack pads per layer; signals M2-M9\"\n" % len(rects))
    wmt(K + "/pdn.tcl", pdn + "\nif {0} {\n" + head + "".join(blocks) + "}\n")
    c = re.sub(r"(?m)^export MAX_ROUTING_LAYER\s*=.*$", "export MAX_ROUTING_LAYER = M9", cfg)
    c = re.sub(r"(?m)^export OT_CONS_SIGNAL_MAX\s*=.*$", "export OT_CONS_SIGNAL_MAX = M9", c)
    wmt(K + "/config.mk", c)
    h = re.findall(r"PRE_GLOBAL_ROUTE_TCL\s*=\s*/work/(\S+)", c)[-1]
    wmt(K + "/" + h, "source /work/m9stack.tcl\n" + open(K + "/" + h).read())
    ys = glob.glob(K + "/run/results/asap7/*/base/1_2_yosys.v")
    if ys:
        t = os.stat(ys[0]).st_mtime - 60
        for f in ("config.mk", "pdn.tcl"):
            os.utime(K + "/" + f, (t, t))
    print("m9stack applied", K, len(rects), "pads/layer")

def add_tap_pads(kit):
    """append the clock-tap / reset pin pads (inline Tcl) to the kit's m9stack.tcl, once; the file keeps its mtime"""
    m9 = kit + "/m9stack.tcl"
    t = open(m9).read()
    if "S81B_TAPPADS" in t:
        return False
    wmt(m9, t.rstrip("\n") + "\n" + open(TAPS).read().rstrip("\n") + "\ns81b_tap_obs\n")
    return True
def add_bay_obs(kit):
    """append the die-bay M8 / M9 re-obstruction to m9stack.tcl, once; the file keeps its mtime"""
    m9 = kit + "/m9stack.tcl"
    t = open(m9).read()
    if "BAYS_M89" in t:
        return False
    wmt(m9, t.rstrip("\n") + "\n" + open(BAYS).read().rstrip("\n") + "\n")
    return True
add_bay_obs(K)
print("tap/reset pin pads added" if add_tap_pads(K) else "tap/reset pin pads present", os.path.basename(K))
if "--launch" in sys.argv:
    B = glob.glob(K + "/run/results/asap7/*/base")[0]
    have = lambda n: os.path.exists(B + "/" + n + ".odb")
    start = "grt" if have("4_cts") else "cts" if have("3_place") else "place"
    for f in glob.glob(K + "/FAIL_*") + (glob.glob(B + "/5_*") + glob.glob(B + "/6_*")):
        os.remove(f)
    r = subprocess.run(["python3", "-I", RT + "/tools/autopilot/stage1_resume.py", K, "--from", start, "--mem", "64", "--threads", "12", "--priority", "none", "--launch"], capture_output=True, text=True, timeout=900, cwd=os.path.dirname(K))
    m = re.search(r"queued ot-run client pid \d+|REFUSE.*", r.stdout)
    print("launch", start, os.path.basename(K), m.group(0) if m else (r.stdout + r.stderr)[-200:])
