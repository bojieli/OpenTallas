#!/usr/bin/env python3
"""pair_programme_pending.py (KV-HUB-HGI 12-25, COORD ruling 19:07 PST): counting binds of the KV die while the common link image is not final.

The pair record (bind/kvbind1025/pair_image_txdp.json) holds two kinds of facts.  The TRANSPORT values (D2D_TXDP_K, XDIE_SEAM_K, HOST_REC_RT,
EMB_RT) follow from the landed lanes alone.  The PROGRAMME (token period, compute include, boot image, calendar ROM) needs the frozen boot values
of both dies.  A record with "programme_pending" is good for every type except the one that holds the link leaf:

  * COORD 12-26: that type may be bound for counting while the image is open, because the image reaches its netlist through ONE number, TXDP.
    TXDP is a shift-register depth per byte, so a wrong value is a wrong netlist: every link leaf in the emitted RTL must carry the record's value,
    else the bind stops (a DO_NOT_COUNT bind, --trial / OT_BIND_TRIAL=1, says so and goes on);
  * the bind writes OUT/PAIR_PROGRAMME_OPEN.json with the mark "profile ROM content open" and the TXDP it built; kit-rtl refuses the type without that
    file and carries it in kit_rtl.json.  `close` compares it with the FINAL image: before the detailed route when the image exists by then, and
    always before a signature.  A different TXDP means that the kit does not count;
  * the emitted sources may not take anything of the programme: an `include of the pair image or a memory file loaded by the RTL stops the bind
    whatever the type is, because that block would change when the programme becomes final.

TXDP_K = the edges from a transmit slot at the KV link end to the capture of its data (record field "formula"):
  byte 0 (attention) KS_TXS 104 + codec 2 + SK_TXP 82 + pin registers 2 = 190      byte 1 (host)      2 + HOST_REC_RT 181 + 2 = 185
  byte 2 (embedding) 1 + EMB_RT 175 + 2 = 178                                       byte 3             3 (port not built, NTX = 3)
Every term is a landed lane depth or a fixed register; the token period, layer starts and boot words appear in none of them.

COMPUTE side (COORD 12-26): the glue of the compute die holds the other end of the link, qfd_d2d_static*, whose TXDP must equal D2D_TXDP_C.  Its bind is not
judged here.  gen_phys marks its kit (qc_kit_mark), signoff also finds the leaf in a kit made before this mark existed (qc_kit_leaf), and `close` compares
either with the final image.  Nothing of this stops a kit.

usage: pair_programme_pending.py BIND_OUT                              the second check on an existing bind (exit 1 on a finding)
       pair_programme_pending.py qcmark KIT TYPE OUT                    the mark of an existing compute kit from KIT/rtl, written to OUT (never into KIT)
       pair_programme_pending.py close MARK IMAGE.svh IMAGE_SHA256 OUT  MARK (PAIR_PROGRAMME_OPEN.json, or a kit_rtl.json that carries it) against the
                                                                        final image; writes the receipt OUT only on PASS (exit 1 otherwise)
"""
import hashlib
import json
import re
import sys
from pathlib import Path

RECORD_REL = "physical/die_plan/qwen_kvsys/bind/kvbind1025/pair_image_txdp.json"
KEY = "programme_pending"
MARK_FILE = "PAIR_PROGRAMME_OPEN.json"
MARK = "profile ROM content open"
LEAF_PREFIX = "qkd_d2d_static"
QC_LEAF_PREFIX = "qfd_d2d_static"
CONSTANTS = ("D2D_TXDP_K", "D2D_TXDP_C")         # of the pair image: the KV end, the compute end
_LEAVES = {p: (re.compile(r"\b(" + p + r"\w*)\s*(?:#\s*\(((?:[^()]|\([^()]*\))*)\))?\s*(\w+)\s*\("),
               re.compile(r"(?<!module )(?<!endmodule : )\b" + p + r"\w*")) for p in (LEAF_PREFIX, QC_LEAF_PREFIX)}
