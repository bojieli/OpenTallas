#!/usr/bin/env python3
"""Macro access-corridor views: ONE tool and ONE gate (CORRIDOR-GATE 12-05, Fable review R3 Q7).

A corridor view is a signed hard-core abstract whose OBS on some routing layers (M4/M5 on the KV head_eighth cores, M7 on the
S81 wing) is opened inside declared WINDOWS so that a parent can reach pins inside the outline or cross the core.  Inside a
window the OBS becomes the core's REAL metal from the signed GDS, grown by a guard; outside the windows the base OBS stays.
Three lanes made such views with private scripts and no gate (CODEX-AC, CODEX-O, CODEX-Y).  This is the shared form.

  corridor_view.py make  --base-lef SIGNED.lef --gds CORE.gds [--gds-receipt CORE.gds.json] --layer M4=40 --layer M5=50
                         (--window x0,y0,x1,y1 ... | --cross LO,HI) [--guard-nm 48] [--space-nm 24] [--allow-empty REGEX]
                         [--odb CORE.odb] --out NEW.lef [--receipt NEW.corridor.json] [--pack DIR]
  corridor_view.py check --base-lef SIGNED.lef --lef NEW.lef --gds CORE.gds [--gds-receipt ...] --receipt NEW.corridor.json
                         [--odb CORE.odb]          -> JSON verdict on stdout, exit 0 iff PASS
  corridor_view.py audit --base-lef SIGNED.lef --lef FOREIGN.lef --gds CORE.gds --layer M4=40 ... (--window ... | --cross ..)
                         [--guard-nm 48]           -> the same geometry checks on a view another script made (no receipt)
  corridor_view.py selftest                        -> positive case + negative controls on a synthetic core; exit 0 iff all hold

Rules the gate enforces (each has a negative control in selftest / test_corridor_view.py):
  GROW-BEFORE-CLIP  the real metal of the WHOLE layer is grown by the guard and only then cut to the window, so metal that lies
                    just outside a window keeps its guard inside it.  (Clipping first leaves such metal protected by the OBS
                    edge spacing only: 24 nm instead of guard + spacing = 72 nm on M4/M5.)  check recomputes it from the GDS:
                    (real grown by guard) AND (open area of the new view) MINUS the view's own pin shapes must be empty.
  WINDOWS ONLY      base OBS minus new OBS lies inside the declared windows.
  NOTHING ELSE      every byte of the view outside the OBS of the corridor layers equals the base view.
  PROVENANCE        the GDS receipt (<gds>.json of core_gds_pack) must carry db_sha256 (the signed ODB), view_lef_sha256 equal
                    to the base view bytes, and empty_cells == [] apart from --allow-empty (generated ROM); a GDS cell
                    without any shape that the top cell instantiates is refused the same way (an empty child = opened metal).
                    A given / locatable ODB must hash to db_sha256; the receipt says whether that was verified.
  RECEIPT           base LEF, new LEF, GDS, ODB and tool sha256, windows, layers, guard, per-layer areas, empty cells.
make runs check on its own output and writes nothing usable when it fails.  With --pack it files <master>__<sha12(new LEF)>.gds
(hard link of the core GDS) and .gds.json (the core receipt + "corridor": this receipt) so merged_gds_drc.core_gds_of() fills the
core with its real layout for the new LEF bytes; without that entry the merged-layout DRC would leave the core EMPTY.

What this gate does NOT prove: cut (V3/V4/V5) spacing of parent vias to core cuts, end-of-line and wide-metal rules, and the
signed core's timing under the parent wires.  The merged-layout DRC with real interiors judges the first two
(merged_gds_drc.py), corridor_retime.py reports the third.
Needs klayout's Python module (pya / klayout.db).  Die-agnostic: any single-MACRO abstract and its GDS.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path

def _klayout():
    """klayout's Python module; under `python3 -I` the user site (where pip --user put it on the fleet hosts) is added back"""
    for attempt in (0, 1):
        try:
            import klayout.db as k
            return k
        except ImportError:
            pass
        try:
            import pya as k                          # inside `klayout -b`
            return k
        except ImportError:
            pass
        if attempt == 0:
            import site
            try:
                sys.path.append(site.getusersitepackages())
            except Exception:  # noqa: BLE001
                break
    return None


pya = _klayout()

DEFAULT_GUARD_NM = 48
DEFAULT_SPACE_NM = 24
DEFAULT_ALLOW_EMPTY = r"ot_rom_"
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


