#!/usr/bin/env python3
"""clock_free_bays.py -- per-type map of the places where a die clock cell fits on a block's ROUTED layout (DIE-INTEG CLKBAY,
METHODOLOGY 12.2a: infra island = top-owned placement hole + M9->M1 via stack).  Report / plan input only: the DEF or ODB
is read, never written.

  clock_free_bays.py map --def 6_final.def[.gz|.zst] --type T --lef-dir DIR [--macro-lef F ...] [--plan PLAN.json] --out MAP.json[.gz]
  clock_free_bays.py map --odb 6_final.odb --type T [--plan PLAN.json] --out MAP   (preferred: temporary DEF, masters and
                                                           vias from the database, with OpenROAD in --image)
  clock_free_bays.py show MAP.json[.gz]

FOOTPRINT ASSUMPTION (criterion "stack", the default; proof of the assumption is separate, see ot_clock_bay_proof):
  * die clock cell body 1.62 x 0.27 um (BUFx24 / CKINVDCx16 asap7 7.5T), lower-left on a placement site of one row;
  * "placement free": no non-filler standard cell, macro or tap cell under the body (FILLER* / DECAP* count as removable);
  * no block SIGNAL metal on M1 / M2 anywhere over the body (the cell's own M1 pins and the landing of its stack), and no
    M1 / M2 PG stripe (followpin rails are the die cell's own supply and are not blockage).  DEF PLACEMENT blockages are
    the block build's own constraints and are ignored; routing OBSTRUCTIONS (BLOCKAGES - LAYER) on M2-M7 count as metal
    (signed views carry die-reserved tracks that way).  M1 obstructions and M8 / M9 ones (die-owned track reservations:
    the landing picks a free die track) are not column blockers.  GIVE THE DATABASE (--odb): a kit's 6_final.def may not
    carry the database's obstructions (hd_tile: 9,157 in the ODB, none in the DEF);
  * at least COLUMNS (2: input pin A and output pin Y) non-overlapping via-stack columns of COL_W x COL_H (0.162 x 0.180 um)
    inside the body that hold no block signal metal on M1-M14 and no block PG metal on M3-M14 (R22 12-08: the die clock
    reaches M13 / M14, so the whole column is proven; routing obstructions on M8 and above stay die-owned reservations).
  Criterion "pins" (12-08, the map side of die_real_block_check RULE=column; give --odb and --cells): "stack" AND, for
  every named die cell master in the row's orientation, both x mirrors, a COL_W x COL_H column centred ON each signal pin
  that is clear of block metal and vias (and of the M2 followpin rails), pins not sharing a column, searched in the gate's
  own order (column_for).  Two clear columns anywhere in the body ("stack") do not imply this.
  Other criteria: "place" (placement only), "low" (placement + M1/M2), "full" (placement + nothing on M1-M14 over the body).
  The raster is 54 x 45 nm; any overlap marks a pixel (conservative).  Wire widths are the asap7 1x defaults, or the DEF
  NONDEFAULTRULES width on nets that name a rule.

MAP schema ot_clock_bay_map/1: type frame = DEF frame (DIEAREA must equal the plan outline when --plan is given).
  rows: [[y_nm, row_orient ("N" | "FS"), [[x_first_nm, x_last_nm], ...], [[dy_nm, [[cx_first, cx_last], ...]], ...]]] --
  inclusive runs of legal lower-left x, step site_nm; then (criterion stack) runs, step raster x, of the clear via columns at
  height dy inside those bodies.
BayMap (this module) answers free(x, y) / candidates near a point; it needs no numpy.
"""
import argparse
import array
import bisect
import glob
import gzip
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SCHEMA = "ot_clock_bay_map/1"
PX, PY, ROW, SITE = 54, 45, 270, 54            # nm
BODY_W, BODY_H = 1620, 270
COL_W, COL_H, COLUMNS = 3, 4, 2                # pixels: 0.162 x 0.180 um, two columns (A and Y)
NC, MAC, S12, SUP, PGUP, TAP, PG12, S8, PG8 = 1, 2, 4, 8, 16, 32, 64, 128, 256
PLACE_BITS = NC | MAC | TAP
CRITERIA = ("place", "low", "stack", "full", "pins")
PIN_COL_W, PIN_COL_H, RAIL_HALF = 162, 180, 9    # nm; die_real_block_check COL_W / COL_H; M2 followpin rail half width
WIDTH = {"M1": 18, "M2": 18, "M3": 18, "M4": 24, "M5": 24, "M6": 32, "M7": 32, "M8": 40, "M9": 40, "M10": 40, "M11": 40, "M12": 40, "M13": 360, "M14": 360, "Pad": 40}
FILLER = ("FILLER", "DECAP")
IMAGE = "openroad/orfs:asap7lock"
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def open_text(path):
    p = str(path)
    if p.endswith(".gz"):
        return gzip.open(p, "rt", errors="replace")
    if p.endswith(".zst"):
        proc = subprocess.Popen(["zstd", "-dcq", p], stdout=subprocess.PIPE)
        return io.TextIOWrapper(proc.stdout, errors="replace")
    return open(p, errors="replace", buffering=1 << 22)


def read_lef_sizes(files):
    """{macro: (w_nm, h_nm)}, {macro: class}"""
    size, cls = {}, {}
    for f in files:
        m = None
        for ln in open(f, errors="replace"):
            s = ln.split()
            if not s:
                continue
            if s[0] == "MACRO":
                m = s[1]
            elif s[0] == "CLASS" and m:
                cls[m] = s[1]
            elif s[0] == "SIZE" and m:
                size[m] = (round(float(s[1]) * 1000), round(float(s[3]) * 1000))
    return size, cls


def read_lef_vias(files):
    vias = {}
    for f in files:
        v = ly = None
        for ln in open(f, errors="replace"):
            s = ln.split()
            if not s:
                continue
            if s[0] == "VIA" and v is None and len(s) > 1:
                v = s[1]
                vias[v] = []
            elif v and s[0] == "LAYER":
                ly = s[1]
            elif v and s[0] == "RECT" and ly and ly[0] == "M":
                vias[v].append((ly,) + tuple(round(float(x) * 1000) for x in s[1:5]))
            elif v and s[0] == "END" and len(s) > 1 and s[1] == v:
                v = None
    return vias


def layer_bit(layer, pg, follow=False):
    n = int(layer[1:]) if layer[1:].isdigit() else 15
    if n >= 15:                                  # Pad: above the die clock's own layers
        return 0
    if pg:
        if n <= 2:
            return 0 if follow else PG12
        return PG8 if n == 8 else PGUP
    return S12 if n <= 2 else (S8 if n == 8 else SUP)


