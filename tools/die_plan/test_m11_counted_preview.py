"""Preview-only contract. The arm remeasurement itself has test_m11_exception.py."""
from argparse import Namespace
import hashlib
import json
from pathlib import Path
import pytest

import m11_counted_preview as p


@pytest.fixture
def case(monkeypatch):
    u = "ot_s81sl_leaf__t7"
    kit = "/project/full/gen/" + u
    k9 = "/project/m9/gen/" + u
    args = Namespace(unit=u, kit=kit, m9_kit=k9, m9_fail_cite=k9 + "/log:1",
                     original_host="old", coord_ref="COORD")
    db = "b" * 64
    raw = json.dumps(dict(stage=1, name="dp_" + u, max_layer_used="M11",
                          inputs=dict(kit=kit, odb_sha256=db,
                                      odb=str(Path(p.m.placed_db(kit)).with_name("6_final.odb"))))).encode()
    rec = hashlib.sha256(raw).hexdigest()
    reason = "old:" + kit + "/run/logs/grt " + p.m.bind_text(kit, "a" * 64)
    row = [u, "M11", reason, "LANE", "arm (not counted)", "S81", "-"]
    ledger = "\t".join(row) + "\n"
    tally = ("# date\ndie\tunit\tstage1\todb_sha256\trecord\n"
             f"S81\t{u}\tyes\t{db}\t{rec}\n")
    data = {kit + "/stage1/signoff.json": raw,
            k9 + "/resume.json": b'{"schema":"opentallas.kw_stage_resume.v1","start":"grt","reused_steps":["cts"]}',
            k9 + "/log": b"[INFO GRT-0021] Max routing layer: M9"}
    fs = Namespace(host="new", read=data.get, sha256=lambda _: db, mtime=lambda _: 100,
                   glob=lambda *_: [p.m.placed_db(k9)])
    row[2] = reason.replace("old:", "new:")
    monkeypatch.setattr(p.m, "build_row", lambda *_: row)
    return [ledger, tally, args, fs], data, row


def test_append(case):
    inputs, _, row = case
    result = p.preview(*inputs)
    assert result.splitlines()[2] == "@@ -1,0 +2 @@"
    assert result.splitlines()[3] == "+" + inputs[0].strip().replace(
        "arm (not counted)\tS81\t-", "counted at stage 1 (cited db)\tS81\t" + "b" * 12)
    assert len(result.splitlines()) == 4
    assert row[4] == "arm (not counted)"


@pytest.mark.parametrize("bad", ["dup", "counted", "owner", "die", "bind", "record", "db", "hash",
                                 "tier", "stage", "missing", "resume", "cts", "layer", "moved", "arm"])
def test_refused(case, bad):
    inputs, data, row = case
    ledger, tally, args, fs = inputs
    resume = args.m9_kit + "/resume.json"
    if bad == "dup":
        inputs[0] += ledger
    elif bad == "counted":
        inputs[0] = ledger.replace("arm (not counted)", "counted")
    elif bad == "owner":
        inputs[0] = ledger.replace("LANE", "-")
    elif bad == "die":
        inputs[0] = ledger.replace("S81", "-")
    elif bad == "bind":
        inputs[0] = ledger.replace("[bind", "[bogus")
    elif bad == "record":
        inputs[1] = tally[:-3] + "zz\n"
    elif bad == "db":
        inputs[1] = tally.replace("b" * 64, "c" * 64)
    elif bad == "hash":
        fs.sha256 = lambda _: "c" * 64
    elif bad == "tier":
        inputs[1] = tally.replace("yes", "no")
    elif bad == "stage":
        fs.mtime = lambda path: 101 if path.endswith("odb") else 100
    elif bad == "missing":
        fs.glob = lambda *_: []
    elif bad == "resume":
        data[resume] = data[resume].replace(b"grt", b"place")
    elif bad == "cts":
        data[resume] = data[resume].replace(b"cts", b"place")
    elif bad == "layer":
        data[args.m9_kit + "/log"] += b"\n[INFO GRT-0021] Max routing layer: M11"
    elif bad == "moved":
        args.original_host = "different"
    elif bad == "arm":
        row[2] += "changed cite"
    with pytest.raises(ValueError):
        p.preview(*inputs)


def test_strict_replay_of_legacy_arm(case):
    inputs, data, row = case
    base = "same base 4_cts.odb sha256 " + "a" * 64
    it = "; same congestion iterations 15"
    resume_sha = hashlib.sha256(data[inputs[2].m9_kit + "/resume.json"]).hexdigest()
    inputs[0] = inputs[0].replace("old:", base + it + ") old:")
    row[2] = (base + "; M9 4_cts.odb sha256 " + "a" * 64 + it +
              "; GRT reusing CTS, resume.json sha256 " + resume_sha + ") " + row[2])
    assert "counted at stage 1" in p.preview(*inputs)
    row[2] = row[2].replace(resume_sha, "c" * 64)
    with pytest.raises(ValueError):
        p.preview(*inputs)
