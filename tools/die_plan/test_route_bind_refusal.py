"""route_bind check reports WHY it refuses (12-19, tooling PR e): one ROUTE_BIND REFUSED <code> <sha12> <text> line, exit 3, never a
receipt; the reader takes only the entry of this database.  The router session is a fake runner that writes the logs of a
database holding the obstruction lines it is given."""
import functools
import hashlib
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_bind as RB  # noqa: E402

OBS = "M2 100 200 300 400 u1 0 0"
IMG = "img"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def fake_runner(lines_by_odb):
    """lines_by_odb: file content -> the OT_OBS lines the check / probe session of that database prints"""
    def runner(cmd, log):
        work = Path(log).parent
        joined = " ".join(str(c) for c in cmd)
        src = None
        for c in cmd:
            if str(c).startswith("type=bind,source=") and ",target=/in/final.odb" in str(c):
                src = Path(str(c).split("source=")[1].split(",")[0])
        text = src.read_text() if src else ""
        lines = lines_by_odb.get(text, [])
        body = "OT_OBSTRUCTIONS %d\nOT_HOOK_BLOCKAGES 0\n%s" % (len(lines), "".join("OT_OBS %s\n" % x for x in lines))
        if "/w/check.tcl" in joined:
            log.write_text(body + "OT_CHECK_DONE\n[INFO DRT-0199]   Number of violations = 0.\n")
            (work / "check.drc.rpt").write_text("")
            (work / "after.odb").write_text(text)
        elif "/w/probe.tcl" in joined:
            log.write_text(body + "OT_PROBE_DONE\n")
        elif "route_digest.py" in joined:
            (work / "check_digest.json").write_text(json.dumps(dict(schema="opentallas.route_digest.v2", equal=True, wire_form=dict(seed=dict(nets={}), final=dict(nets={})),
                                                                  opens=dict(open=0, checked=7, unresolved=0))))
            log.write_text("")
        else:
            raise AssertionError(cmd)
        return 0
    return runner


@pytest.fixture
def cli(monkeypatch):
    def setup(lines_by_odb):
        monkeypatch.setattr(RB, "check_only", functools.partial(RB.check_only, runner=fake_runner(lines_by_odb), mem=64))
    return setup


def mk(tmp_path, name, text):
    d = tmp_path / name
    d.mkdir()
    p = d / "6_final.odb"
    p.write_text(text)
    return p


def entries(odb):
    f = odb.parent / "route_binding.json"
    return json.loads(f.read_text())["entries"] if f.is_file() else []


def run(capsys, *args):
    rc = RB.main(["check", "--image", IMG, *map(str, args)])
    return rc, capsys.readouterr().out


def test_obstruction_without_base_is_refused_with_a_line_exit_3_and_no_receipt(tmp_path, cli, capsys):
    odb = mk(tmp_path, "a", "db-a")
    cli({"db-a": [OBS]})
    rc, out = run(capsys, "--odb", odb)
    first = out.splitlines()[0]
    assert rc == 3
    assert first.startswith("ROUTE_BIND REFUSED obstructions %s " % sha(odb)[:12])
    assert "pass --base-odb and --base-sha256 (counted sha, tally col 9)" in first
    assert len(out.splitlines()) == 1 and entries(odb) == []


def test_base_holding_the_identical_obstruction_and_the_right_sha_gives_an_ok_line_and_the_entry(tmp_path, cli, capsys):
    odb, base = mk(tmp_path, "a", "db-a"), mk(tmp_path, "b", "db-base")
    cli({"db-a": [OBS], "db-base": [OBS]})
    rc, out = run(capsys, "--odb", odb, "--base-odb", base, "--base-sha256", sha(base))
    assert rc == 0
    assert out.splitlines()[0] == "ROUTE_BIND OK sha %s drc 0 obstructions 1 design 1" % sha(odb)[:12]
    e = entries(odb)
    assert len(e) == 1 and e[0]["design_obstructions"]["count"] == 1 and e[0]["odb_sha256"] == sha(odb)


def test_a_base_sha_that_does_not_match_the_base_file_is_refused(tmp_path, cli, capsys):
    odb, base = mk(tmp_path, "a", "db-a"), mk(tmp_path, "b", "db-base")
    cli({"db-a": [OBS], "db-base": [OBS]})
    rc, out = run(capsys, "--odb", odb, "--base-odb", base, "--base-sha256", "0" * 64)
    assert rc == 3 and out.startswith("ROUTE_BIND REFUSED base-sha-mismatch %s " % sha(odb)[:12])
    assert entries(odb) == []


