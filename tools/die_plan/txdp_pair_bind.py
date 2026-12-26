"""TXDP-PAIR: the two-die check of the QC <-> KV link delays (txdp_sel_check.py) as a stop of the bind.

asbuilt.json (opt-in): "txdp_pair": {"die": "QC", "part_type": "glue", "image": "rtl/.../d2d_cal_image_qc_pair.svh",
                                     "peer": {"part": PART.sv, "straps": bind_parent_id_straps.json, "instance": NAME} or null}
image and peer paths: absolute, or relative to the declared base.  straps / instance of the peer only for a selectable master.
Compared after the emission, from the files this bind wrote: this die against the image, the peer die against the image.
A wrong value stops every bind.  A peer that is null or not there stops a bind that may count; a trial (DO_NOT_COUNT) goes on
and writes DO_NOT_COUNT_TXDP_PEER.json.  A bind of other types only (part_type not emitted) skips the check with one log line."""
import contextlib, io, json
from pathlib import Path

MARK = "DO_NOT_COUNT_TXDP_PEER.json"


def _p(base, s):
    return Path(s) if Path(s).is_absolute() else Path(base) / s


def errors(row, types, base, out, trial, only=None):
    """-> list of error texts (empty = checked or, in a trial, marked).  only: the emitted types of a partial bind, None = all"""
    import txdp_sel_check as C
    out, die = Path(out), row.get("die")
    unknown = set(row) - {"die", "part_type", "image", "peer", "note"}
    if unknown or die not in ("QC", "KV") or not row.get("image") or row.get("part_type") not in types or "peer" not in row:
        return [f"TXDP_PAIR declaration: die QC / KV, a part_type of the plan, image and peer (null if not bound yet) required; got {row}"]
    (out / MARK).unlink(missing_ok=True)          # a mark of an earlier bind in the same folder says nothing about this one
    tn = row["part_type"]; mod = types[tn]["module"]
    if only is not None and tn not in only:
        print(f"bind: TXDP-PAIR SKIP {tn} is not among the types of this bind", flush=True)
        return []
    own = [f for f in (out / "rtl" / f"{mod}__{tn}.sv", out / "rtl" / f"{mod}.sv") if f.is_file()]
    if not own:
        return [f"TXDP_PAIR {tn}: no emitted netlist of module {mod} under {out / 'rtl'}"]
    spec = str(own[0]); man = out / "bind_parent_id_straps.json"
    if man.is_file():
        spec += f":{man}"
    argv, peer, miss = ["--image", str(_p(base, row["image"])), "--" + die.lower(), spec], row["peer"], None
    if peer:
        q = [str(_p(base, peer["part"]))] + ([str(_p(base, peer["straps"]))] if peer.get("straps") else []) + ([peer["instance"]] if peer.get("instance") else [])
        lost = [f for f in q[:2 if peer.get("straps") else 1] if not Path(f).is_file()]
        if lost:
            miss = f"peer file not there: {', '.join(lost)}"
        else:
            argv += ["--kv" if die == "QC" else "--qc", ":".join(q)]
    else:
        miss = "no peer bind declared"
    if miss:
        argv.append("--one-side")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = C.main(argv)
    text = buf.getvalue().strip()
    for l in text.splitlines():
        print(f"bind: TXDP-PAIR {l}", flush=True)
    err = [f"TXDP_PAIR {tn}: " + "; ".join(l for l in text.splitlines() if "FAIL" in l)] if rc else []
    if miss:
        if trial:
            (out / MARK).write_text(json.dumps(dict(why=miss, declared=row), indent=1) + "\n")
            print(f"bind: TXDP-PAIR WARN {miss}: this trial is marked DO_NOT_COUNT_TXDP_PEER.json", flush=True)
        else:
            err.append(f"TXDP_PAIR {tn}: {miss}; a bind that may count needs both dies")
    return err
