#!/usr/bin/env python3
"""pg_strap_trim.py -- structural removal of the VSS M5 strap-end sliver (KV pv class A), with hard gates.

Failure class (KV-PV diagnosis 12-13): the PDN VSS M5 straps START at y 66.684 um and y 1500.924 um (4.32 um pitch).
The 24 x 35 nm strip between the strap start and the cland pin stubs is a Short / Metal Spacing against VSS.  The
detail router cannot move supply metal, so every pv route ends with 36-75 violations and 4-25 shorts (and can stall:
kv3_pv_v1 DRT_STALL at 111 rows).  The proven repair (KV-LANE pv_v7 / pv_v6e / KV-PV-TRIM) recreates each such VSS M5
strap box so it starts MARGIN_DBU (51 nm) above the site top and destroys the VSS VIA56 under the old strap start.

This tool turns that into one reviewed, gated step, usable in two places:

  post-route   --scan-json short_scan.json : one site per short of the routed 6_final.odb (what the lanes ran by hand)
  pre-route    --band 66.684:66.719 ...    : every VSS strap starting inside the band is trimmed on 4_cts.odb /
               5_1_grt.odb BEFORE detailed route (no pin-stub knowledge needed: bands are the measured strap-start
               rows, see `bands_from_scan`).  The router then never sees the sliver.

  pg_strap_trim.py plan DIR (--scan-json S.json | --band Y0:Y1 ...) [--mode post|pre] [--image IMG] [--engine python|tcl]
        writes DIR/sites.txt (nm boxes), drc.tcl, run.sh and the engine: strap_engine.py (python, default) or
        trim.tcl + stats.tcl (tcl).  Nothing is launched.
  pg_strap_trim.py gate DIR [--mode post|pre]
        reads trim.log, stats_before/after.txt, short_scan2.json, pg_conn.log, drc_before/after.rpt and writes
        DIR/gate.json; exit 0 only on GATE PASS.

Gates (all must hold; a missing artefact is a FAIL, never a skip):
  matched      every site/band is explained by a trim.log change (no silent no-op; sites in post mode: one via each)
  diff         the before/after special-wire census changes ONLY the VSS net: M5 box count unchanged, M5 coordinate
               sum moved only by the logged strap starts, VIA count -N with the exact coordinate sum of the logged vias; instance
               count and placement digest unchanged
  scan         post mode: odb_short_scan shorts == 0 on the trimmed database
  pg           PGCHK VERDICT PASS (pg_connectivity.tcl): VSS and VDD still connected
  drc          post mode: drt::check_drc rows after are a sub-multiset of the rows before (no new row)

Engines (issue #14).  The Tcl engine walks every special-wire box through per-object Tcl/SWIG calls: its census
(stats.tcl) ran 20-41 h without finishing on full KV pv databases.  The python engine (`openroad -python`, from the
KV-PV1 / KV-PV-STRAP lanes 12-15) runs the same census and the same matching rules in ~30 s per 1.5 GB database and
writes byte-identical stats files and the same STRAPCAND / VIACAND lines.  One deliberate difference: when one strap
(or via) lies over two short sites, Tcl credits only the first site (new start = that site's top + margin, so the second
short stays and the second site is reported SITE_UNMATCHED); python credits every site under the box and starts the strap
past the highest site top.  Such lines carry `sites K0,K1` after `site K0`.

Sites are the odb_short_scan JSON `sites[].bbox_um`; nm integers are used throughout so equality is exact.
"""
import argparse
import bisect
import collections
import inspect
import json
import os
import re
import sys
from pathlib import Path

SCHEMA = "opentallas.pg_strap_trim.v1"
MARGIN_DBU = 51         # new strap start = site top + 51 nm (66719 -> 66770; KV-LANE pv_v7 shorts 4 -> 0, via-only on pv_v6e: 7 shorts stay)
STRAP_LAYER = "M5"
VIA_PREFIX = "VIA56"
PG_NET = "VSS"
MIN_STRAP_DBU = 10000   # a strap box is long; stubs and pads are not touched
IMAGE = "openroad/orfs:asap7lock"
OR_BIN = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
ENGINES = ("python", "tcl")
DEFAULT_ENGINE = "python"