# ----------------------------------------------------------------------------------------------------------------- LEF text
class Lef:
    """a single-MACRO abstract as text: head (to the OBS line), OBS blocks per layer in file order, tail (from the OBS END)"""

    def __init__(self, path):
        self.path = str(path)
        self.lines = Path(path).read_text().splitlines(keepends=True)
        self.stream_sha256 = None
        if self.lines and self.lines[0].startswith("# OT_MACRO_CORRIDOR"):
            marker = self.lines.pop(0).strip().split()
            if len(marker) != 3 or marker[:2] != ["#", "OT_MACRO_CORRIDOR"] or not HEX64.fullmatch(marker[2]):
                raise ValueError(f"{path}: invalid corridor GDS digest")
            self.stream_sha256 = marker[2]
        names = [ln.split()[1] for ln in self.lines if re.match(r"\s*MACRO\s+\S+", ln)]
        if len(names) != 1:
            raise ValueError("%s: expected one MACRO, found %s" % (path, names))
        self.master = names[0]
        size = [ln for ln in self.lines if re.match(r"\s*SIZE\s", ln)]
        m = re.match(r"\s*SIZE\s+([\d.]+)\s+BY\s+([\d.]+)", size[0]) if size else None
        if not m:
            raise ValueError("%s: no SIZE" % path)
        self.w, self.h = float(m.group(1)), float(m.group(2))
        for ln in self.lines:
            m = re.match(r"\s*ORIGIN\s+([-\d.]+)\s+([-\d.]+)", ln)
            if m and (float(m.group(1)) or float(m.group(2))):
                raise ValueError("%s: ORIGIN is not 0 0" % path)
        start = [i for i, ln in enumerate(self.lines) if ln.strip() == "OBS"]
        if len(start) != 1:
            raise ValueError("%s: expected one OBS section, found %d" % (path, len(start)))
        i = start[0]
        j = next(k for k in range(i + 1, len(self.lines)) if self.lines[k].strip() == "END")
        self.head, self.tail = self.lines[:i + 1], self.lines[j:]
        self.blocks = []                              # [layer, [lines]] in order
        for ln in self.lines[i + 1:j]:
            m = re.match(r"\s*LAYER\s+(\S+)", ln)
            if m:
                self.blocks.append([m.group(1), [ln]])
            elif self.blocks:
                self.blocks[-1][1].append(ln)
            elif ln.strip():
                raise ValueError("%s: OBS geometry before LAYER" % path)

    @staticmethod
    def _rects(lines, what):
        out = []
        for ln in lines:
            f = ln.split()
            if not f or f[0] == "LAYER":
                continue
            if f[0] != "RECT":
                raise ValueError("%s: only RECT is supported, got %r" % (what, ln.strip()[:60]))
            if f[1] == "MASK":
                f = f[:1] + f[3:]
            out.append(tuple(float(x) for x in f[1:5]))
        return out

    def obs_rects(self, layer):
        return [r for L, ls in self.blocks if L == layer for r in self._rects(ls, "%s OBS %s" % (self.path, layer))]

    def pin_rects(self, layer):
        """every pin shape of the view on `layer` (signal and supply): {pin: [rect um]}"""
        out, pin, sel = {}, None, False
        for ln in self.head:
            f = ln.split()
            if not f:
                continue
            if f[0] == "PIN":
                pin, sel = f[1], False
            elif f[0] == "END" and len(f) > 1 and f[1] == pin:
                pin = None
            elif pin and f[0] == "LAYER":
                sel = f[1] == layer
            elif pin and sel and f[0] == "RECT":
                g = f[:1] + f[3:] if f[1] == "MASK" else f
                out.setdefault(pin, []).append(tuple(float(x) for x in g[1:5]))
        return out

    def text_without(self, layers):
        """the view bytes with the OBS geometry of `layers` removed (the part a corridor view may not change)"""
        keep = [ln for L, ls in self.blocks for ln in (ls[:1] if L in layers else ls)]
        return "".join(self.head + keep + self.tail)

    def with_obs(self, new):
        """text with the OBS of each layer in `new` {layer: [(x0,y0,x1,y1) nm ints]} replaced (first block of the layer)"""
        out, done = list(self.head), set()
        for L, ls in self.blocks:
            if L not in new:
                out += ls
            elif L not in done:
                done.add(L)
                out.append(ls[0])
                out += ["      RECT %.3f %.3f %.3f %.3f ;\n" % tuple(v / 1000.0 for v in r) for r in new[L]]
        missing = set(new) - done
        if missing:
            raise ValueError("%s: no OBS on layer(s) %s to open" % (self.path, sorted(missing)))
        return "".join(out + self.tail)