_TXDP = re.compile(r"\.TXDP\s*\(\s*([^()]*?)\s*\)")
_COMMENT = re.compile(r"//[^\n]*|/\*.*?\*/", re.S)
_USE = re.compile(r"`include\s*\"[^\"]*(?:d2d_cal_image|txdp\.svh|pair_image|boot_v36)[^\"]*\"|\$readmem[hb]\b|\bD2D_TOKEN_PERIOD\b")


def programme_uses(files):
    """[(file, text)]: places where an RTL source takes the period, the compute include or a memory image (comments do not count)"""
    out = []
    for f in files:
        p = Path(f)
        if p.suffix in (".sv", ".v", ".svh", ".vh") and p.is_file():
            out += [(str(f), m.group(0)) for m in _USE.finditer(_COMMENT.sub(" ", p.read_text(errors="replace")))]
    return out


def sv_int(text):
    """a plain Verilog number (decimal or 32'h...) -> int, else None"""
    m = re.fullmatch(r"(?:\d*'[sS]?([hHdDbB])\s*)?([0-9a-fA-F_]+)", text.strip())
    try:
        return int(m[2].replace("_", ""), {"h": 16, "d": 10, "b": 2}[(m[1] or "d").lower()]) if m else None
    except ValueError:
        return None


def record_txdp(record):
    """TXDP_K of the record, only when its two spellings (bytes and literal) agree; else None"""
    b, lit = (record or {}).get("D2D_TXDP_K"), sv_int(str((record or {}).get("sv_literal", "")))
    if not (isinstance(b, list) and len(b) == 4 and all(isinstance(x, int) and 0 < x < 256 for x in b)):
        return None
    v = sum(x << 8 * i for i, x in enumerate(b))
    return v if v == lit else None


def leaf_txdp(text, prefix=LEAF_PREFIX):
    """[(instance, TXDP or None)] of every link leaf in an RTL text.  A mention of the leaf's module that this reading does not cover (instance array,
    escaped name, deeply nested parameters) counts as a leaf without a TXDP: what cannot be read must not pass."""
    body = re.sub(r"\s+", " ", _COMMENT.sub(" ", text))
    leaf, word = _LEAVES[prefix]
    x = [(m[3], _TXDP.search(m[2] or "")) for m in leaf.finditer(body)]
    n = len(word.findall(body))
    return [(i, sv_int(v[1]) if v else None) for i, v in x] + [(f"<unread leaf {k + 1}>", None) for k in range(n - len(x))]


def built_txdp(t, files):
    """[(instance, TXDP or None)] of every link leaf in the emitted RTL of type t (<t>_part.sv)"""
    out = []
    for f in dict.fromkeys(map(str, files)):
        p = Path(f)
        if p.name == f"{t}_part.sv" and p.is_file():
            out += leaf_txdp(p.read_text(errors="replace"))
    return out


def findings(record, leaf_types, emitted, files, trial, marks=None):
    """-> (errors, warnings).  leaf_types: types that hold the link leaf; emitted: set of emitted types, None = the whole die.
    marks (a dict) receives one entry per emitted leaf type, for MARK_FILE."""
    why = (record or {}).get(KEY)
    err, warn = [], []
    want = record_txdp(record)
    for t in sorted(leaf_types):
        if emitted is not None and t not in emitted:
            continue
        got = built_txdp(t, files)
        bad = (f"the pair record has no usable TXDP (D2D_TXDP_K {(record or {}).get('D2D_TXDP_K')}, sv_literal {(record or {}).get('sv_literal')})" if want is None else
               "no link leaf found in its emitted RTL, TXDP cannot be judged" if not got else
               "; ".join(f"{i} is built with TXDP {'<none>' if v is None else hex(v)}, the pair record says {want:#x}" for i, v in got if v != want))
        if marks is not None:
            marks[t] = dict(state="open" if why else "final", **(dict(mark=MARK) if why else {}), txdp_built=[v for _i, v in got], txdp_record=want,
                            txdp_ok=not bad)
        if why and bad:
            (warn if trial else err).append(f"PAIR_PROGRAMME_PENDING {t}: the common link image is not final ({why}) and {bad}; only a DO_NOT_COUNT bind (--trial) is allowed")
    if not why:
        return err, warn
    if not leaf_types:
        err.append("PAIR_PROGRAMME_PENDING: the bound die has no link leaf, the record cannot be judged")
    for f, x in programme_uses(files):
        (warn if trial else err).append(f"PAIR_PROGRAMME_PENDING {f}: takes {x} from the link programme, which is not final")
    return err, warn