# ------------------------------------------------------------------ sites
def _nm(v):
    return int(round(float(v) * 1000))


def sites_from_scan(doc):
    """odb_short_scan JSON -> list of (x0, y0, x1, y1) nm boxes (one per reported short site)."""
    sites = doc.get("sites")
    if not isinstance(sites, list):
        raise ValueError("short scan JSON has no 'sites' list")
    out = []
    for s in sites:
        b = s.get("bbox_um")
        if not b or len(b) != 4:
            raise ValueError("short scan site without bbox_um: %r" % (s,))
        out.append(tuple(_nm(v) for v in b))
    if int(doc.get("shorts", len(out)) or 0) > len(out):
        raise ValueError("short scan lists %d of %s shorts (re-run with a larger --max-list)" % (len(out), doc.get("shorts")))
    return out


def bands_from_scan(doc):
    """Distinct (y0, y1) nm rows of the sites: the strap-start bands to hand to a PRE-ROUTE trim of sibling kits."""
    return sorted({(b[1], b[3]) for b in sites_from_scan(doc)})


def band_sites(bands_um, x1=10 ** 9):
    """Pre-route: a band 'y0:y1' (um) becomes a site spanning every x."""
    out = []
    for b in bands_um:
        y0, y1 = (_nm(t) for t in b.split(":"))
        if y1 <= y0:
            raise ValueError("band %s: y1 must exceed y0" % b)
        out.append((0, y0, x1, y1))
    return out


# ------------------------------------------------------------------ tcl
# Avoid invoking NULL as a Tcl command: even inside catch, unknown-command
# resolution scans the interpreter's large table of OpenDB object commands.
VIA_NAME_TCL = r"""proc pg_strap_via_name {box} {
  set via [$box getTechVia]
  if {$via eq "NULL"} { set via [$box getBlockVia] }
  if {$via eq "NULL"} { return "?" }
  return [$via getName]
}
"""

TRIM_TCL = r"""# GENERATED by tools/die_plan/pg_strap_trim.py (schema %(schema)s)
# For every site: destroy the %(net)s %(via)s under a %(net)s %(layer)s strap that STARTS at the site (yMin in [y0-100, y0] nm)
# and recreate that strap box so it starts %(margin)d nm above the site top.  A site with no such strap is reported SITE_UNMATCHED (the gate fails).
""" + VIA_NAME_TCL + r"""read_db /in/%(db)s
set blk [ord::get_db_block]
set sites {}
set fh [open /work/sites.txt]; while {[gets $fh l] >= 0} { if {[string trim $l] ne ""} {lappend sites $l} }; close $fh
puts "SITES [llength $sites]"
set straps {}; set vias {}; set hit [dict create]
foreach net [$blk getNets] {
  if {[$net getName] ne "%(net)s"} continue
  foreach sw [$net getSWires] { foreach b [$sw getWires] {
    if {$b eq "NULL"} continue
    set k 0
    foreach s $sites {
      lassign $s sx0 sy0 sx1 sy1
      if {[$b xMin] >= $sx1 || [$b xMax] <= $sx0} { incr k; continue }
      if {[$b isVia]} {
        set vn [pg_strap_via_name $b]
        if {[string match "%(via)s*" $vn] && [$b yMin] >= $sy0-100 && [$b yMin] <= $sy0 && [$b yMax] > $sy0} {
          puts "VIACAND $vn [$b xMin] [$b yMin] [$b xMax] [$b yMax] site $k"
          lappend vias $b; dict incr hit $k; break
        }
      } else {
        set l [$b getTechLayer]
        if {$l eq "NULL" || [$l getName] ne "%(layer)s"} { incr k; continue }
        if {[$b yMin] >= $sy0-100 && [$b yMin] <= $sy0 && ([$b yMax]-[$b yMin]) > %(minlen)d} {
          puts "STRAPCAND [$b xMin] [$b yMin] [$b xMax] [$b yMax] new [expr {$sy1+%(margin)d}] site $k"
          lappend straps [list $sw $b $l [$b xMin] [$b xMax] [$b yMax] [$b getWireShapeType] [expr {$sy1+%(margin)d}]]
          dict incr hit $k; break
        }
      }
      incr k
    }
  } }
}
foreach s $straps { lassign $s sw b l bx1 bx2 by2 st ny
  odb::dbSBox_destroy $b
  odb::dbSBox_create $sw $l $bx1 $ny $bx2 $by2 $st }
foreach b $vias { odb::dbSBox_destroy $b }
for {set k 0} {$k < [llength $sites]} {incr k} { if {![dict exists $hit $k]} { puts "SITE_UNMATCHED $k [lindex $sites $k]" } }
puts "TRIMMED_STRAPS [llength $straps] DESTROYED_VIAS [llength $vias] SITES [llength $sites]"
write_db /out/trim.odb
exit
"""