def test_a_missing_base_file_is_refused(tmp_path, cli, capsys):
    odb = mk(tmp_path, "a", "db-a")
    cli({"db-a": [OBS]})
    rc, out = run(capsys, "--odb", odb, "--base-odb", tmp_path / "nope.odb", "--base-sha256", "1" * 64)
    assert rc == 3 and out.startswith("ROUTE_BIND REFUSED base-missing ") and entries(odb) == []


def test_a_base_that_misses_the_obstruction_refuses_as_obstructions(tmp_path, cli, capsys):
    odb, base = mk(tmp_path, "a", "db-a"), mk(tmp_path, "b", "db-base")
    cli({"db-a": [OBS], "db-base": []})
    rc, out = run(capsys, "--odb", odb, "--base-odb", base, "--base-sha256", sha(base))
    assert rc == 3 and out.startswith("ROUTE_BIND REFUSED obstructions ") and entries(odb) == []


def test_an_oom_and_a_failed_router_have_their_own_codes(tmp_path, monkeypatch, capsys):
    odb = mk(tmp_path, "a", "db-a")

    def oom(*a, **k):
        raise RB.Oom("session", 128)

    def failed(*a, **k):
        raise RuntimeError("router check-only did not run")
    monkeypatch.setattr(RB, "check_only", oom)
    rc, out = run(capsys, "--odb", odb)
    assert rc == 3 and out.startswith("ROUTE_BIND REFUSED oom %s re-check needs 128 GB" % sha(odb)[:12])
    monkeypatch.setattr(RB, "check_only", failed)
    rc, out = run(capsys, "--odb", odb)
    assert rc == 3 and out.startswith("ROUTE_BIND REFUSED router-failed %s " % sha(odb)[:12])


def test_an_unexpected_error_is_not_a_refusal_and_usage_stays_2(tmp_path, monkeypatch):
    odb = mk(tmp_path, "a", "db-a")

    def boom(*a, **k):
        raise KeyError("x")
    monkeypatch.setattr(RB, "check_only", boom)
    with pytest.raises(KeyError):
        RB.main(["check", "--image", IMG, "--odb", str(odb)])
    with pytest.raises(SystemExit) as e:
        RB.main(["check", "--image", IMG])
    assert e.value.code == 2


def test_the_reader_takes_only_the_entry_of_this_database_never_the_last_one(tmp_path, cli, capsys):
    d = tmp_path / "shared"
    d.mkdir()
    a, b = d / "a.odb", d / "b.odb"
    a.write_text("db-a")
    b.write_text("db-b")
    cli({"db-a": [], "db-b": []})
    assert run(capsys, "--odb", a)[0] == 0
    assert run(capsys, "--odb", b)[0] == 0                 # the last entry of the file is b's
    a.write_text("db-c")                                   # a is now other bytes: it has no receipt
    assert RB.receipt_for(d, sha(a)) is None and RB.receipt_for(d, sha(b))[1]["odb_sha256"] == sha(b)
    log = tmp_path / "rb.log"
    log.write_text("noise\nROUTE_BIND REFUSED obstructions abc held 3\n")
    rc = RB.main(["read", "--odb", str(a), "--log", str(log)])
    out = capsys.readouterr().out
    assert rc == 3 and out.strip() == "ROUTE_BIND NO RECEIPT ROUTE_BIND REFUSED obstructions abc held 3"
    rc = RB.main(["read", "--odb", str(b)])
    assert rc == 0 and capsys.readouterr().out.startswith("ROUTE_BIND OK sha %s" % sha(b)[:12])


MARKER = "violation type: Metal Spacing\n\tsrcs: net:a\n\tbbox = (1.0000, 2.0000) - (1.1000, 2.0000) on Layer M3\n"


def checked(tmp_path, cli, capsys):
    odb = mk(tmp_path, "a", "db-a")
    cli({"db-a": []})
    assert run(capsys, "--odb", odb)[0] == 0
    return odb


def test_read_refuses_a_hand_written_entry_without_written_by(tmp_path, cli, capsys):
    odb = checked(tmp_path, cli, capsys)
    f = odb.parent / "route_binding.json"
    d = json.loads(f.read_text())
    del d["entries"][0]["written_by"]
    f.write_text(json.dumps(d))
    assert RB.main(["read", "--odb", str(odb)]) == 3
    assert capsys.readouterr().out.startswith("ROUTE_BIND NO RECEIPT")


def test_read_refuses_a_receipt_whose_report_changed_afterwards(tmp_path, cli, capsys):
    odb = checked(tmp_path, cli, capsys)
    assert RB.main(["read", "--odb", str(odb)]) == 0 and capsys.readouterr().out.startswith("ROUTE_BIND OK")
    next(odb.parent.glob("route_binding.*.drc.rpt")).write_text(MARKER)
    assert RB.main(["read", "--odb", str(odb)]) == 3
    assert capsys.readouterr().out.startswith("ROUTE_BIND NO RECEIPT")