_TOK = re.compile(r"\(\s*(-?\d+|\*)\s+(-?\d+|\*)(?:\s+(-?\d+))?\s*\)|RECT\s*\(\s*(-?\d+)\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)\s*\)"
                  r"|DO\s+(\d+)\s+BY\s+(\d+)\s+STEP\s+(\d+)\s+(\d+)|(\S+)")
_COMP = re.compile(r"^\s*-\s+(\S+)\s+(\S+).*?\+\s*(?:PLACED|FIXED|COVER)\s*\(\s*(-?\d+)\s+(-?\d+)\s*\)\s*(\S+)")
_SKIP = ("+", ";", "N", "S", "E", "W", "FN", "FS", "FE", "FW", "VIRTUAL", "MASK")


_FLUSHING = None                               # the Occupancy whose raster the flush workers write (set before they fork)
NET_CHUNK = 20000                              # lines of a NETS / SPECIALNETS chunk handed to one worker


def _flush_range(rng):
    _FLUSHING._flush_range(*rng)


def _net_chunk(lines, sec, st):
    """worker: parse a chunk of net lines (it starts at a net) -> (deferred rectangles, segments, vias, unknown vias)"""
    occ = Occupancy({}, {}, st["vias"])
    occ.NX, occ.NY, occ.rules, occ._q = st["NX"], st["NY"], st["rules"], {}
    for s in lines:
        occ._net_line(s, sec)
    return occ._q, occ.stats["segments"], occ.stats["vias"], occ.unknown_vias