STATS_TCL = r"""# GENERATED by pg_strap_trim.py: special-wire census per net/layer plus instance placement digest
""" + VIA_NAME_TCL + r"""read_db $::env(ST_ODB)
set blk [ord::get_db_block]
array set cnt {}; array set sm {}
foreach net [$blk getNets] {
  set nn [$net getName]
  foreach sw [$net getSWires] { foreach b [$sw getWires] {
    if {$b eq "NULL"} continue
    if {[$b isVia]} { set ln [pg_strap_via_name $b] } else { set ln [[$b getTechLayer] getName] }
    set k "$nn/$ln"
    if {![info exists cnt($k)]} { set cnt($k) 0; set sm($k) 0 }
    incr cnt($k); incr sm($k) [expr {[$b xMin]+[$b yMin]+[$b xMax]+[$b yMax]}]
  } }
}
set f [open $::env(ST_OUT) w]
set ni 0; set sx 0; set sy 0
foreach i [$blk getInsts] { incr ni; lassign [$i getOrigin] x y; incr sx $x; incr sy $y }
puts $f "INST $ni $sx $sy"
puts $f "NETS [llength [$blk getNets]]"
foreach k [lsort [array names cnt]] { puts $f "SB\t$k\t$cnt($k)\t$sm($k)" }
close $f
exit
"""

DRC_TCL = r"""# GENERATED by pg_strap_trim.py: router DRC of one database (same engine as the route's own check)
read_db $::env(ST_ODB)
drt::check_drc -output_file $::env(ST_OUT)
puts "OT_DRC_DONE"
exit
"""

# ------------------------------------------------------------------ python engine
# The functions below are copied verbatim (inspect.getsource) into the generated strap_engine.py, which runs inside
# `openroad -python`.  They only use the odb dbBlock/dbNet/dbSWire/dbSBox API, so the unit tests drive the same code
# with a synthetic in-memory database.
def via_name(b):
    """Name of a via box: its tech via, else its block via."""
    v = b.getTechVia()
    if v is None:
        v = b.getBlockVia()
    return v.getName() if v is not None else "?"


def census(blk):
    """The stats.tcl census as text: INST count + origin sums, NETS count, one SB line per net/layer-or-via."""
    cnt, sm = {}, {}
    nets = list(blk.getNets())
    for net in nets:
        nn = net.getName()
        for sw in net.getSWires():
            for b in sw.getWires():
                if b is None:
                    continue
                k = nn + "/" + (via_name(b) if b.isVia() else b.getTechLayer().getName())
                cnt[k] = cnt.get(k, 0) + 1
                sm[k] = sm.get(k, 0) + b.xMin() + b.yMin() + b.xMax() + b.yMax()
    ni = sx = sy = 0
    for i in blk.getInsts():
        x, y = i.getOrigin()
        ni += 1
        sx += x
        sy += y
    out = ["INST %d %d %d\n" % (ni, sx, sy), "NETS %d\n" % len(nets)]
    out += ["SB\t%s\t%d\t%d\n" % (k, cnt[k], sm[k]) for k in sorted(cnt)]
    return "".join(out)