def check_binder(B, emitted, files, trial, out=None, prefix=LEAF_PREFIX):
    """findings() for a Binder.  Which hook the as-built names, or whether it gave a result, does not matter: a die with a KV link leaf is judged
    on the record of its tree.  Types are the ones the bind emits (B.parts, a variant T__vN included), not the plan's.  out: MARK_FILE goes there."""
    if out is not None:
        (Path(out) / MARK_FILE).unlink(missing_ok=True)      # never the mark of an earlier bind
    leaf = {B.parts[B.cpart[i]]["type"] for i, c in enumerate(B.F.cells) if c.module.startswith(prefix) and B.cpart.get(i) in B.parts}
    if not leaf:
        return [], []                                     # another die
    f = Path(B.base) / RECORD_REL
    text = f.read_text() if f.is_file() else None
    rec = {KEY: f"no pair record {RECORD_REL} in {B.base}"} if text is None else json.loads(text)
    marks = {}
    res = findings(rec, leaf, emitted, files, trial, marks)
    if out is not None and marks:
        (Path(out) / MARK_FILE).write_text(json.dumps(dict(schema="opentallas.pair_programme_open.v1", trial=bool(trial), types=marks, record=RECORD_REL,
                                                           record_sha256=text and hashlib.sha256(text.encode()).hexdigest()), indent=1) + "\n")
    return res


def kit_mark(out, t, text):
    """kit-rtl: the mark of type t (text = its bound RTL, whatever file it sits in) from its bind OUT -> dict for kit_rtl.json, {} for a type without the link leaf.  ValueError: the type holds the
    leaf and OUT has no mark for it, or the RTL of the kit is not built with the TXDP the mark names."""
    got = leaf_txdp(text)
    if not got:
        return {}
    try:
        m = json.loads((Path(out) / MARK_FILE).read_text())["types"][t]
        ok = m["state"] in ("open", "final") and (m["state"] == "final" or m["mark"] == MARK)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise ValueError(f"{t} holds the KV link leaf and its bind has no valid {MARK_FILE} mark for it ({type(exc).__name__}: {exc}); bind it again") from exc
    if not ok or m.get("txdp_built") != [v for _i, v in got]:
        raise ValueError(f"{t}: {MARK_FILE} of the bind does not fit the kit's RTL: {m}, kit TXDP {[v for _i, v in got]}")
    return {t: m}


def qc_kit_mark(t, files):
    """the compute end: mark of type t from the bound RTL of its kit (..t_part.sv, ..t_part_bound.sv) -> dict like kit_mark, {} without the leaf.
    A TXDP that is no plain number stays None in the mark: such a kit cannot be compared and is not signed."""
    part = re.compile(r"(?:.*_)?" + re.escape(t) + r"_part(?:_bound)?\.sv")
    got = [v for f in dict.fromkeys(map(str, files)) if part.fullmatch(Path(f).name) and Path(f).is_file()
           for _i, v in leaf_txdp(Path(f).read_text(errors="replace"), QC_LEAF_PREFIX)]
    return {t: dict(state="open", mark=MARK, constant="D2D_TXDP_C", txdp_built=got)} if got else {}