class Occupancy:
    """Streaming DEF -> bit raster of block occupancy (numpy)."""

    def __init__(self, size, cls, vias):
        import numpy as np
        self.np = np
        self.size, self.cls, self.vias = size, cls, dict(vias)
        self.M = None
        self.rows, self.die = [], None
        self.missing, self.unknown_vias, self.stats = {}, {}, dict(cells=0, fillers=0, macros=0, tapcells=0, segments=0, vias=0, obstructions=0)
        self.rules = {}
        self.defer = True                   # False: mark the raster at once (the reference path the tests compare with)
        self.shared = False                 # the raster lives in shared memory (set with jobs > 1, before the DIEAREA line)
        self.jobs = 1                       # worker processes for the NETS / SPECIALNETS sections (1: this process)
        self._q = None                      # deferred rectangles {bit: array('i') of i0 i1 j0 j1}, applied by flush()
        self._rule = None

    def mark(self, x0, y0, x1, y1, bit):
        i0, i1 = max(0, x0 // PX), min(self.NX, -(-x1 // PX))
        j0, j1 = max(0, y0 // PY), min(self.NY, -(-y1 // PY))
        if bit and i1 > i0 and j1 > j0:
            if self._q is None:
                self.M[j0:j1, i0:i1] |= bit
            else:
                q = self._q.get(bit)
                if q is None:
                    q = self._q[bit] = array.array("i")
                q.extend((i0, i1, j0, j1))

    def flush(self, band=512):
        """apply the deferred rectangles: M |= bit over every rectangle (OR: the order does not matter).  With jobs > 1 the row range is
        split over forked workers that write their own rows of the shared raster"""
        global _FLUSHING
        if self.jobs > 1 and self.shared:
            import concurrent.futures as cf
            import multiprocessing as mp
            _FLUSHING = self
            step = band * max(1, -(-self.NY // (band * self.jobs * 2)))
            ranges = [(r, min(self.NY, r + step)) for r in range(0, self.NY, step)]
            with cf.ProcessPoolExecutor(self.jobs, mp_context=mp.get_context("fork")) as ex:
                list(ex.map(_flush_range, ranges))
            _FLUSHING = None
        else:
            self._flush_range(0, self.NY, band)
        self._q = {}

    def _flush_range(self, ra, rb, band=512, chunk=4_000_000):
        """rows [ra, rb): per rectangle its pixel rows; per row band a start / stop count per row and a running sum along the row"""
        np = self.np
        W = self.NX + 1
        for bit, q in sorted((self._q or {}).items()):
            a = np.frombuffer(q, dtype=np.int32).reshape(-1, 4)
            sel = np.flatnonzero((a[:, 2] < rb) & (a[:, 3] > ra))
            for c0 in range(0, len(sel), chunk):
                r = a[sel[c0:c0 + chunk]].astype(np.int64)
                i0, i1 = r[:, 0], r[:, 1]
                j0, j1 = np.maximum(r[:, 2], ra), np.minimum(r[:, 3], rb)
                h = j1 - j0
                cs = np.cumsum(h) - h
                rep = np.repeat(np.arange(len(h)), h)
                rows = j0[rep] + (np.arange(int(h.sum())) - cs[rep])
                x0, x1 = i0[rep], i1[rep]
                order = np.argsort(rows // band, kind="stable")
                rows, x0, x1 = rows[order], x0[order], x1[order]
                bands = rows // band
                cut = np.flatnonzero(np.diff(bands)) + 1
                for lo, hi in zip(np.r_[0, cut], np.r_[cut, len(rows)]):
                    r0 = int(bands[lo]) * band
                    r1 = min(self.NY, r0 + band)
                    rr = rows[lo:hi] - r0
                    n = (r1 - r0) * W
                    d = np.bincount(rr * W + x0[lo:hi], minlength=n) - np.bincount(rr * W + x1[lo:hi], minlength=n)
                    cov = d.reshape(r1 - r0, W).cumsum(axis=1, dtype=np.int32)[:, :self.NX] > 0
                    self.M[r0:r1][cov] |= bit

    def via(self, name, x, y, pg):
        v = self.vias.get(name)
        if v is None:
            self.unknown_vias[name] = self.unknown_vias.get(name, 0) + 1
            return None
        for ly, a, b, c, d in v:
            self.mark(x + a, y + b, x + c, y + d, layer_bit(ly, pg, follow=pg and ly in ("M1", "M2")))
        return [r[0] for r in v]

    def path(self, text, pg, rule):
        """one wiring path: '<layer> ...' (text after ROUTED / NEW)"""
        p = text.split(None, 1)
        if len(p) < 2:
            return
        layer, rest = p
        follow = "FOLLOWPIN" in rest
        taper = None
        if pg:
            q = rest.split(None, 1)
            width, rest = int(q[0]), (q[1] if len(q) > 1 else "")
            rest = re.sub(r"\+\s*SHAPE\s+\S+", "", rest)
        else:
            width = None
            m = re.match(r"^(TAPERRULE\s+(\S+)|TAPER\b)\s*", rest)
            if m:
                taper = m.group(2) or ""
                rest = rest[m.end():]
            rest = re.sub(r"STYLE\s+\d+", "", rest)
        use_rule = rule if taper is None else (taper or None)
        last = lastvia = None
        for g in _TOK.finditer(rest):
            if g.group(1) is not None:
                x = last[0] if g.group(1) == "*" else int(g.group(1))
                y = last[1] if g.group(2) == "*" else int(g.group(2))
                if last is not None and (x, y) != last:
                    w = width if pg else self.rules.get(use_rule, {}).get(layer, WIDTH.get(layer, 40))
                    h = w // 2
                    e = 0 if pg else h
                    lx, ly = last
                    b = layer_bit(layer, pg, follow)
                    if y == ly:
                        self.mark(min(x, lx) - e, y - h, max(x, lx) + e, y + h, b)
                    elif x == lx:
                        self.mark(x - h, min(y, ly) - e, x + h, max(y, ly) + e, b)
                    else:
                        self.mark(min(x, lx) - h, min(y, ly) - h, max(x, lx) + h, max(y, ly) + h, b)
                    self.stats["segments"] += 1
                last = (x, y)
            elif g.group(4) is not None:
                a, b, c, d = (int(g.group(i)) for i in range(4, 8))
                self.mark(last[0] + a, last[1] + b, last[0] + c, last[1] + d, layer_bit(layer, pg))
            elif g.group(8) is not None:
                nx, ny, sx, sy = (int(g.group(i)) for i in range(8, 12))
                if lastvia:
                    for i in range(nx):
                        for j in range(ny):
                            if i or j:
                                self.via(lastvia, last[0] + i * sx, last[1] + j * sy, pg)
            else:
                t = g.group(12)
                if t in _SKIP or t.isdigit() or last is None:
                    continue
                layers = self.via(t, last[0], last[1], pg)
                self.stats["vias"] += 1
                lastvia = t
                if layers and layer in layers:
                    other = [l for l in layers if l != layer]
                    if other:
                        layer = other[0]

    def _net_line(self, s, sec):
        """one line of a NETS / SPECIALNETS section"""
        pg = sec == "SPECIALNETS"
        if s.startswith("- "):
            self._rule = None
        m = re.search(r"\+\s*NONDEFAULTRULE\s+(\S+)", s)
        if m:
            self._rule = m.group(1)
        for kw in ("+ ROUTED ", "+ FIXED ", "+ COVER ", "NEW ", "+ SHIELD "):
            if s.startswith(kw):
                body = s[len(kw):]
                if kw == "+ SHIELD ":
                    body = body.split(None, 1)[1]
                body = body.rstrip()
                if body.endswith(";"):
                    body = body[:-1]
                body = re.split(r"\s\+\s(?!SHAPE|MASK)", body)[0]
                self.path(body, pg, self._rule)
                break

    def _worker_state(self):
        return dict(vias=self.vias, rules=self.rules, NX=self.NX, NY=self.NY)

    def _absorb(self, res):
        """merge what a worker marked: deferred rectangles, counters, unknown vias"""
        q, segs, vias, unknown = res
        for bit, arr in q.items():
            mine = self._q.get(bit)
            if mine is None:
                self._q[bit] = arr
            else:
                mine.extend(arr)
        self.stats["segments"] += segs
        self.stats["vias"] += vias
        for k, v in unknown.items():
            self.unknown_vias[k] = self.unknown_vias.get(k, 0) + v

    def parse(self, f):
        sec, buf, rule, units = None, "", None, 1000
        pool, chunk, pend = None, [], []
        if self.jobs > 1:
            if not self.defer:
                raise SystemExit("parallel parse needs the deferred raster")
            import concurrent.futures as cf
            import multiprocessing as mp
            pool = cf.ProcessPoolExecutor(self.jobs, mp_context=mp.get_context("fork"))
        try:
            self._parse(f, pool, chunk, pend)
        finally:
            if pool is not None:
                pool.shutdown(cancel_futures=True)

    def _parse(self, f, pool, chunk, pend):
        sec, buf, rule, units = None, "", None, 1000
        for ln in f:
            s = ln.strip()
            if sec is None:
                if s.startswith("UNITS DISTANCE MICRONS"):
                    units = int(s.split()[3])
                    if units != 1000:
                        raise SystemExit(f"DEF units {units} per um: only 1000 is supported")
                elif s.startswith("DIEAREA"):
                    v = [int(x) for x in re.findall(r"-?\d+", s)]
                    if min(v) < 0:
                        raise SystemExit("DIEAREA with negative coordinates")
                    self.die = (max(v[0::2]), max(v[1::2]))
                    self.NX, self.NY = self.die[0] // PX + 1, self.die[1] // PY + 1
                    if self.jobs > 1 and self.defer:
                        import mmap
                        self._mm = mmap.mmap(-1, self.NX * self.NY * 2)
                        self.M = self.np.frombuffer(self._mm, dtype=self.np.uint16).reshape(self.NY, self.NX)
                        self.shared = True
                    else:
                        self.M = self.np.zeros((self.NY, self.NX), self.np.uint16)
                    self._q = {} if self.defer else None
                elif s.startswith("ROW "):
                    q = s.split()
                    self.rows.append((int(q[3]), int(q[4]), q[5], int(q[7])))
                else:
                    q = s.split()
                    if q and q[0] in ("VIAS", "COMPONENTS", "PINS", "BLOCKAGES", "SPECIALNETS", "NETS", "NONDEFAULTRULES", "REGIONS", "GROUPS"):
                        sec, buf, rule = q[0], "", None
                continue
            if s.startswith("END " + sec):
                if pool is not None and sec in ("SPECIALNETS", "NETS"):
                    if chunk:
                        pend.append(pool.submit(_net_chunk, chunk, sec, self._worker_state()))
                        chunk = []
                    for fu in pend:
                        self._absorb(fu.result())
                    pend = []
                sec = None
                continue
            if sec == "COMPONENTS":
                buf += " " + s
                if not s.endswith(";"):
                    continue
                g = _COMP.match(buf)
                unplaced = g is None
                name_m = buf.split()
                buf = ""
                if unplaced:
                    if "UNPLACED" in name_m:
                        raise SystemExit(f"unplaced component {name_m[1]}")
                    continue
                _, mst, x, y, o = g.groups()
                x, y = int(x), int(y)
                if mst.startswith(FILLER):
                    self.stats["fillers"] += 1
                    continue
                sz = self.size.get(mst)
                if sz is None:
                    self.missing[mst] = self.missing.get(mst, 0) + 1
                    continue
                w, h = sz
                if o in ("E", "W", "FE", "FW"):
                    w, h = h, w
                if mst.startswith("TAPCELL"):
                    bit, key = TAP, "tapcells"
                elif self.cls.get(mst) == "BLOCK" or h > ROW:
                    bit, key = MAC, "macros"
                else:
                    bit, key = NC, "cells"
                self.stats[key] += 1
                self.mark(x, y, x + w, y + h, bit)
            elif sec == "NONDEFAULTRULES":
                buf += " " + s
                if not s.endswith(";"):
                    continue
                q = buf.split()
                self.rules[q[1]] = {l: int(w) for l, w in re.findall(r"LAYER\s+(\S+)\s+WIDTH\s+(\d+)", buf)}
                buf = ""
            elif sec == "VIAS":
                buf += " " + s
                if not s.endswith(";"):
                    continue
                name = buf.split()[1]
                rs = [(l, int(a), int(b), int(c), int(d)) for l, a, b, c, d in
                      re.findall(r"RECT\s+(M\d)\s*\(\s*(-?\d+)\s+(-?\d+)\s*\)\s*\(\s*(-?\d+)\s+(-?\d+)\s*\)", buf)]
                if not rs and "VIARULE" in buf:
                    def g(k, n):
                        return [int(v) for v in re.search(k + r"\s+" + r"\s+".join([r"(-?\d+)"] * n), buf).groups()]
                    cx, cy = g("CUTSIZE", 2)
                    sx, sy = g("CUTSPACING", 2)
                    enc = g("ENCLOSURE", 4)
                    nr, nc = g("ROWCOL", 2) if "ROWCOL" in buf else (1, 1)
                    ls = re.search(r"LAYERS\s+(\S+)\s+(\S+)\s+(\S+)", buf).groups()
                    for l, ex, ey in ((ls[0], enc[0], enc[1]), (ls[2], enc[2], enc[3])):
                        w, h = nc * cx + (nc - 1) * sx + 2 * ex, nr * cy + (nr - 1) * sy + 2 * ey
                        rs.append((l, -(w // 2), -(h // 2), w - w // 2, h - h // 2))
                self.vias[name] = rs
                buf = ""
            elif sec == "BLOCKAGES":
                buf += " " + s
                if not s.endswith(";"):
                    continue
                m = re.search(r"-\s+LAYER\s+(M\d)\b", buf)
                if m and m.group(1) not in ("M1", "M8", "M9"):
                    bit = SUP if m.group(1) != "M2" else S12
                    for g in re.finditer(r"RECT\s*\(\s*(-?\d+)\s+(-?\d+)\s*\)\s*\(\s*(-?\d+)\s+(-?\d+)\s*\)", buf):
                        self.mark(*(int(v) for v in g.groups()), bit)
                    self.stats["obstructions"] += 1
                buf = ""
            elif sec == "PINS":
                buf += " " + s
                if not s.endswith(";"):
                    continue
                pg = "USE POWER" in buf or "USE GROUND" in buf
                for port in buf.split("+ PORT"):
                    pl = re.search(r"(?:PLACED|FIXED|COVER)\s*\(\s*(-?\d+)\s+(-?\d+)\s*\)\s*(\S+)", port)
                    if not pl:
                        continue
                    x, y, o = int(pl.group(1)), int(pl.group(2)), pl.group(3)
                    for l, a, b, c, d in re.findall(r"LAYER\s+(\S+)[^(]*\(\s*(-?\d+)\s+(-?\d+)\s*\)\s*\(\s*(-?\d+)\s+(-?\d+)\s*\)", port):
                        a, b, c, d = int(a), int(b), int(c), int(d)
                        pts = [_orient(o, a, b), _orient(o, c, d)]
                        self.mark(x + min(p[0] for p in pts), y + min(p[1] for p in pts),
                                  x + max(p[0] for p in pts), y + max(p[1] for p in pts), layer_bit(l, pg))
                buf = ""
            elif sec in ("SPECIALNETS", "NETS"):
                if pool is None:
                    self._net_line(s, sec)
                else:
                    # a chunk starts at a net ('- name'): the NDR rule of a net never crosses a chunk
                    if s.startswith("- ") and len(chunk) >= NET_CHUNK:
                        pend.append(pool.submit(_net_chunk, chunk, sec, self._worker_state()))
                        chunk = []
                        while len(pend) > 2 * self.jobs:
                            self._absorb(pend.pop(0).result())
                    chunk.append(s)
        if self.M is None or not self.rows:
            raise SystemExit("DEF has no DIEAREA / ROW: not a block layout")
        if self._q is not None:
            self.flush()
        self._q = None
        if self.missing:
            raise SystemExit(f"masters without a LEF size (pass --macro-lef): {sorted(self.missing)[:20]}")
        if self.unknown_vias:
            raise SystemExit(f"vias without a definition: {sorted(self.unknown_vias)[:20]}")

    # ------------------------------------------------------------ bays
    def free_rows(self, criterion="stack", col_w=COL_W, col_h=COL_H, columns=COLUMNS, body_w=BODY_W, cols=None, cells=None):
        """-> [(y_nm, orient, numpy array of legal lower-left x in nm)] for a body_w-wide cell.  cols (dict, criterion
        stack): filled with {y_nm: [(dy_px, numpy array of clear-column lower-left x in nm)]}"""
        if criterion not in CRITERIA:
            raise ValueError(f"criterion {criterion!r}: one of {CRITERIA}")
        np = self.np
        pins = criterion == "pins"
        if pins:
            if not cells:
                raise ValueError("criterion pins needs the die cell masters' pin shapes (--odb with --cells)")
            wide = {n: c["width_nm"] for n, c in cells.items() if c["width_nm"] > body_w}
            if wide:
                raise ValueError(f"die cells wider than the {body_w} nm body: {wide}")
            blk_all = (self.M & (S12 | SUP | S8 | PGUP | PG12 | PG8)) != 0
            criterion = "stack"
        rpx, wp = ROW // PY, body_w // PX

        def anyw(v, w):
            c = np.concatenate(([0], np.cumsum(v, dtype=np.int32)))
            return (c[w:] - c[:-w]) > 0
        by_y = {}
        for x, y, o, n in self.rows:
            by_y.setdefault(y, (o, []))[1].append((x, n))
        out = []
        for y in sorted(by_y):
            o, spans = by_y[y]
            if y % PY or any(x % PX for x, _ in spans):
                raise SystemExit(f"row at y {y} off the {PX} x {PY} nm raster")
            band = self.M[y // PY: y // PY + rpx]
            if band.shape[0] < rpx or self.NX < wp:
                continue
            col = np.bitwise_or.reduce(band, axis=0)
            inrow = np.zeros(self.NX, bool)
            for x, n in spans:
                inrow[x // PX:(x + n * SITE) // PX] = True
            ok = ~anyw(((col & PLACE_BITS) != 0) | ~inrow, wp)
            if criterion != "place":
                ok &= ~anyw((col & (S12 | PG12)) != 0, wp)
            if criterion == "full":
                ok &= ~anyw((col & (SUP | S8 | PGUP | PG8)) != 0, wp)
            if criterion == "stack" and ok.any():
                blk = (band & (S12 | SUP | S8 | PGUP | PG12 | PG8)) != 0
                clear = np.zeros(self.NX - col_w + 1, bool)
                for dy in range(rpx - col_h + 1):
                    here = ~anyw(blk[dy:dy + col_h].any(axis=0), col_w)
                    clear |= here
                    if cols is not None:
                        cols.setdefault(y, []).append((dy, np.flatnonzero(here) * PX))
                pos = np.flatnonzero(clear)
                cand = np.flatnonzero(ok)
                good = np.zeros(len(cand), bool)
                if len(pos):
                    cur = cand.copy()
                    alive = np.ones(len(cand), bool)
                    for _ in range(columns):                     # greedy: next clear column at or after cur
                        i = np.searchsorted(pos, cur)
                        alive &= i < len(pos)
                        first = pos[np.minimum(i, len(pos) - 1)]
                        alive &= first <= cand + wp - col_w
                        cur = first + col_w
                    good = alive
                ok = np.zeros_like(ok)
                ok[cand[good]] = True
            if pins and ok.any():
                cand = np.flatnonzero(ok)
                ok = np.zeros_like(ok)
                ok[cand[pin_ok(np, blk_all, y, cand, cells, o)]] = True
            xs = np.flatnonzero(ok) * PX
            out.append((y, o, xs))
        return out


def pin_candidates(rects, w, row_orient, mirror):
    """column centres of one pin in the cell's placed frame, in die_real_block_check.column_for order, rail-clear only"""
    out = []
    for x0, y0, x1, y1 in rects:
        if mirror:
            x0, x1 = w - x1, w - x0
        if row_orient == "FS":
            y0, y1 = ROW - y1, ROW - y0
        xs = list(range(x0, x1 + 1, 27)) + [(x0 + x1) // 2]
        ys = list(range(y0, y1 + 1, 45)) + [(y0 + y1) // 2]
        out += [(cx, cy) for cy in ys for cx in xs
                if cy - PIN_COL_H // 2 >= RAIL_HALF and cy + PIN_COL_H // 2 <= ROW - RAIL_HALF]
    return list(dict.fromkeys(out))


def pin_ok(np, blk, y, xs_px, cells, row_orient):
    """blk: bool raster [j, i] of block metal; xs_px: candidate lower-left raster columns of row y -> bool array: every
    cell (both x mirrors) gets a clear, unshared column on each signal pin, chosen greedily as the gate does"""
    NY, NX = blk.shape
    ok = np.ones(len(xs_px), bool)
    cache = {}

    def clear(dx, dy):
        j0, j1 = (y + dy - PIN_COL_H // 2) // PY, -(-(y + dy + PIN_COL_H // 2) // PY)
        a, b = (dx - PIN_COL_W // 2) // PX, -(-(dx + PIN_COL_W // 2) // PX)
        if j0 < 0 or j1 > NY:
            return np.zeros(len(xs_px), bool)
        c = cache.get((j0, j1))
        if c is None:
            c = cache[(j0, j1)] = np.concatenate(([0], np.cumsum(blk[j0:j1].any(axis=0), dtype=np.int32)))
        lo, hi = xs_px + a, xs_px + b
        inside = (lo >= 0) & (hi <= NX)
        return inside & (c[np.clip(hi, 0, NX)] - c[np.clip(lo, 0, NX)] == 0)

    for name in sorted(cells):
        w, pins = cells[name]["width_nm"], cells[name]["pins"]
        for mirror in (False, True):
            taken = []                                       # per earlier pin: (candidates, chosen index per position)
            for term, rects in pins:
                cands = pin_candidates(rects, w, row_orient, mirror)
                if term in cells[name].get("local", ()):             # a net between neighbours (M1/M2 inside the body): it needs an access
                    anyc = np.zeros(len(xs_px), bool)                # point on the pin that block metal does not cover, but it neither takes
                    for dx, dy in cands:                             # a column nor is excluded by another pin's column.  Block metal on any
                        anyc |= clear(dx, dy)                        # layer counts here (blk): stricter than the M1/M2 route proof needs
                    ok &= anyc
                    continue
                chosen = np.full(len(xs_px), -1, np.int32)
                for k, (dx, dy) in enumerate(cands):
                    free = (chosen < 0) & ok
                    if not free.any():
                        break
                    free &= clear(dx, dy)
                    for prev, pick in taken:
                        hit = np.array([abs(dx - px) < PIN_COL_W and abs(dy - py) < PIN_COL_H for px, py in prev] + [False])
                        free &= ~hit[pick]
                    chosen[free] = k
                ok &= chosen >= 0
                taken.append((cands, chosen))
    return ok


def _orient(o, x, y):
    return {"N": (x, y), "S": (-x, -y), "W": (-y, x), "E": (y, -x),
            "FN": (-x, y), "FS": (x, -y), "FW": (y, x), "FE": (-y, -x)}[o]


def runs(xs, step=SITE):
    out = []
    for v in xs:
        v = int(v)
        if out and v - out[-1][1] == step:
            out[-1][1] = v
        else:
            out.append([v, v])
    return out


def write_json(path, obj):
    data = json.dumps(obj, separators=(",", ":")) + "\n"
    if str(path).endswith(".gz"):
        with gzip.open(path, "wt") as fh:
            fh.write(data)
    else:
        Path(path).write_text(data)


def load_json(path):
    if str(path).endswith(".gz"):
        with gzip.open(path, "rt") as fh:
            return json.load(fh)
    return json.loads(Path(path).read_text())


class BayMap:
    """Legal die-clock-cell lower-left positions of one type, type frame, nm."""

    def __init__(self, d, path=None):
        if d.get("schema") != SCHEMA:
            raise ValueError(f"{path}: not a {SCHEMA}")
        self.d, self.path = d, path
        self.type, self.site, self.body = d["type"], int(d["site_nm"]), tuple(d["body_nm"])
        self.outline = tuple(d["outline_nm"])
        self.rows = {int(row[0]): (row[1], row[2], [a for a, _ in row[2]]) for row in d["rows"] if row[2]}
        self.cols = {int(row[0]): row[3] for row in d["rows"] if len(row) > 3}
        self.ys = sorted(self.rows)

    def free(self, x, y):
        row = self.rows.get(y)
        if row is None:
            return False
        _, r, starts = row
        k = bisect.bisect_right(starts, x) - 1
        return k >= 0 and x <= r[k][1] and (x - r[k][0]) % self.site == 0

    def columns(self, x, y):
        """clear via columns inside the body of bay (x, y): [(x0, y0, x1, y1)] type frame nm -- metal-free on M2..M8 and on
        the block's routing obstructions M2..M7 in the source database"""
        row = self.cols.get(y)
        if row is None:
            raise ValueError(f"{self.type}: this bay map carries no clear columns (rebuild it with the current tool)")
        cw, ch = self.d["criterion"]["column_nm"]
        out = []
        for dy, rs in row:
            for a, b in rs:
                a = max(a, x)
                a += -(a - x) % self.d["criterion"]["raster_nm"][0]
                while a <= min(b, x + self.body[0] - cw):
                    out.append((a, y + dy, a + cw, y + dy + ch))
                    a += self.d["criterion"]["raster_nm"][0]
        return out

    def two_columns(self, x, y):
        """two non-overlapping clear columns of the bay (the A and the Y stack), left-most and right-most, merged vertically
        when the same x is clear at several heights"""
        by_x = {}
        for a, b, c, d in self.columns(x, y):
            lo, hi = by_x.get(a, (b, d))
            by_x[a] = (min(lo, b), max(hi, d)) if b <= hi and d >= lo else (lo, hi)
        if not by_x:
            return []
        xs = sorted(by_x)
        cw = self.d["criterion"]["column_nm"][0]
        pick = [xs[0]] + ([xs[-1]] if xs[-1] >= xs[0] + cw else [])
        return [(a, by_x[a][0], a + cw, by_x[a][1]) for a in pick]

    def row_candidates(self, y, x, lo=None, hi=None):
        """legal x of row y in order of |x' - x| (generator); lo/hi (DIE-QC2 12-23) bound it to lo <= x' <= hi, so a row whose
        reach window is narrow yields only the sites inside it (the order and the sites are those of the unbounded scan, cut)"""
        _, r, starts = self.rows[y]
        s = self.site
        k = bisect.bisect_right(starts, x) - 1

        def left():
            xl = x if hi is None else min(x, hi)
            kl = bisect.bisect_right(starts, xl) - 1
            for i in range(kl, -1, -1):
                a, b = r[i]
                v = min(b, a + ((xl - a) // s) * s) if xl >= a else a - s
                while v >= a and (lo is None or v >= lo):
                    yield v
                    v -= s
                if lo is not None and v < lo and v >= a:
                    return

        def right():
            xr = x if lo is None else max(x, lo)
            kr = bisect.bisect_right(starts, xr) - 1
            first = lo is not None and lo > x
            for i in range(max(kr, 0), len(r)):
                a, b = r[i]
                if first:      # the first site >= lo (x itself is left of the window)
                    v = a if xr <= a else a + -(-(xr - a) // s) * s
                else:
                    v = a if xr < a else a + ((xr - a) // s + 1) * s
                while v <= b and (hi is None or v <= hi):
                    yield v
                    v += s
                if hi is not None and v > hi:
                    return
        lo_g, hi_g = left(), right()
        p, q = next(lo_g, None), next(hi_g, None)
        while p is not None or q is not None:
            if q is None or (p is not None and x - p <= q - x):
                yield p
                p = next(lo_g, None)
            else:
                yield q
                q = next(hi_g, None)

    def nearest(self, x, y, accept=None, max_um=None, orient=None, window=None):
        """nearest (Manhattan, nm) legal (x, y); accept(x, y) filters; orient restricts the row orientation; window(row_y) ->
        False (no site of the row can qualify: the row is skipped), None (unbounded) or (x_lo, x_hi) nm bounding the row's sites
        (DIE-QC2 12-23: an exact prune from the reach diamonds, the answer is the one of the unbounded scan)"""
        limit = float("inf") if max_um is None else max_um * 1000 + 1e-6
        best, bd = None, limit
        k = bisect.bisect_left(self.ys, y)
        lo, hi = k - 1, k
        while lo >= 0 or hi < len(self.ys):
            dl = y - self.ys[lo] if lo >= 0 else float("inf")
            dh = self.ys[hi] - y if hi < len(self.ys) else float("inf")
            if min(dl, dh) > bd:
                break
            if dl <= dh:
                row, dy = self.ys[lo], dl
                lo -= 1
            else:
                row, dy = self.ys[hi], dh
                hi += 1
            if orient is not None and self.rows[row][0] != orient:
                continue
            w = None if window is None else window(row)
            if w is False:
                continue
            for v in self.row_candidates(row, int(round(x)), *(w or (None, None))):
                d = abs(v - x) + dy
                if d > bd or (best is not None and d >= bd):
                    break
                if accept is None or accept(v, row):
                    best, bd = (v, row), d
                    break
        return best


def load_maps(directory):
    """{type: BayMap} of every *.json[.gz] bay map in a directory; two maps of one type are an error"""
    out = {}
    for f in sorted(glob.glob(str(Path(directory) / "*.json")) + glob.glob(str(Path(directory) / "*.json.gz"))):
        d = load_json(f)
        if not isinstance(d, dict) or d.get("schema") != SCHEMA:
            continue
        if d["type"] in out:
            raise ValueError(f"two bay maps for type {d['type']}: {out[d['type']].path}, {f}")
        out[d["type"]] = BayMap(d, f)
    if not out:
        raise ValueError(f"no {SCHEMA} file in {directory}")
    return out


ODB_DUMP = """import json
import odb
from openroad import Design, Tech
t = Tech(); d = Design(t); d.readDb('/db/@ODB@'); b = d.getBlock(); db = b.getDb()
size, cls, vias = {}, {}, {}
for lib in db.getLibs():
    for m in lib.getMasters():
        size[m.getName()] = [m.getWidth(), m.getHeight()]
        cls[m.getName()] = str(m.getType()).split()[0]
for v in db.getTech().getVias():
    vias[v.getName()] = [[x.getTechLayer().getName(), x.xMin(), x.yMin(), x.xMax(), x.yMax()] for x in v.getBoxes()
                         if x.getTechLayer() is not None and x.getTechLayer().getName().startswith('M')]
assert b.getDbUnitsPerMicron() == 1000
cells = {}
for name in @CELLS@:
    m = db.findMaster(name)
    assert m is not None, 'die cell master not in the database: ' + name
    pins = []
    for mt in m.getMTerms():          # not `t`: that name holds the Tech object the database lives on
        if str(mt.getSigType()) in ('POWER', 'GROUND'):
            continue
        r = [[x.xMin(), x.yMin(), x.xMax(), x.yMax()] for p in mt.getMPins() for x in p.getGeometry()
             if x.getTechLayer() is not None and x.getTechLayer().getName().startswith('M')]
        if r:
            pins.append([mt.getName(), r])
    cells[name] = dict(width_nm=m.getWidth(), pins=pins)
json.dump(dict(size=size, cls=cls, vias=vias, cells=cells, obstructions=len(list(b.getObstructions()))), open('/o/lib.json', 'w'))
d.evalTclString('write_def /o/block.def')
# DIE-HEAD 12-24: write_def omits the routing obstructions; append them as a DEF BLOCKAGES section (M2-M7 are read as metal by the map)
NL = chr(10)
obs = []
for o in b.getObstructions():
    bb = o.getBBox(); tl = bb.getTechLayer()
    if tl is not None and tl.getName().startswith('M'):
        obs.append('   - LAYER %s RECT ( %d %d ) ( %d %d ) ;' % (tl.getName(), bb.xMin(), bb.yMin(), bb.xMax(), bb.yMax()))
txt = open('/o/block.def').read()
if obs and 'BLOCKAGES' not in txt:
    i = txt.rindex('END DESIGN')
    txt = txt[:i] + 'BLOCKAGES %d ;' % len(obs) + NL + NL.join(obs) + NL + 'END BLOCKAGES' + NL + NL + txt[i:]
    open('/o/block.def', 'w').write(txt)
lay = {}
for o in b.getObstructions():
    tl = o.getBBox().getTechLayer()
    k = tl.getName() if tl is not None else 'none'
    lay[k] = lay.get(k, 0) + 1
lj = json.load(open('/o/lib.json')); lj['obs_layers'] = lay
lj['obs_m2_m7'] = sum(v for k, v in lay.items() if k in ('M2', 'M3', 'M4', 'M5', 'M6', 'M7'))
json.dump(lj, open('/o/lib.json', 'w'))
"""


def odb_to_def(odb, work, image=IMAGE, cells=()):
    """OpenROAD on the database (read-only mount): -> (DEF path, {size, cls, vias, obstructions} of its own libraries)"""
    odb, work = Path(odb).resolve(), Path(work).resolve()
    (work / "dump.py").write_text(ODB_DUMP.replace("@ODB@", odb.name).replace("@CELLS@", repr(list(cells))))
    cmd = ["docker", "run", "--rm", "--user", f"{os.getuid()}:{os.getgid()}", "-v", f"{work}:/o", "-v", f"{odb.parent}:/db:ro",
           image, OPENROAD, "-python", "-no_splash", "-exit", "/o/dump.py"]
    with open(work / "dump.log", "w") as fh:
        rc = subprocess.run(cmd, stdout=fh, stderr=subprocess.STDOUT).returncode
    if rc or not (work / "block.def").is_file() or not (work / "lib.json").is_file():
        raise SystemExit(f"{odb}: OpenROAD dump failed (rc {rc}): {(work / 'dump.log').read_text()[-800:]}")
    return work / "block.def", json.loads((work / "lib.json").read_text())


def compose_cells(cells, specs, local=()):
    """START real flop = DFF + NOR2 side by side (start_cell_geom: DFFHQNx1 20 sites + NOR2xp33 4 sites).  specs: ["A+B@SITES"]:
    one composite die cell named 'A+B' with the pins of A and the pins of B shifted by SITES sites; A and B themselves leave the
    list (a bare B at the body's left edge is not a placement the die makes).  Pin terms keep their names with a 'A.' / 'B.' prefix so
    the greedy column choice never shares a column between the two cells.  Fails closed: unknown master, bad spec, or a composite
    wider than the body (checked later by free_rows).
    local: ["B.A", ...] composite pin names (master.pin) that are nets between neighbouring cells of the relay (flop QN -> NOR A,
    NOR Y -> next flop D): pin_ok asks them for one pin point clear of block metal, no via column and no exclusion against other pins (the
    START cell route proof, start_cell_proof.py: two sites per type route with 0 DRC; the neighbour nets run on M1/M2 inside the body).  Pins fed from outside the relay keep their column."""
    cells = {k: dict(width_nm=v["width_nm"], pins=[list(p) for p in v["pins"]]) for k, v in cells.items()}
    drop = set()
    for sp in specs or ():
        try:
            names, off = sp.split("@")
            a, b = names.split("+")
            off_nm = int(off) * SITE
        except ValueError:
            raise SystemExit(f"--compose {sp!r}: want MASTER_A+MASTER_B@SITES")
        for m in (a, b):
            if m not in cells:
                raise SystemExit(f"--compose {sp!r}: master {m} is not in --cells")
        ca, cb = cells[a], cells[b]
        if off_nm < ca["width_nm"]:
            raise SystemExit(f"--compose {sp!r}: {b} at {off} sites overlaps {a} ({ca['width_nm']} nm wide)")
        pins = [[f"{a}.{t}", [list(r) for r in rs]] for t, rs in ca["pins"]]
        pins += [[f"{b}.{t}", [[r[0] + off_nm, r[1], r[2] + off_nm, r[3]] for r in rs]] for t, rs in cb["pins"]]
        cells[f"{a}+{b}"] = dict(width_nm=max(ca["width_nm"], off_nm + cb["width_nm"]), pins=pins,
                                 local=[t for t, _ in pins if t in set(local or ())])
        drop.update((a, b))
    for k in drop:
        cells.pop(k, None)
    unknown = set(local or ()) - {t for c in cells.values() for t in c.get("local", ())}
    if unknown:
        raise SystemExit(f"--local-pins {sorted(unknown)}: no such pin on a composite cell (want MASTER.PIN of a --compose part)")
    return cells


def dropped_obstruction_warning(lib, stats):
    """DIE-HEAD 12-24: the warning text when the database holds routing obstructions on M2-M7 that the map did not read (None otherwise).
    Obstructions on M1 / M8 and above are die-owned reservations the map skips by design (hd_tile: 5,751, all M8) and are no finding."""
    held = int(lib.get("obs_m2_m7", 0) or 0)
    read = int(stats.get("obstructions", 0) or 0)
    if held and read < held:
        return f"database holds {held} obstructions on M2-M7, only {read} read from the written DEF"
    return None


def map_odb(odb, tname, out, criterion="stack", col_w=COL_W, col_h=COL_H, columns=COLUMNS, outline_um=None, image=IMAGE,
            body_w=BODY_W, cell_names=(), parse_jobs=1, compose=(), local_pins=()):
    """bay map of a routed database written to `out`; masters and tech vias come from the database itself"""
    if local_pins and not compose:
        raise SystemExit("--local-pins needs --compose")
    tmp = tempfile.mkdtemp(prefix="bays_", dir=str(Path(out).resolve().parent))
    try:
        path, lib = odb_to_def(odb, tmp, image, cell_names)
        size = {k: tuple(v) for k, v in lib["size"].items()}
        vias = {k: [tuple(r) for r in v] for k, v in lib["vias"].items()}
        cells = compose_cells(lib.get("cells"), compose, local_pins) if compose else lib.get("cells")
        d = build_map(path, tname, size, lib["cls"], vias, criterion, col_w, col_h, columns, outline_um, body_w, cells, parse_jobs)
        d["stats"]["db_obstruction_layers"] = lib.get("obs_layers", {})
        warn = dropped_obstruction_warning(lib, d["stats"])
        if warn:
            d["stats"]["warning"] = warn
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    source = Path(odb).resolve()
    d["source"] = dict(path=str(source), format="odb", sha256=sha256_file(source), bytes=source.stat().st_size)
    d["tool_sha256"] = sha256_file(__file__)
    write_json(out, d)
    return d


def build_map(def_path, tname, size, cls, vias, criterion="stack", col_w=COL_W, col_h=COL_H, columns=COLUMNS, outline_um=None,
              body_w=BODY_W, cells=None, parse_jobs=1):
    occ = Occupancy(size, cls, vias)
    occ.jobs = parse_jobs
    with open_text(def_path) as fh:
        occ.parse(fh)
    if outline_um is not None:
        want = tuple(round(v * 1000) for v in outline_um)
        if any(abs(a - b) > 1 for a, b in zip(want, occ.die)):
            raise SystemExit(f"{tname}: DEF DIEAREA {occ.die} nm != plan outline {want} nm: this view is not the plan type")
    cols = {}
    free = occ.free_rows(criterion, col_w, col_h, columns, body_w, cols, cells)
    rows = []
    for y, o, xs in free:
        r = [y, o, runs(xs.tolist())]
        if r[2] and y in cols:
            # clear via columns that lie inside some legal body of the row (what a die abstract may open above M2)
            keep = []
            for dy, cx in cols[y]:
                if len(cx):
                    i = occ.np.searchsorted(xs, cx, side="right") - 1
                    inside = (i >= 0) & (cx + col_w * PX <= xs[occ.np.maximum(i, 0)] + body_w)
                    keep.append([dy * PY, runs(cx[inside].tolist(), PX)])
            r.append(keep)
        rows.append(r)
    n = int(sum(len(xs) for _, _, xs in free))
    sites = sum(r[3] for r in occ.rows)
    return dict(schema=SCHEMA, type=tname, frame="type (DEF) frame, nm", site_nm=SITE, row_nm=ROW, body_nm=[body_w, BODY_H],
                outline_nm=list(occ.die),
                criterion=dict(name=criterion, raster_nm=[PX, PY], column_nm=[col_w * PX, col_h * PY], columns=columns,
                               removable_prefixes=list(FILLER), **(dict(pin_cells=cells) if criterion == "pins" else {})),
                stats=dict(free_positions=n, row_sites=sites, free_frac=round(n / max(1, sites), 4), **occ.stats),
                rows=rows)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("map")
    src = m.add_mutually_exclusive_group(required=True)
    src.add_argument("--def", dest="def_")
    src.add_argument("--odb")
    m.add_argument("--type", required=True)
    m.add_argument("--lef-dir", help="with --def: platform LEF dir (asap7 tech + sc7p5t LEFs); --odb reads the database's own")
    m.add_argument("--macro-lef", nargs="*", default=[])
    m.add_argument("--plan", help="die plan: DIEAREA must equal the type outline")
    m.add_argument("--criterion", default="stack", choices=CRITERIA)
    m.add_argument("--column-um", type=float, nargs=2, default=None, metavar=("W", "H"))
    m.add_argument("--columns", type=int, default=COLUMNS)
    m.add_argument("--body-um", type=float, default=BODY_W / 1000, help="cell width (default the 1.62 um clock cell; a "
                   "die DFF is 1.08 with --columns 3: D, Q, CLK)")
    m.add_argument("--cells", nargs="*", default=[], help="criterion pins: the die cell masters the die places here")
    m.add_argument("--compose", nargs="*", default=[], metavar="A+B@SITES", help="criterion pins: one composite die cell of "
                   "master A with master B SITES sites to its right (the START flop DFFHQNx1+NOR2xp33@20); both must be in --cells")
    m.add_argument("--local-pins", nargs="*", default=[], metavar="MASTER.PIN", help="pins of a --compose part that are nets between "
                   "neighbouring cells: an access point on the pin is enough, no via column (START: NOR2xp33.A, NOR2xp33.Y)")
    m.add_argument("--image", default=IMAGE)
    m.add_argument("--parse-jobs", type=int, default=1, help="worker processes for the DEF routing sections (same map as 1; "
                   "the Python loop over every wire and via is most of the time of a map)")
    m.add_argument("--out", required=True)
    s = sub.add_parser("show")
    s.add_argument("map")
    a = ap.parse_args(argv)
    if a.cmd == "show":
        d = load_json(a.map)
        print(json.dumps({k: v for k, v in d.items() if k != "rows"}, indent=1))
        return 0
    outline = None
    if a.plan:
        P = json.loads(Path(a.plan).read_text())
        types = P.get("partition_types") or P["types"]
        outline = types[a.type]["outline_um"]
    cw, ch = (COL_W, COL_H) if not a.column_um else (-(-round(a.column_um[0] * 1000) // PX), -(-round(a.column_um[1] * 1000) // PY))
    if a.odb:
        d = map_odb(a.odb, a.type, a.out, a.criterion, cw, ch, a.columns, outline, a.image, round(a.body_um * 1000), a.cells,
                    a.parse_jobs, a.compose, a.local_pins)
    else:
        if a.criterion == "pins":
            raise SystemExit("criterion pins needs --odb (the die cell pin shapes come from the database)")
        if not a.lef_dir:
            raise SystemExit("--def needs --lef-dir")
        lefs = sorted(glob.glob(str(Path(a.lef_dir) / "*sc7p5t*.lef")))
        tech = sorted(glob.glob(str(Path(a.lef_dir) / "*tech*.lef")))
        if not lefs or not tech:
            raise SystemExit(f"--lef-dir {a.lef_dir}: needs the tech LEF and the sc7p5t LEFs")
        size, cls = read_lef_sizes(lefs + a.macro_lef)
        d = build_map(a.def_, a.type, size, cls, read_lef_vias(tech), a.criterion, cw, ch, a.columns, outline,
                      round(a.body_um * 1000), None, a.parse_jobs)
        source = Path(a.def_).resolve()
        d["source"] = dict(path=str(source), format="def", sha256=sha256_file(source), bytes=source.stat().st_size)
        d["tool_sha256"] = sha256_file(__file__)
        write_json(a.out, d)
    print(json.dumps(dict(type=a.type, out=a.out, **d["stats"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