def match_sites(net, sites, layer, via, margin, minlen):
    """The trim.tcl matching rules on one net.  A box matches site (sx0, sy0, sx1, sy1) when it overlaps [sx0, sx1) in x
    and STARTS at the site (sy0 - 100 <= yMin <= sy0); a via must be `via`* and reach above sy0, a strap must be on
    `layer` and longer than minlen.  Every site under a box is credited (Tcl: the first only) and a strap's new start is
    the highest such site top + margin.  Returns (straps, vias, hit, log lines); straps are
    (swire, box, layer, x0, x1, y1, shape, new_y0)."""
    order = sorted(range(len(sites)), key=lambda k: sites[k][1])
    ys = [sites[k][1] for k in order]
    straps, vias, hit, lines = [], [], {}, []
    for sw in (net.getSWires() if net is not None else []):
        for b in sw.getWires():
            if b is None:
                continue
            by0 = b.yMin()
            lo, hi = bisect.bisect_left(ys, by0), bisect.bisect_right(ys, by0 + 100)
            if lo == hi:                     # no site starts within 100 nm above this box's start: skip the SWIG calls
                continue
            bx0, bx1, by1 = b.xMin(), b.xMax(), b.yMax()
            ks = sorted(k for k in order[lo:hi] if not (bx0 >= sites[k][2] or bx1 <= sites[k][0]))
            if not ks:
                continue
            is_via = b.isVia()
            if is_via:
                vn = via_name(b)
                if not vn.startswith(via):
                    continue
                ks = [k for k in ks if by1 > sites[k][1]]
                if not ks:
                    continue
            else:
                tl = b.getTechLayer()
                if tl is None or tl.getName() != layer or by1 - by0 <= minlen:
                    continue
            tail = "site %d" % ks[0] + (" sites %s" % ",".join(str(k) for k in ks) if len(ks) > 1 else "")
            for k in ks:
                hit[k] = hit.get(k, 0) + 1
            if is_via:
                lines.append("VIACAND %s %d %d %d %d %s" % (vn, bx0, by0, bx1, by1, tail))
                vias.append(b)
            else:
                ny = max(sites[k][3] for k in ks) + margin
                lines.append("STRAPCAND %d %d %d %d new %d %s" % (bx0, by0, bx1, by1, ny, tail))
                straps.append((sw, b, tl, bx0, bx1, by1, b.getWireShapeType(), ny))
    return straps, vias, hit, lines


def engine_main(odb, env, params, emit=print, new_db=None):
    """strap_engine.py entry: ST_MODE=stats writes the census of ST_ODB to ST_OUT; ST_MODE=trim (default) matches
    ST_SITES on ST_ODB, applies the edit and writes ST_OUT; ST_MODE=dry only matches and logs.  new_db: the
    application's database (openroad.get_db: write_db needs its logger), else a detached odb.dbDatabase."""
    import time
    t0 = time.time()
    mode = env.get("ST_MODE", "trim")
    if mode not in ("stats", "trim", "dry"):
        raise SystemExit("ST_MODE must be stats, trim or dry, not %r" % mode)
    db = new_db() if new_db is not None else odb.dbDatabase.create()
    odb.read_db(db, env.get("ST_ODB", params["odb"]))
    blk = db.getChip().getBlock()
    emit("READ_SECONDS %d" % (time.time() - t0))
    if mode == "stats":
        with open(env["ST_OUT"], "w") as f:
            f.write(census(blk))
        emit("STATS_SECONDS %d" % (time.time() - t0))
        return 0
    with open(env.get("ST_SITES", params["sites"])) as f:
        sites = [tuple(int(v) for v in ln.split()) for ln in f if ln.strip()]
    emit("SITES %d" % len(sites))
    straps, vias, hit, lines = match_sites(blk.findNet(params["net"]), sites, params["layer"], params["via"],
                                           params["margin"], params["minlen"])
    for ln in lines:
        emit(ln)
    emit("SCAN_SECONDS %d" % (time.time() - t0))
    if mode == "trim":
        for sw, b, tl, x0, x1, y1, st, ny in straps:
            odb.dbSBox_destroy(b)
            odb.dbSBox_create(sw, tl, x0, ny, x1, y1, st)
        for b in vias:
            odb.dbSBox_destroy(b)
    for k in range(len(sites)):
        if k not in hit:
            emit("SITE_UNMATCHED %d %s" % (k, " ".join(str(v) for v in sites[k])))
    # a dry run must not look like a finished trim to the gate
    emit("%s %d DESTROYED_VIAS %d SITES %d" % ("TRIMMED_STRAPS" if mode == "trim" else "DRY_STRAPS", len(straps),
                                               len(vias), len(sites)))
    if mode == "trim":
        odb.write_db(db, env.get("ST_OUT", params["out"]))
        emit("WRITE_SECONDS %d" % (time.time() - t0))
    return 0