def qc_kit_leaf(kit):
    """names of bound RTL files in KIT/rtl that hold the compute end of the link (a kit made before qc_kit_mark)"""
    return [f.name for f in sorted((Path(kit) / "rtl").glob("*_part*.sv")) if f.is_file() and leaf_txdp(f.read_text(errors="replace"), QC_LEAF_PREFIX)]


def close(mark, image, image_sha):
    """the stop before a signature: every leaf type of the mark against the FINAL common image -> receipt.  ValueError = the kit does not count"""
    raw = Path(image).read_bytes()
    if hashlib.sha256(raw).hexdigest() != image_sha:
        raise ValueError(f"image {image} is not the named one (sha256 {hashlib.sha256(raw).hexdigest()})")
    if (Path(image).parent / "NOT_A_PROOF.txt").exists() or (Path(image).parent.parent / "NOT_A_PROOF.txt").exists():
        raise ValueError(f"image {image} is marked NOT_A_PROOF: a trial image closes nothing")
    doc = json.loads(Path(mark).read_text())
    types = doc.get("types") or doc.get("pair_programme")
    if not types:
        raise ValueError(f"{mark} carries no pair-programme mark")
    const = {m.get("constant", "D2D_TXDP_K") for m in types.values()}
    if len(const) != 1 or not const <= set(CONSTANTS):
        raise ValueError(f"{mark} names {sorted(map(str, const))}, one of {CONSTANTS} expected")
    const = const.pop()
    vals = re.findall(r"\b" + const + r"\s*=\s*([^;]+);", _COMMENT.sub(" ", raw.decode(errors="replace")))
    want = sv_int(vals[0]) if len(vals) == 1 else None
    if want is None:
        raise ValueError(f"image {image}: {const} not found exactly once as a number")
    for t, m in types.items():
        if not m.get("txdp_built") or any(v != want for v in m["txdp_built"]):
            raise ValueError(f"{t} is built with TXDP {m.get('txdp_built')}, the final image has {want:#x}: another netlist, this kit does not count")
    return dict(schema="opentallas.pair_programme_closed.v1", verdict="PASS", types=sorted(types), constant=const, txdp=want, image=str(image), image_sha256=image_sha,
                mark=str(mark), mark_sha256=hashlib.sha256(Path(mark).read_bytes()).hexdigest(),
                still_owed=["full-layout DRC with the final ROM vias", "readback of the ROM via map against the final image"])


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if a and a[0] == "close":
        try:
            _c, mark, image, sha, receipt = a
            Path(receipt).unlink(missing_ok=True)
            Path(receipt).write_text(json.dumps(close(mark, image, sha), indent=1) + "\n")
        except (ValueError, OSError) as exc:
            print(f"PAIR_PROGRAMME_CLOSE FAIL {exc}")
            return 1
        print(f"PAIR_PROGRAMME_CLOSE PASS {receipt}")
        return 0
    if a and a[0] == "qcmark":
        _c, kit, t, dst = a
        mk = qc_kit_mark(t, sorted((Path(kit) / "rtl").glob("*.sv")))
        if not mk:
            print(f"PAIR_PROGRAMME_QCMARK FAIL {kit}: no {QC_LEAF_PREFIX}* leaf in the bound RTL of {t}")
            return 1
        Path(dst).write_text(json.dumps(dict(schema="opentallas.pair_programme_open.v1", pair_programme=mk), indent=1) + "\n")
        print(f"PAIR_PROGRAMME_QCMARK {mk}")
        return 0
    out = Path(a[0])
    fl = [x.strip() for x in (out / "bind.f").read_text().splitlines() if x.strip() and x.strip()[0] not in "+-/#" or x.startswith("/")]
    use = programme_uses(fl)
    for f, x in use:
        print(f"{f}: {x}")
    print(f"PAIR_PROGRAMME_USES {'FOUND ' + str(len(use)) if use else 'NONE'} in {sum(Path(f).is_file() for f in fl)} of {len(fl)} sources")
    return 1 if use or not all(Path(f).is_file() for f in fl) else 0


if __name__ == "__main__":
    sys.exit(main())