def test_read_reports_the_worst_verified_entry_not_the_last_and_the_ok_line_carries_its_drc(tmp_path, capsys):
    odb = mk(tmp_path, "a", "db-a")
    s = sha(odb)
    rpt, log, zero = tmp_path / "r.rpt", tmp_path / "r.log", tmp_path / "zero.log"
    rpt.write_text(MARKER * 7)
    log.write_text("")
    zero.write_text("[INFO DRT-0199]   Number of violations = 0.\n")
    RB.router_receipt(odb, rpt, "t", log, antenna=0, obstructions=0)                    # the router entry: drc 7
    sd = odb.parent / "signoff1"                                                        # a later, better record of the same database
    sd.mkdir()
    ev = RB.write_evidence(sd, s, "", zero)
    (sd / "signoff.json").write_text(json.dumps(dict(route=dict(binding=dict(schema=RB.SCHEMA, odb_sha256=s, state="RECHECKED", drc=0,
                                                                              evidence=ev)))))
    assert RB.find_receipt(odb.parent, None, s)["drc"] == 7
    assert RB.main(["read", "--odb", str(odb)]) == 0
    assert capsys.readouterr().out.startswith("ROUTE_BIND OK sha %s drc 7 " % s[:12])


def test_read_of_a_missing_odb_never_falls_back_to_another_entry(tmp_path, cli, capsys):
    odb = checked(tmp_path, cli, capsys)
    assert RB.main(["read", "--odb", str(odb.parent / "gone.odb")]) == 3
    assert capsys.readouterr().out.startswith("ROUTE_BIND NO RECEIPT")


def test_the_cli_check_survives_a_check_only_that_left_no_entry(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(RB, "check_only", lambda *a, **k: "receipt")
    assert RB.main(["check", "--image", IMG, "--odb", str(tmp_path / "none.odb")]) == 0


NINE = {"path", "kind", "drc", "added", "antenna", "how", "rechecked", "evidence", "dir"}


def test_find_receipt_returns_exactly_its_nine_keys(tmp_path, cli, capsys):
    odb = checked(tmp_path, cli, capsys)
    assert set(RB.find_receipt(odb.parent, None, sha(odb))) == NINE
    assert set(RB.find_receipt_entry(odb.parent, None, sha(odb))[0]) == NINE


def test_a_signoff_binding_receipt_block_stays_nine_keys_over_three_resigns(tmp_path):
    import shutil
    from test_route_bind import Kit, odb as mkodb
    k = Kit(tmp_path)
    p = mkodb(k.base / "6_final.odb")
    (tmp_path / "r.rpt").write_text("")
    (tmp_path / "r.log").write_text("routed\n[INFO DRT-0199]   Number of violations = 0\n")
    RB.router_receipt(p, tmp_path / "r.rpt", "t", tmp_path / "r.log", antenna=0, obstructions=0)
    sizes = []
    for i in range(3):
        rec, c = k.signoff()
        r = rec["route"]["binding"].get("receipt")
        assert r and set(r) == NINE, (i, sorted(r or []), c)
        sizes.append(len(json.dumps(r)))
        shutil.copytree(k.out, k.base / ("signoff%d" % i))             # the earlier record the next sign-off may read
    assert max(sizes) < 1.2 * min(sizes), sizes


def test_the_ok_line_takes_drc_from_the_receipt_not_the_entry():
    got = ({"drc": 5}, {"odb_sha256": "ab" * 32, "drc": 9, "obstructions": 2, "design_obstructions": {"count": 1}})
    assert RB.ok_line(got) == "ROUTE_BIND OK sha %s drc 5 obstructions 2 design 1" % ("ab" * 6)


def test_read_never_matches_a_sha_by_its_12_hex_prefix(tmp_path, cli, capsys):
    odb = checked(tmp_path, cli, capsys)
    f = odb.parent / "route_binding.json"
    d = json.loads(f.read_text())
    d["entries"][0]["odb_sha256"] = sha(odb)[:12] + "0" * 52              # same prefix, other bytes
    f.write_text(json.dumps(d))
    assert RB.main(["read", "--odb", str(odb)]) == 3
    assert capsys.readouterr().out.startswith("ROUTE_BIND NO RECEIPT")


def test_read_names_the_last_refusal_of_the_log_not_the_first(tmp_path, capsys):
    odb = tmp_path / "x.odb"
    odb.write_text("x")
    log = tmp_path / "rb.log"
    log.write_text("ROUTE_BIND REFUSED oom abc first\nretry\nROUTE_BIND REFUSED obstructions abc second\n")
    assert RB.main(["read", "--odb", str(odb), "--log", str(log)]) == 3
    assert capsys.readouterr().out.strip().endswith("obstructions abc second")