PY_ENGINE = '''# GENERATED by tools/die_plan/pg_strap_trim.py (schema %(schema)s): python engine, run with `openroad -python`.
# ST_MODE=stats|trim|dry  ST_ODB (default %(odb)s)  ST_OUT  ST_SITES (default %(sites)s)
import bisect
import functools
import os
import odb
import openroad

%(funcs)s

PARAMS = %(params)r
engine_main(odb, os.environ, PARAMS, emit=functools.partial(print, flush=True), new_db=openroad.get_db)
'''


def render_py_engine(db="6_final.odb", margin=MARGIN_DBU, layer=STRAP_LAYER, via=VIA_PREFIX, net=PG_NET,
                     minlen=MIN_STRAP_DBU):
    funcs = "\n\n".join(inspect.getsource(f) for f in (via_name, census, match_sites, engine_main))
    params = dict(odb="/in/" + db, sites="/work/sites.txt", out="/out/trim.odb", net=net, layer=layer, via=via,
                  margin=int(margin), minlen=int(minlen))
    return PY_ENGINE % dict(schema=SCHEMA, odb=params["odb"], sites=params["sites"], funcs=funcs, params=params)


RUN_SH = r"""# GENERATED by pg_strap_trim.py (%(mode)s, %(engine)s engine).  Review, then run on the host that holds the database.
# before census (+DRC) -> trim -> [short scan] -> PG -> after census (+DRC) -> gate.   Needs the tool files odb_short_scan.py
# and pg_connectivity.tcl copied into this directory (kit run/ tool copies; see kit_dir staging).
set -u
set -o pipefail
IMG=%(image)s
R=%(orbin)s
W=$(cd "$(dirname "$0")" && pwd)
IN=${IN:?IN = directory holding %(db)s (mounted read-only)}
D="docker run --rm --network none"
fail() { echo "$1" > $W/FAIL; exit 1; }
rm -f $W/DONE $W/FAIL
$D -v $IN:/in:ro -v $W:/work -e ST_ODB=/in/%(db)s -e ST_OUT=/work/stats_before.txt %(stats_env)s$IMG $R -threads 8 -no_init %(stats_cmd)s > $W/stats_before.log 2>&1 || fail stats_before
$D -v $IN:/in:ro -v $W:/out -v $W:/work %(trim_env)s$IMG $R -threads 8 -no_init %(trim_cmd)s > $W/trim.log 2>&1 || fail trim
[ -s $W/trim.odb ] || fail no_trim_odb
%(post_block)s$D -v $W:/work -w /work -e PG_ODB=/work/trim.odb -e PG_OUT=/work/pg $IMG $R -threads 8 -no_init -exit pg_connectivity.tcl > $W/pg_conn.log 2>&1 || fail pg
$D -v $W:/work -e ST_ODB=/work/trim.odb -e ST_OUT=/work/stats_after.txt %(stats_env)s$IMG $R -threads 8 -no_init %(stats_cmd)s > $W/stats_after.log 2>&1 || fail stats_after
python3 -I %(tool)s gate $W --mode %(mode)s > $W/gate.out 2>&1; cat $W/gate.out
echo DONE > $W/DONE
"""

POST_BLOCK = r"""mkdir -p $W/pg
$D -v $W:/work -e OT_SHORT_SCAN_ARGS="/work/trim.odb --out /work/short_scan2.json --max-list 200" $IMG $R -threads 8 -no_init -python -exit /work/odb_short_scan.py > $W/scan.log 2>&1 || fail scan
$D -v $IN:/in:ro -v $W:/work -e ST_ODB=/in/%(db)s -e ST_OUT=/work/drc_before.rpt $IMG $R -threads 8 -no_init -exit /work/drc.tcl > $W/drc_before.log 2>&1 || fail drc_before
$D -v $W:/work -e ST_ODB=/work/trim.odb -e ST_OUT=/work/drc_after.rpt $IMG $R -threads 8 -no_init -exit /work/drc.tcl > $W/drc_after.log 2>&1 || fail drc_after
"""