# ----------------------------------------------------------------------------------------------------------------- geometry
class Core:
    """the signed core GDS: top cell = master, metal per GDS layer number (every datatype: drawing and pin purpose)"""

    def __init__(self, gds, master):
        if pya is None:
            raise SystemExit("corridor_view: klayout Python module (klayout.db / pya) not found")
        self.path = str(gds)
        self.ly = pya.Layout()
        self.ly.read(str(gds))
        self.dbu = self.ly.dbu
        self.nm = round(0.001 / self.dbu)             # database units per nm
        if abs(self.nm * self.dbu - 0.001) > 1e-9 or self.nm < 1:
            raise ValueError("%s: dbu %g is not a whole fraction of 1 nm" % (gds, self.dbu))
        self.top = self.ly.cell(master)
        if self.top is None:
            raise ValueError("%s: no cell named %s" % (gds, master))

    def u(self, um):
        return int(round(um * 1000)) * self.nm

    def box(self, r):
        return pya.Box(self.u(r[0]), self.u(r[1]), self.u(r[2]), self.u(r[3]))

    def region(self, rects):
        reg = pya.Region()
        for r in rects:
            reg.insert(self.box(r))
        return reg.merged()

    def metal(self, number, near=None):
        """merged shapes of GDS layer `number` under the top cell; `near` (Region) limits it to shapes touching that region's
        bbox (an optimisation only: callers pass a region already widened by the guard)"""
        reg = pya.Region()
        for li in self.ly.layer_indexes():
            if self.ly.get_info(li).layer == number:
                it = self.top.begin_shapes_rec_touching(li, near.bbox()) if near is not None else self.top.begin_shapes_rec(li)
                reg += pya.Region(it)
        return reg.merged()

    def empty_cells(self):
        """names of cells the top cell instantiates (any depth) that hold no shape and no instance"""
        return sorted(self.ly.cell(i).name for i in self.top.called_cells() if self.ly.cell(i).is_empty())

    def um2(self, reg):
        return reg.area() * self.dbu * self.dbu


