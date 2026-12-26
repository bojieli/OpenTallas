#!/usr/bin/env python3
"""pair_programme_pending.py (KV-HUB-HGI 12-25, COORD ruling 19:07 PST): counting binds of the KV die while the common link image is not final.

The pair record (bind/kvbind1025/pair_image_txdp.json) holds two kinds of facts.  The TRANSPORT values (D2D_TXDP_K, XDIE_SEAM_K, HOST_REC_RT,
EMB_RT) follow from the landed lanes alone.  The PROGRAMME (token period, compute include, boot image, calendar ROM) needs the frozen boot values
of both dies.  A record with "programme_pending" is good for every type except the one that holds the link leaf:

  * a counting bind that emits that type stops (PAIR_PROGRAMME_PENDING); a DO_NOT_COUNT bind (--trial / OT_BIND_TRIAL=1) says so and goes on;
  * the emitted sources may not take anything of the programme: an `include of the pair image or a memory file loaded by the RTL stops the bind
    whatever the type is, because that block would change when the programme becomes final.

usage: pair_programme_pending.py BIND_OUT [RECORD]    the second check on an existing bind (exit 1 on a finding)
"""
import json
import re
import sys
from pathlib import Path

RECORD_REL = "physical/die_plan/qwen_kvsys/bind/kvbind1025/pair_image_txdp.json"
KEY = "programme_pending"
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


def findings(record, leaf_types, emitted, files, trial):
    """-> (errors, warnings).  leaf_types: types that hold the link leaf; emitted: set of emitted types, None = the whole die"""
    why = (record or {}).get(KEY)
    if not why:
        return [], []
    err, warn = [], []
    for t in sorted(leaf_types):
        if emitted is None or t in emitted:
            (warn if trial else err).append(f"PAIR_PROGRAMME_PENDING {t}: holds the link leaf and the common link image is not final ({why}); "
                                            "only a DO_NOT_COUNT bind (--trial) of this type is allowed")
    if not leaf_types:
        err.append("PAIR_PROGRAMME_PENDING: the bound die has no link leaf, the record cannot be judged")
    for f, x in programme_uses(files):
        (warn if trial else err).append(f"PAIR_PROGRAMME_PENDING {f}: takes {x} from the link programme, which is not final")
    return err, warn


def check_binder(B, emitted, files, trial, prefix="qkd_d2d_static"):
    """findings() for a Binder.  Which hook the as-built names, or whether it gave a result, does not matter: a die with a KV link leaf is judged
    on the record of its tree.  Types are the ones the bind emits (B.parts, a variant T__vN included), not the plan's."""
    leaf = {B.parts[B.cpart[i]]["type"] for i, c in enumerate(B.F.cells) if c.module.startswith(prefix) and B.cpart.get(i) in B.parts}
    if not leaf:
        return [], []                                     # another die
    f = Path(B.base) / RECORD_REL
    if not f.is_file():
        return findings({KEY: f"no pair record {RECORD_REL} in {B.base}"}, leaf, emitted, files, trial)
    return findings(json.loads(f.read_text()), leaf, emitted, files, trial)


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    out = Path(a[0])
    fl = [x.strip() for x in (out / "bind.f").read_text().splitlines() if x.strip() and x.strip()[0] not in "+-/#" or x.startswith("/")]
    use = programme_uses(fl)
    for f, x in use:
        print(f"{f}: {x}")
    print(f"PAIR_PROGRAMME_USES {'FOUND ' + str(len(use)) if use else 'NONE'} in {sum(Path(f).is_file() for f in fl)} of {len(fl)} sources")
    return 1 if use or not all(Path(f).is_file() for f in fl) else 0


if __name__ == "__main__":
    sys.exit(main())