def render_trim_tcl(db="6_final.odb", margin=MARGIN_DBU, layer=STRAP_LAYER, via=VIA_PREFIX, net=PG_NET,
                    minlen=MIN_STRAP_DBU):
    return TRIM_TCL % dict(schema=SCHEMA, db=db, margin=margin, layer=layer, via=via, net=net, minlen=minlen)


def render_run_sh(mode, db, image=IMAGE, engine=DEFAULT_ENGINE):
    post = (POST_BLOCK % dict(db=db)) if mode == "post" else "mkdir -p $W/pg\n"
    if engine == "python":
        eng = dict(stats_env="-e ST_MODE=stats ", stats_cmd="-python -exit /work/strap_engine.py",
                   trim_env="-e ST_MODE=trim ", trim_cmd="-python -exit /work/strap_engine.py")
    elif engine == "tcl":
        eng = dict(stats_env="", stats_cmd="-exit /work/stats.tcl", trim_env="", trim_cmd="-exit /work/trim.tcl")
    else:
        raise ValueError("engine must be one of %s" % (ENGINES,))
    return RUN_SH % dict(mode=mode, db=db, image=image, orbin=OR_BIN, post_block=post, tool=os.path.abspath(__file__),
                         engine=engine, **eng)


def plan(out_dir, sites, mode, db=None, image=IMAGE, margin=MARGIN_DBU, engine=DEFAULT_ENGINE):
    """Write the trim kit into out_dir (existing files are never overwritten: a different unit would be clobbered)."""
    if engine not in ENGINES:
        raise ValueError("engine must be one of %s" % (ENGINES,))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    db = db or ("6_final.odb" if mode == "post" else "5_1_grt.odb")
    files = {
        "sites.txt": "".join("%d %d %d %d\n" % s for s in sites),
        "drc.tcl": DRC_TCL,
        "run.sh": render_run_sh(mode, db, image, engine),
        "plan.json": json.dumps(dict(schema=SCHEMA, mode=mode, db=db, margin_dbu=margin, sites=len(sites),
                                     engine=engine), indent=1) + "\n",
    }
    if engine == "python":
        files["strap_engine.py"] = render_py_engine(db=db, margin=margin)
    else:
        files["trim.tcl"] = render_trim_tcl(db=db, margin=margin)
        files["stats.tcl"] = STATS_TCL
    for name in files:
        if (out / name).exists():
            raise FileExistsError("%s exists: use a fresh directory per unit" % (out / name))
    for name, text in files.items():
        (out / name).write_text(text)
    return sorted(files)


# ------------------------------------------------------------------ gate
_VIA = re.compile(r"^VIACAND \S+ (-?\d+) (-?\d+) (-?\d+) (-?\d+)", re.M)
_STRAP = re.compile(r"^STRAPCAND (-?\d+) (-?\d+) (-?\d+) (-?\d+) new (-?\d+)", re.M)
_CAND_SITES = re.compile(r"^(VIA|STRAP)CAND .* site (\d+)(?: sites ([\d,]+))?\s*$", re.M)


def _cand_sites(text, kind):
    """Site indices credited by each VIACAND / STRAPCAND line (`site K` or, python engine, `site K sites K,L`)."""
    return [[int(k) for k in m.group(3).split(",")] if m.group(3) else [int(m.group(2))]
            for m in _CAND_SITES.finditer(text) if m.group(1) == kind]
_DRC = re.compile(r"violation type: (.*)\n\tsrcs: (.*)\n\tbbox = \(([-\d.]+), ([-\d.]+)\) - \(([-\d.]+), ([-\d.]+)\) on Layer (\S+)")