def nm_rects(core, reg):
    """a Manhattan region -> sorted (x0,y0,x1,y1) in nm, every box rounded OUTWARD to the 1 nm LEF grid"""
    n, out = core.nm, set()
    for p in reg.merged().decompose_trapezoids_to_region().each():
        if not p.is_box():
            raise ValueError("non-Manhattan metal in a corridor layer")
        b = p.bbox()
        out.add((b.left // n, b.bottom // n, -(-b.right // n), -(-b.top // n)))
    return sorted(out)


def parse_windows(a, lef):
    wins = []
    for w in a.window or []:
        v = [float(x) for x in w.split(",")]
        if len(v) != 4 or v[0] >= v[2] or v[1] >= v[3]:
            raise SystemExit("--window wants x0,y0,x1,y1 in um: %r" % w)
        wins.append(v)
    if a.cross:
        lo, hi = [float(x) for x in a.cross.split(",")]
        wins += [[0.0, lo, lef.w, hi], [lo, 0.0, hi, lef.h]]
    if not wins:
        raise SystemExit("give --window or --cross")
    return wins


def parse_layers(a):
    out = {}
    for s in a.layer or []:
        L, n = s.split("=")
        out[L] = int(n)
    if not out:
        raise SystemExit("give --layer NAME=GDSNUMBER (ASAP7: M4=40 M5=50 M6=60 M7=70)")
    return out


# --------------------------------------------------------------------------------------------------------------- provenance
def provenance(core, gds, gds_receipt, base_lef, allow_empty, odb=None):
    """-> (record, problems).  The GDS must be tied to a signed ODB and to the base view bytes and have no empty cell."""
    rx = re.compile(allow_empty) if allow_empty else None
    ok_empty = lambda c: bool(isinstance(c, str) and c.startswith("ot_rom_") and rx and rx.match(c))    # noqa: E731
    P, rec = [], dict(gds=str(gds), gds_sha256=sha256_file(gds), allow_empty=allow_empty or "")
    rp = Path(gds_receipt) if gds_receipt else Path(str(gds) + ".json")
    try:
        meta = json.loads(rp.read_text())
    except (OSError, ValueError) as e:
        meta = None
        P.append("REFUSED gds receipt %s unreadable (%s)" % (rp, type(e).__name__))
    if meta is not None:
        rec["gds_receipt"] = str(rp)
        rec["gds_receipt_sha256"] = sha256_file(rp)
        db = meta.get("db_sha256")
        if not (isinstance(db, str) and HEX64.match(db)):
            P.append("REFUSED gds receipt has no db_sha256 (which signed ODB is this layout?)")
        rec["odb_sha256"] = db
        if "empty_cells" not in meta or not isinstance(meta["empty_cells"], list):
            P.append("REFUSED gds receipt has no empty_cells list")
        else:
            bad = [c for c in meta["empty_cells"] if not ok_empty(c)]
            rec["receipt_empty_cells"] = meta["empty_cells"]
            if bad:
                P.append("REFUSED gds receipt lists empty cells outside --allow-empty: %s" % bad[:8])
        want = sha256_file(base_lef)
        if meta.get("view_lef_sha256") != want:
            P.append("REFUSED gds receipt view_lef_sha256 %s is not the base view %s" % (str(meta.get("view_lef_sha256"))[:12], want[:12]))
        if meta.get("gds_sha256") not in (None, rec["gds_sha256"]):
            P.append("REFUSED gds receipt gds_sha256 does not match the GDS bytes")
        if meta.get("master") not in (None, core.top.name):
            P.append("REFUSED gds receipt master %s != %s" % (meta.get("master"), core.top.name))
        cand = odb or meta.get("db")
        if odb and not os.path.isfile(odb):
            P.append("REFUSED explicit ODB does not exist: %s" % odb)
        if cand and os.path.isfile(cand) and db:
            got = sha256_file(cand)
            rec["odb"], rec["odb_verified"] = str(cand), got == db
            if got != db:
                P.append("REFUSED ODB %s hashes to %s, receipt says %s" % (cand, got[:12], db[:12]))
        else:
            rec["odb_verified"] = False              # declared by the receipt, file not at hand here
    empty = core.empty_cells()
    rec["gds_empty_cells"] = empty
    bad = [c for c in empty if not ok_empty(c)]
    if bad:
        P.append("REFUSED GDS has %d empty cell(s) outside --allow-empty: %s" % (len(bad), bad[:8]))
    return rec, P


# -------------------------------------------------------------------------------------------------------------------- check
def geometry_check(core, base, new, layers, windows, guard_nm):
    """-> ({layer: stats}, problems): the three geometry rules, recomputed from the GDS and the two LEF texts"""
    P, stats = [], {}
    if not layers or guard_nm <= 0:
        P.append("FAIL corridor requires routing layers and a positive metal guard")
    if base.master != new.master or (base.w, base.h) != (new.w, new.h):
        P.append("FAIL master / SIZE differ from the base view")
    if base.text_without(set(layers)) != new.text_without(set(layers)):
        P.append("FAIL the view differs from the base outside the OBS of %s" % sorted(layers))
    macro = pya.Region(core.box((0, 0, base.w, base.h)))
    W = core.region(windows) & macro
    g = guard_nm * core.nm
    present = {core.ly.get_info(i).layer for i in core.ly.layer_indexes()}
    for L, num in sorted(layers.items()):
        if num not in present:
            P.append("FAIL %s: GDS layer %s is absent from the source stream" % (L, num))
        obs_b, obs_n = core.region(base.obs_rects(L)), core.region(new.obs_rects(L))
        pins = core.region([r for rs in new.pin_rects(L).values() for r in rs])
        opened = obs_b - obs_n
        outside = opened - W
        open_all = macro - obs_n
        real = core.metal(num, open_all.sized(g + core.nm)) if not open_all.is_empty() else pya.Region()
        halo = real.sized(g)                                     # grown BEFORE any cut
        exposed = (halo & open_all) - pins
        edge = exposed - (real & W).sized(g)                     # exposure whose metal lies outside the windows
        st = dict(gds_layer=num, obs_rects_base=len(base.obs_rects(L)), obs_rects_new=len(new.obs_rects(L)),
                  opened_um2=round(core.um2(opened), 6), opened_outside_windows_um2=round(core.um2(outside), 6),
                  real_metal_near_open_um2=round(core.um2(real), 6),
                  exposed_um2=round(core.um2(exposed), 6), exposed_shapes=exposed.merged().count(),
                  exposed_from_outside_window_um2=round(core.um2(edge), 6), exposed_from_outside_window_shapes=edge.merged().count(),
                  pin_shapes=sum(len(v) for v in new.pin_rects(L).values()))
        if not exposed.is_empty():
            bb = [exposed.merged()[i].bbox() for i in range(min(5, exposed.merged().count()))]
            st["exposed_examples_um"] = [[round(v * core.dbu, 4) for v in (b.left, b.bottom, b.right, b.top)] for b in bb]
            P.append("FAIL %s: %d place(s), %.6f um2 of open view closer than %d nm to real core metal (%d from metal outside "
                     "the windows = clip-before-grow class)" % (L, st["exposed_shapes"], st["exposed_um2"], guard_nm,
                                                               st["exposed_from_outside_window_shapes"]))
        if not outside.is_empty():
            P.append("FAIL %s: %.6f um2 of base OBS removed outside the declared windows" % (L, st["opened_outside_windows_um2"]))
        if opened.is_empty():
            P.append("FAIL %s: nothing opened (not a corridor view of this base)" % L)
        stats[L] = st
    return stats, P


def tool_sha():
    return sha256_file(__file__)


def run_check(base_lef, new_lef, gds, gds_receipt, layers, windows, guard_nm, space_nm, allow_empty, odb=None, need_provenance=True):
    base, new = Lef(base_lef), Lef(new_lef)
    core = Core(gds, base.master)
    prov, P = provenance(core, gds, gds_receipt, base_lef, allow_empty, odb)
    if not need_provenance:
        prov["provenance_problems"], P = P, []
    if new.stream_sha256 is not None and new.stream_sha256 != prov["gds_sha256"]:
        P.append("FAIL corridor LEF header and core GDS bytes differ")
    stats, P2 = geometry_check(core, base, new, layers, windows, guard_nm)
    P += P2
    return dict(tool="corridor_view.py", tool_sha256=tool_sha(), master=base.master, verdict="PASS" if not P else "FAIL", problems=P,
                base_lef_sha256=sha256_file(base_lef), lef_sha256=sha256_file(new_lef), layers=layers, windows_um=windows,
                guard_nm=guard_nm, space_nm=space_nm, metal_to_parent_wire_nm=guard_nm + space_nm, rule="grow-before-clip-v1",
                layer_stats=stats, **prov)


def make(a):
    base = Lef(a.base_lef)
    layers, windows = parse_layers(a), parse_windows(a, base)
    core = Core(a.gds, base.master)
    macro = pya.Region(core.box((0, 0, base.w, base.h)))
    W = core.region(windows) & macro
    g = a.guard_nm * core.nm
    new = {}
    for L, num in sorted(layers.items()):
        obs_b = core.region(base.obs_rects(L))
        pins = core.region([r for rs in base.pin_rects(L).values() for r in rs])
        real = core.metal(num, W.sized(g + core.nm))             # everything that can reach a window by the guard
        inside = (real.sized(g) & W) - pins                      # grow, THEN cut to the window
        new[L] = nm_rects(core, (obs_b - W) + inside)
    out = Path(a.out)
    tmp = Path(tempfile.mkstemp(prefix=out.name + ".", suffix=".tmp", dir=str(out.parent))[1])
    try:
        tmp.write_text("# OT_MACRO_CORRIDOR " + sha256_file(a.gds) + "\n" + base.with_obs(new))
        rec = run_check(a.base_lef, tmp, a.gds, a.gds_receipt, layers, windows, a.guard_nm, a.space_nm, a.allow_empty, a.odb)
        if rec["verdict"] != "PASS":
            print(json.dumps(rec, indent=1))
            print("corridor_view make: REFUSED, no view written", file=sys.stderr)
            return 1
        os.chmod(tmp, 0o644)
        os.replace(tmp, out)
    finally:
        if tmp.exists():
            tmp.unlink()
    rp = Path(a.receipt or str(out.with_suffix("")) + ".corridor.json")
    rp.write_text(json.dumps(rec, indent=1) + "\n")
    if a.pack:
        file_pack(Path(a.pack), out, a.gds, a.gds_receipt, rec)
    print(json.dumps(dict(verdict=rec["verdict"], lef=str(out), lef_sha256=rec["lef_sha256"], receipt=str(rp),
                          layer_stats=rec["layer_stats"]), indent=1))
    return 0


def file_pack(pack, lef, gds, gds_receipt, rec):
    """<pack>/<master>__<sha12(lef)>.gds (hard link, else copy) + .gds.json = the core receipt with this LEF's sha and the corridor
    receipt: merged_gds_drc.core_gds_of() then fills the core for the corridor LEF bytes, and gate_check reports the receipt"""
    pack.mkdir(parents=True, exist_ok=True)
    dst = pack / ("%s__%s.gds" % (rec["master"], rec["lef_sha256"][:12]))
    if dst.exists() and sha256_file(dst) != rec["gds_sha256"]:
        raise ValueError(f"{dst}: existing pack stream differs from verified source")
    if not dst.exists():
        try:
            os.link(gds, dst)
        except OSError:
            import shutil
            shutil.copyfile(gds, dst)
    meta = json.loads(Path(gds_receipt or str(gds) + ".json").read_text())
    meta.update(view_lef=str(Path(lef).resolve()), view_lef_sha256=rec["lef_sha256"], gds_sha256=rec["gds_sha256"],
                corridor={k: rec[k] for k in ("verdict", "tool_sha256", "base_lef_sha256", "lef_sha256", "layers", "windows_um",
                                              "guard_nm", "space_nm", "rule", "odb_sha256", "odb_verified", "gds_empty_cells")})
    Path(str(dst) + ".json").write_text(json.dumps(meta, indent=1) + "\n")
    return dst


def check(a):
    r = json.loads(Path(a.receipt).read_text())
    rec = run_check(a.base_lef, a.lef, a.gds, a.gds_receipt, r["layers"], r["windows_um"], r["guard_nm"], r["space_nm"],
                    r.get("allow_empty", ""), a.odb)
    for k in ("base_lef_sha256", "lef_sha256", "gds_sha256", "odb_sha256"):
        if r.get(k) != rec.get(k):
            rec["problems"].append("FAIL receipt %s %s != measured %s" % (k, str(r.get(k))[:12], str(rec.get(k))[:12]))
    if r.get("verdict") != "PASS":
        rec["problems"].append("FAIL the receipt itself is not PASS")
    rec["verdict"] = "PASS" if not rec["problems"] else "FAIL"
    print(json.dumps(rec, indent=1))
    return 0 if rec["verdict"] == "PASS" else 1


def audit(a):
    base = Lef(a.base_lef)
    rec = run_check(a.base_lef, a.lef, a.gds, a.gds_receipt, parse_layers(a), parse_windows(a, base), a.guard_nm, a.space_nm,
                    a.allow_empty, a.odb, need_provenance=False)
    print(json.dumps(rec, indent=1))
    return 0 if rec["verdict"] == "PASS" and not rec["provenance_problems"] else 1


# ----------------------------------------------------------------------------------------------------------------- selftest
SYN_LEF = """VERSION 5.8 ;
MACRO syn_core
  CLASS BLOCK ;
  ORIGIN 0 0 ;
  FOREIGN syn_core 0 0 ;
  SIZE 20.000 BY 20.000 ;
  PIN a
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT 9.000 10.000 9.200 10.024 ;
    END
  END a
  OBS
    LAYER M1 ;
      RECT 0 0 20 20 ;
    LAYER M4 ;
      RECT 0 0 20 20 ;
    LAYER M5 ;
      RECT 0 0 20 20 ;
  END
END syn_core
END LIBRARY
"""
SYN_WINDOW = [8.0, 0.0, 12.0, 20.0]


def synth(d, empty_child=False, receipt="full"):
    """a 20 um core: M4 wires in and beside an 8..12 um window, one M5 wire 20 nm OUTSIDE the window edge (the clip-before-grow
    witness), the pin's own M4 metal.  -> (base lef, gds, gds receipt)"""
    d = Path(d)
    ly = pya.Layout()
    ly.dbu = 0.00025
    top = ly.create_cell("syn_core")
    m4, m5 = ly.layer(40, 0), ly.layer(50, 0)
    B = lambda x0, y0, x1, y1: pya.Box(*(int(round(v * 4000)) for v in (x0, y0, x1, y1)))   # noqa: E731
    top.shapes(m4).insert(B(2.0, 5.0, 18.0, 5.024))            # crosses the window
    top.shapes(m4).insert(B(9.0, 10.0, 9.2, 10.024))           # the pin's metal
    top.shapes(m4).insert(B(9.5, 15.0, 10.5, 15.024))          # inside the window
    top.shapes(m5).insert(B(12.020, 2.0, 12.044, 18.0))        # 20 nm outside the right window edge, parallel to it
    top.shapes(m5).insert(B(10.0, 1.0, 10.024, 19.0))          # inside
    child = ly.create_cell("syn_child")
    if not empty_child:
        child.shapes(m4).insert(B(0.0, 0.0, 0.5, 0.024))
    top.insert(pya.CellInstArray(child.cell_index(), pya.Trans(pya.Point(int(9.5 * 4000), int(3.0 * 4000)))))
    lef, gds = d / "syn_core.lef", d / "syn_core.gds"
    lef.write_text(SYN_LEF)
    ly.write(str(gds))
    meta = dict(master="syn_core", empty_cells=[], dbu=0.00025, db_sha256="ab" * 32, view_lef_sha256=sha256_file(lef))
    if receipt == "no_empty":
        del meta["empty_cells"]
    if receipt == "no_db":
        del meta["db_sha256"]
    if receipt == "other_view":
        meta["view_lef_sha256"] = "cd" * 32
    Path(str(gds) + ".json").write_text(json.dumps(meta))
    return lef, gds, Path(str(gds) + ".json")


def clip_first_view(base_lef, gds, layers, windows, guard_nm, out):
    """the form the private scripts used: cut the metal to the window FIRST, then grow.  Negative control for the gate."""
    base = Lef(base_lef)
    core = Core(gds, base.master)
    W = core.region(windows) & pya.Region(core.box((0, 0, base.w, base.h)))
    new = {}
    for L, num in layers.items():
        pins = core.region([r for rs in base.pin_rects(L).values() for r in rs])
        inside = (((core.metal(num) & W).sized(guard_nm * core.nm)) & W) - pins
        new[L] = nm_rects(core, (core.region(base.obs_rects(L)) - W) + inside)
    Path(out).write_text(base.with_obs(new))
    return out


def _ns(**k):
    d = dict(gds_receipt=None, window=None, cross=None, guard_nm=DEFAULT_GUARD_NM, space_nm=DEFAULT_SPACE_NM,
             allow_empty=DEFAULT_ALLOW_EMPTY, odb=None, receipt=None, pack=None)
    d.update(k)
    return argparse.Namespace(**d)


def selftest_cases(d):
    """-> [(name, expected to hold, got)]: the positive case and every negative control"""
    import contextlib
    import io
    d = Path(d)
    L, win = {"M4": 40, "M5": 50}, [SYN_WINDOW]
    wtxt = ",".join(str(v) for v in SYN_WINDOW)
    res = []

    def quiet(fn, *args):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            rc = fn(*args)
        return rc, buf.getvalue()

    def judge(lef, gds, base, **kw):
        return run_check(base, lef, gds, None, L, win, 48, 24, DEFAULT_ALLOW_EMPTY, **kw)

    (d / "ok").mkdir()
    lef, gds, _ = synth(d / "ok")
    good = d / "ok" / "new.lef"
    rc, _ = quiet(make, _ns(base_lef=str(lef), gds=str(gds), layer=["M4=40", "M5=50"], window=[wtxt], out=str(good), pack=str(d / "pack")))
    res.append(("positive: make + check PASS", True, rc == 0 and good.is_file()))
    rc, _ = quiet(check, _ns(base_lef=str(lef), lef=str(good), gds=str(gds), receipt=str(d / "ok" / "new.corridor.json")))
    res.append(("positive: check of the receipt PASS", True, rc == 0))
    pk = d / "pack" / ("syn_core__%s.gds" % sha256_file(good)[:12])
    res.append(("positive: pack entry for the new LEF bytes with corridor receipt", True,
                pk.is_file() and json.loads(Path(str(pk) + ".json").read_text()).get("corridor", {}).get("verdict") == "PASS"))
    # NC1 clip-before-grow: the M5 wire 20 nm outside the window must be reported, as window-edge class
    bad = clip_first_view(lef, gds, L, win, 48, d / "ok" / "clipfirst.lef")
    r = judge(bad, gds, lef)
    res.append(("NC1 clip-before-grow view FAILS (edge class on M5)", True,
                r["verdict"] == "FAIL" and r["layer_stats"]["M5"]["exposed_from_outside_window_shapes"] >= 1
                and r["layer_stats"]["M4"]["exposed_um2"] == 0))
    # NC2 one real-metal OBS rect dropped inside the window
    t = good.read_text().splitlines(keepends=True)
    i = next(k for k, ln in enumerate(t) if "RECT 9.452 14.952" in ln)
    (d / "ok" / "dropped.lef").write_text("".join(t[:i] + t[i + 1:]))
    res.append(("NC2 view with one metal rect removed FAILS", True, judge(d / "ok" / "dropped.lef", gds, lef)["verdict"] == "FAIL"))
    # NC3 opened outside the declared window
    r = run_check(lef, good, gds, None, L, [[8.5, 0.0, 12.0, 20.0]], 48, 24, DEFAULT_ALLOW_EMPTY)
    res.append(("NC3 opening outside the declared windows FAILS", True,
                r["verdict"] == "FAIL" and any("outside the declared windows" in p for p in r["problems"])))
    # NC4 a pin moved (anything but corridor OBS changed)
    (d / "ok" / "pin.lef").write_text(good.read_text().replace("RECT 9.000 10.000 9.200 10.024", "RECT 9.000 10.000 9.300 10.024"))
    r = judge(d / "ok" / "pin.lef", gds, lef)
    res.append(("NC4 view changed outside corridor OBS FAILS", True, any("differs from the base" in p for p in r["problems"])))
    # NC5..7 receipts: no empty_cells, no ODB sha, another view
    for name, kind, word in (("NC5 gds receipt without empty_cells REFUSED", "no_empty", "empty_cells"),
                             ("NC6 gds receipt without db_sha256 REFUSED", "no_db", "db_sha256"),
                             ("NC7 gds receipt of another view REFUSED", "other_view", "not the base view")):
        (d / kind).mkdir()
        l2, g2, _ = synth(d / kind, receipt=kind)
        rc, out = quiet(make, _ns(base_lef=str(l2), gds=str(g2), layer=["M4=40", "M5=50"], window=[wtxt], out=str(d / kind / "new.lef")))
        res.append((name, True, rc == 1 and word in out and not (d / kind / "new.lef").exists()))
    # NC8 an empty child cell in the stream
    (d / "emptychild").mkdir()
    l3, g3, _ = synth(d / "emptychild", empty_child=True)
    rc, out = quiet(make, _ns(base_lef=str(l3), gds=str(g3), layer=["M4=40", "M5=50"], window=[wtxt], out=str(d / "emptychild" / "new.lef")))
    res.append(("NC8 GDS with an empty child cell REFUSED", True, rc == 1 and "empty cell" in out))
    # NC9 the receipt names another LEF
    rj = json.loads((d / "ok" / "new.corridor.json").read_text())
    rj["lef_sha256"] = "00" * 32
    (d / "ok" / "forged.json").write_text(json.dumps(rj))
    rc, _ = quiet(check, _ns(base_lef=str(lef), lef=str(good), gds=str(gds), receipt=str(d / "ok" / "forged.json")))
    res.append(("NC9 receipt with another LEF sha FAILS", True, rc == 1))
    return res


def selftest(_a=None):
    with tempfile.TemporaryDirectory(prefix="corridor_selftest.") as d:
        res = selftest_cases(d)
    for name, want, got in res:
        print("%-4s %s" % ("ok" if want == got else "BAD", name))
    bad = [n for n, w, g in res if w != g]
    print("CORRIDOR-SELFTEST %s (%d cases)" % ("PASS" if not bad else "FAIL", len(res)))
    return 0 if not bad else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def common(p, geo):
        p.add_argument("--base-lef", required=True)
        p.add_argument("--gds", required=True)
        p.add_argument("--gds-receipt", help="default <gds>.json")
        p.add_argument("--odb", help="the signed core ODB, to verify db_sha256 (default: the receipt's db path when it exists)")
        if geo:
            p.add_argument("--layer", action="append", help="NAME=GDSNUMBER (repeat)")
            p.add_argument("--window", action="append", help="x0,y0,x1,y1 um in macro coordinates (repeat)")
            p.add_argument("--cross", help="LO,HI: a horizontal and a vertical band LO..HI um across the macro")
            p.add_argument("--guard-nm", type=int, default=DEFAULT_GUARD_NM)
            p.add_argument("--space-nm", type=int, default=DEFAULT_SPACE_NM, help="layer min spacing the router keeps to OBS (recorded)")
            p.add_argument("--allow-empty", default=DEFAULT_ALLOW_EMPTY, help="regex of generated ROMs that may be empty")
    m = sub.add_parser("make")
    common(m, True)
    m.add_argument("--out", required=True)
    m.add_argument("--receipt")
    m.add_argument("--pack", help="file the core GDS for the new LEF bytes here (core_gds_pack layout)")
    c = sub.add_parser("check")
    common(c, False)
    c.add_argument("--lef", required=True)
    c.add_argument("--receipt", required=True)
    u = sub.add_parser("audit")
    common(u, True)
    u.add_argument("--lef", required=True)
    sub.add_parser("selftest")
    a = ap.parse_args(argv)
    return dict(make=make, check=check, audit=audit, selftest=selftest)[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
