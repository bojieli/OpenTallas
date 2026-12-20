"""Private replay of four reviewed S81 C3 rr_h1 signal-wire fixes.

Set RRH1_SOURCE to the read-only original ODB and RRH1_OUT to a new directory
on a separate writable mount. Use the same OpenROAD build as the reviewed trial.
Run openroad -python -no_init -exit rrh1_signal_replay.py. No flow hooks, waivers
or credits. Rebind the router report, extract RC, rerun timing, equivalence, PG,
short and DRC checks before considering a release of the resulting database.
"""
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from native_pin_landing import require, sha, state, wire_ops  # noqa: E402
from band_wire_combine import encode  # noqa: E402

SOURCE = "016f78086baf43f40bfa035d957479d3796e2de480c71ca0630914223b49bd83"
TRIAL = "568d65aa2fe2199e70c8962474893988018f7999c7e11134a0b3ee5487a81f0c"
BEFORE = "2cdbd21da10dff2e34ad9a50b10507c8305a989758a0b1472e54ff3d197b999c"
AFTER = "61d634fbca6875555ad047cabfaffc8dbe0a5dcd11d415e6a8f8c3dca6fbef5b"
LANDING = "_056932_"
# Layer, via anchor, before and after RECT offsets in nm. A missing RECT
# removes only its separate three-op patch, never the underlying stack.
CAPS = {
    "_060915_": ("M2", 65799, 97011, (14, -9, 32, 9), None),
    "_060918_": ("M2", 65853, 97047, (-23, -9, 0, 9), (0, -9, 23, 9)),
    r"u_hash.g_45_9_5\[12\]": ("M2", 141669, 175185, (-23, -9, 0, 9), (-23, -9, 33, 9)),
    "u_hash.u_g_27_9_2/_05_": ("M3", 33129, 69849, (-9, -20, 9, 0), (-9, -20, 9, 45)),
}


def fingerprint(wires):
    # Wire decoder junction indices are offsets, renumbered by the encoder.
    simple = {name: [o if o[0] == "rect" else o[:-1] for o in ops] for name, ops in wires.items()}
    return hashlib.sha256(json.dumps(simple, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def moved(ops):
    """Shift one M2 segment, both vias and the connecting M3 endpoint up one track."""
    result = []
    hits = []
    for o in ops:
        if o[0] == "path":
            layer = o[1]
        if o[0] == "pt" and o[2] == 184257 and o[1] in (137673, 138069):
            hits.append((layer, o[1]))
            o = ("pt", o[1], 184293, o[3])
        result.append(o)
    require(hits == [("M3", 138069), ("M2", 137673), ("M2", 138069),
                     ("M2", 138069), ("M1", 137673)], "unexpected landing topology")
    return result


def capped(ops, spec):
    layer, x, y, old, new = spec
    indices = [i for i in range(len(ops) - 2)
               if ops[i] == ("path", layer, "ROUTED", None) and ops[i+1][:3] == ("pt", x, y)
               and ops[i+2] == ("rect", *old) and (i+3 == len(ops) or ops[i+3][0] == "path")]
    require(len(indices) == 1, "absent, compound or ambiguous cap")
    i = indices[0]
    if new is None:
        return ops[:i] + ops[i+3:]
    return ops[:i+2] + [("rect", *new)] + ops[i+3:]


def edits(wires):
    require(fingerprint(wires) == BEFORE, "wire preimage mismatch")
    changed = {LANDING: moved(wires[LANDING])}
    for name, spec in CAPS.items():
        changed[name] = capped(wires[name], spec)
    require(fingerprint(changed) == AFTER, "unexpected wire delta")
    return changed


def read(odb, path):
    db = odb.dbDatabase.create()
    odb.read_db(db, str(path))
    block = db.getChip().getBlock()
    require(block.getName() == "dsdv_eng_rr_h1" and block.getDbUnitsPerMicron() == 1000, "unexpected block")
    nets = {name: block.findNet(name) for name in (LANDING, *CAPS)}
    for name, net in nets.items():
        require(net and str(net.getSigType()) == "SIGNAL" and not net.isDoNotTouch(), name)
    return db, block, nets, {name: wire_ops(odb, net) for name, net in nets.items()}


def replay(source, out):
    require(sha(source) == SOURCE, "wrong original ODB")
    out.mkdir()
    (out / "DO_NOT_COUNT").touch()
    import odb
    db, block, nets, before = read(odb, source)
    changes = edits(before)
    expected = {n: state(nets[n], ops) for n, ops in changes.items()}
    for name, ops in changes.items():
        encode(odb, block, db.getTech(), nets[name], [ops])
    with tempfile.TemporaryDirectory(dir=out) as temp:
        candidate = Path(temp) / "trial.odb"
        odb.write_db(db, str(candidate))
        require(sha(candidate) == TRIAL, "unexpected output bytes")
        db2, block2, loaded, wires = read(odb, candidate)
        require({n: state(loaded[n], ops) for n, ops in wires.items()} == expected, "readback differs")
        require(sha(source) == SOURCE, "source changed during replay")
        os.link(candidate, out / "trial.odb")
    print("Private rr_h1 candidate", TRIAL)


if __name__ == "__main__":
    replay(Path(os.environ["RRH1_SOURCE"]), Path(os.environ["RRH1_OUT"]))