def parse_trim_log(text):
    sites = re.search(r"^SITES (\d+)", text, re.M)
    done = re.search(r"^TRIMMED_STRAPS (\d+) DESTROYED_VIAS (\d+) SITES (\d+)", text, re.M)
    return dict(
        sites=int(sites.group(1)) if sites else None,
        vias=[tuple(int(g) for g in m.groups()) for m in _VIA.finditer(text)],
        straps=[tuple(int(g) for g in m.groups()) for m in _STRAP.finditer(text)],
        via_sites=_cand_sites(text, "VIA"),
        strap_sites=_cand_sites(text, "STRAP"),
        unmatched=re.findall(r"^SITE_UNMATCHED (\d+)", text, re.M),
        done=tuple(int(g) for g in done.groups()) if done else None)


def parse_stats(text):
    d = {}
    for line in text.splitlines():
        a = line.split("\t")
        if line.startswith("SB\t") and len(a) == 4:
            d[a[1]] = (int(a[2]), int(a[3]))
        elif line.strip():
            p = line.split()
            d[p[0]] = tuple(int(x) for x in p[1:])
    return d


def parse_drc(text):
    return collections.Counter(m.groups() for m in _DRC.finditer(text))


def gate_diff(before, after, log, layer=STRAP_LAYER):
    """Pure function: reasons (list of str) why the before/after census is not the trim and nothing else."""
    reasons = []
    straps, vias = log["straps"], log["vias"]
    diff = {k: (before.get(k), after.get(k)) for k in set(before) | set(after) if before.get(k) != after.get(k)}
    for k in sorted(diff):
        if not k.startswith(PG_NET + "/"):
            reasons.append("unexpected_change %s" % k)
    zero = (0, 0)
    via_keys = [k for k in diff if "/VIA" in k]
    m5_keys = [k for k in diff if k.endswith("/" + layer)]
    dv = sum((diff[k][0] or zero)[0] - (diff[k][1] or zero)[0] for k in via_keys)
    dvs = sum((diff[k][0] or zero)[1] - (diff[k][1] or zero)[1] for k in via_keys)
    if dv != len(vias):
        reasons.append("via_count_delta %d != logged %d" % (dv, len(vias)))
    if dvs != sum(sum(v) for v in vias):
        reasons.append("via_coord_sum_mismatch")
    dm = sum((diff[k][1] or zero)[0] - (diff[k][0] or zero)[0] for k in m5_keys)
    dms = sum((diff[k][1] or zero)[1] - (diff[k][0] or zero)[1] for k in m5_keys)
    if dm != 0:
        reasons.append("m5_count_changed %d" % dm)
    want = sum(s[4] - s[1] for s in straps)          # each logged strap start moves from its old yMin to the logged new one
    if dms != want:
        reasons.append("m5_sum_delta %d != %d" % (dms, want))
    if not straps and m5_keys:
        reasons.append("m5_changed_without_strap")
    for key in ("INST", "NETS"):
        if before.get(key) != after.get(key):
            reasons.append("%s_changed %s -> %s" % (key, before.get(key), after.get(key)))
    return reasons


def gate_dir(work, mode="post", margin=MARGIN_DBU):
    W = Path(work)

    def rd(name):
        try:
            return (W / name).read_text()
        except OSError:
            return None

    g = dict(schema=SCHEMA, unit=W.name, mode=mode, reasons=[])
    r = g["reasons"]
    tl = rd("trim.log")
    if tl is None:
        r.append("trim_log_missing")
        log = dict(sites=None, vias=[], straps=[], via_sites=[], strap_sites=[], unmatched=[], done=None)
    else:
        log = parse_trim_log(tl)
        if log["done"] is None:
            r.append("trim_not_finished")
        if log["unmatched"]:
            r.append("sites_unmatched %s" % ",".join(log["unmatched"]))
        if log["done"] and log["done"][2] != log["sites"]:
            r.append("sites_count_mismatch")
        if mode == "post":
            # every site lies under a destroyed via AND a moved strap, and there are no more vias than sites (Tcl: one
            # site per line, so this is exactly one via per site; python: a box may credit several, `sites K,L`)
            n = log["sites"] or 0
            if len(log["via_sites"]) != len(log["vias"]) or len(log["strap_sites"]) != len(log["straps"]):
                r.append("cand_site_parse_mismatch")
            if len(log["vias"]) > n:
                r.append("vias %d > sites %d" % (len(log["vias"]), n))
            for kind in ("via", "strap"):
                got = {k for ks in log[kind + "_sites"] for k in ks}
                miss = sorted(set(range(n)) - got)
                if miss:
                    r.append("%s_site_cover_missing %s" % (kind, ",".join(map(str, miss[:20]))))
                if got - set(range(n)):
                    r.append("%s_site_out_of_range" % kind)
        if mode == "post" and len(log["straps"]) != len(log["vias"]):
            # pv_v6e: destroying the VIA56 alone left all 7 shorts; the strap start must move too
            r.append("via_only_or_strap_missing straps %d vias %d" % (len(log["straps"]), len(log["vias"])))
        if mode == "pre" and not (log["vias"] or log["straps"]):
            r.append("pre_route_trim_changed_nothing")
    g.update(sites=log["sites"], vias_destroyed=len(log["vias"]), straps_recreated=len(log["straps"]))
    sb, sa = rd("stats_before.txt"), rd("stats_after.txt")
    if sb is None or sa is None:
        r.append("stats_missing")
    else:
        dr = gate_diff(parse_stats(sb), parse_stats(sa), log)
        g["diff_ok"] = not dr
        r.extend(dr)
    pg = rd("pg_conn.log") or ""
    v = re.findall(r"PGCHK VERDICT.*", pg)
    g["pg"] = v[-1] if v else None
    if not v or "PASS" not in v[-1]:
        r.append("pg_not_pass")
    if mode == "post":
        ss = rd("short_scan2.json")
        if ss is None:
            r.append("scan_missing")
        else:
            try:
                s = json.loads(ss)
            except ValueError:
                s = None
            if not isinstance(s, dict):
                r.append("scan_unreadable")
            else:
                g["shorts"] = s.get("shorts")
                if s.get("shorts") != 0:
                    r.append("shorts %s" % s.get("shorts"))
        db, da = rd("drc_before.rpt"), rd("drc_after.rpt")
        if db is None or da is None:
            r.append("drc_missing")
        else:
            rb, ra = parse_drc(db), parse_drc(da)
            new = ra - rb
            g.update(drc_before=sum(rb.values()), drc_after=sum(ra.values()), drc_new=sum(new.values()),
                     drc_removed=sum((rb - ra).values()), drc_new_rows=[list(k) for k in list(new)[:20]])
            if new:
                r.append("drc_new_rows %d" % sum(new.values()))
    g["GATE"] = "PASS" if not r else "FAIL"
    (W / "gate.json").write_text(json.dumps(g, indent=1) + "\n")
    return g


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("plan")
    p.add_argument("dir")
    p.add_argument("--scan-json")
    p.add_argument("--band", action="append", default=[], help="Y0:Y1 in um, repeatable (pre-route)")
    p.add_argument("--mode", choices=("post", "pre"))
    p.add_argument("--db")
    p.add_argument("--image", default=IMAGE)
    p.add_argument("--engine", choices=ENGINES, default=DEFAULT_ENGINE,
                   help="python (default; issue #14) or tcl (the original per-object Tcl walk)")
    g = sp.add_parser("gate")
    g.add_argument("dir")
    g.add_argument("--mode", choices=("post", "pre"), default="post")
    a = ap.parse_args(argv)
    if a.cmd == "plan":
        if bool(a.scan_json) == bool(a.band):
            ap.error("give exactly one of --scan-json or --band")
        mode = a.mode or ("post" if a.scan_json else "pre")
        if a.scan_json:
            sites = sites_from_scan(json.loads(Path(a.scan_json).read_text()))
        else:
            sites = band_sites(a.band)
        if not sites:
            print("PG_STRAP_TRIM no sites: nothing to trim (shorts 0)")
            return 2
        print("PG_STRAP_TRIM plan", mode, len(sites), "sites ->", ", ".join(plan(a.dir, sites, mode, a.db, a.image, engine=a.engine)))
        return 0
    res = gate_dir(a.dir, a.mode)
    print("GATE", res["GATE"], json.dumps({k: v for k, v in res.items() if k != "drc_new_rows"}))
    return 0 if res["GATE"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
