"""col_route_gate + col4pg.sh tail (COL4PG-FIX 12-30).  route_bind is stubbed by a small script in a fake die-plan folder; the
control with the real router (a planted short) is not a unit test, see the pull request."""
import hashlib
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import col_route_gate as G  # noqa: E402

STUB = """import hashlib, os, sys
a = sys.argv
odb = a[a.index("--odb") + 1]
sha = hashlib.sha256(open(odb, "rb").read()).hexdigest()
open(odb + ".argv", "w").write(" ".join(a[1:]))
print(os.environ["STUB_OUT"].replace("@SHA@", sha[:12]))
sys.exit(int(os.environ.get("STUB_RC", "0")))
"""
OK = "ROUTE_BIND OK sha @SHA@ drc 0 obstructions 0 design 0"


@pytest.fixture
def work(tmp_path):
    (tmp_path / "route_bind.py").write_text(STUB)
    (tmp_path / "6_final.odb").write_bytes(b"edited")
    return tmp_path


def run_check(work, monkeypatch, out, rc=0):
    monkeypatch.setenv("STUB_OUT", out)
    monkeypatch.setenv("STUB_RC", str(rc))
    return G.main(["check", "--die-plan", str(work), "--odb", str(work / "6_final.odb"), "--image", "i",
                   "--log", str(work / "bindcheck.log")])


def test_check_passes_on_ok_drc_0(work, monkeypatch):
    assert run_check(work, monkeypatch, OK) == 0


@pytest.mark.parametrize("out,rc", [
    ("ROUTE_BIND REFUSED base-sha-mismatch @SHA@ needs --base-sha256", 3),
    ("ROUTE_BIND REFUSED oom @SHA@ re-check needs 42 GB", 3),
    ("ROUTE_BIND REFUSED router-rewired @SHA@ 3 nets", 3),
    ("ROUTE_BIND REFUSED router-failed @SHA@ DRT-0047", 3),
    ("ROUTE_BIND TIMEOUT @SHA@ killed", 4),
    ("Traceback", 1),
    (OK, 1),
    ("/w/route_binding.json", 0),                                       # exit 0 without an OK line
    (OK.replace("drc 0", "drc 3"), 0),                                  # markers
    ("ROUTE_BIND OK sha 000000000000 drc 0 obstructions 0 design 0", 0),    # another database
])
def test_check_stops(work, monkeypatch, capsys, out, rc):
    assert run_check(work, monkeypatch, out, rc) == G.STOP
    assert capsys.readouterr().out.strip().splitlines()[-1].startswith("C3 STOP ")


def preflight(work, monkeypatch, mem="64", counted=None, extra=()):
    stubs = dict(route_bind="import os\ndef mem_cap_gb():\n    return int(os.environ['STUB_MEM'])\n",
                 route_bind_need="def demand_gb(n):\n    return 42\n")
    die = work / "die"
    die.mkdir(exist_ok=True)
    for name, text in stubs.items():
        (die / (name + ".py")).write_text(text)
        monkeypatch.delitem(sys.modules, name, raising=False)
    monkeypatch.setattr(sys, "path", list(sys.path))
    monkeypatch.setenv("STUB_MEM", mem)
    if counted is not None:
        (work / "counted.sha").write_text(counted + "\n")
    rc = G.main(["preflight", "--die-plan", str(die), "--counted-sha-file", str(work / "counted.sha"), "--candidate", "",
                 "--candidate", str(work / "other.odb"), "--candidate", str(work / "6_final.odb"),
                 "--args-out", str(work / "gate.args"), *extra])
    for name in stubs:
        sys.modules.pop(name, None)
    return rc


def test_preflight_picks_the_candidate_with_the_counted_sha(work, monkeypatch):
    (work / "other.odb").write_bytes(b"a chained database, not the counted one")
    want = hashlib.sha256(b"edited").hexdigest()
    assert preflight(work, monkeypatch, counted=want) == 0
    assert (work / "gate.args").read_text().split() == ["--base-odb", str(work / "6_final.odb"), "--base-sha256", want]


@pytest.mark.parametrize("counted,mem", [("", "64"), ("abc", "64"), ("0" * 64, "64"),
                                         (hashlib.sha256(b"edited").hexdigest(), "41")])
def test_preflight_stops(work, monkeypatch, counted, mem):
    assert preflight(work, monkeypatch, mem=mem, counted=counted) == G.STOP
    assert not (work / "gate.args").exists()


def test_preflight_without_counted_sha(work, monkeypatch):
    assert preflight(work, monkeypatch) == 0
    assert (work / "gate.args").read_text() == ""


def uncounted(work, monkeypatch, record_of="routed.odb", change_base=False, counted=False):
    """routed database -> recorded -> edited; then the check of the edited database -> (rc, argv route_bind got or None)"""
    routed, edited = work / "routed.odb", work / "6_final.odb"
    routed.write_bytes(b"routed")
    (work / "rpt").write_text("")
    if record_of:
        assert G.main(["routed", "--routed-db", str(work / record_of), "--drc-rpt", str(work / "rpt"),
                       "--record", str(work / "routed.base")]) == 0
    if change_base:
        routed.write_bytes(b"routed, then changed")
    if counted:
        (work / "counted.sha").write_text("0" * 64)
    (work / "gate.args").write_text("")
    monkeypatch.setenv("STUB_OUT", OK)
    rc = G.main(["check", "--die-plan", str(work), "--odb", str(edited), "--image", "i", "--args-file", str(work / "gate.args"),
                 "--counted-sha-file", str(work / "counted.sha"), "--routed-record", str(work / "routed.base"),
                 "--log", str(work / "bindcheck.log")])
    argv = work / "6_final.odb.argv"
    return rc, argv.read_text() if argv.exists() else None


def test_uncounted_base_is_the_routed_db(work, monkeypatch, capsys):
    rc, argv = uncounted(work, monkeypatch)
    assert rc == 0
    assert "--base-odb %s --base-sha256 %s" % (work / "routed.odb", hashlib.sha256(b"routed").hexdigest()) in argv
    assert "C3 GATE base: ROUTED database, NOT a counted record" in capsys.readouterr().out


@pytest.mark.parametrize("kw,why", [
    (dict(change_base=True), "changed after it was recorded"),
    (dict(record_of="6_final.odb"), "taken after the edit"),
    (dict(record_of=None), "no routed-database record"),
    (dict(counted=True), "counted.sha is expected")])
def test_uncounted_controls(work, monkeypatch, capsys, kw, why):
    rc, argv = uncounted(work, monkeypatch, **kw)
    assert rc == G.STOP and argv is None          # route_bind is not even started
    assert why in capsys.readouterr().out


def test_counted_base_wins_over_the_routed_record(work, monkeypatch, capsys):
    (work / "routed.base").write_text("not used")
    (work / "gate.args").write_text("--base-odb\n/c.odb\n--base-sha256\nabc\n")
    monkeypatch.setenv("STUB_OUT", OK)
    assert G.main(["check", "--die-plan", str(work), "--odb", str(work / "6_final.odb"), "--image", "i",
                   "--args-file", str(work / "gate.args"), "--routed-record", str(work / "routed.base"),
                   "--log", str(work / "l")]) == 0
    assert "C3 GATE base: COUNTED record /c.odb" in capsys.readouterr().out


def test_preflight_no_base(work, monkeypatch):
    assert preflight(work, monkeypatch, extra=["--no-base"]) == 0
    assert (work / "gate.args").read_text() == ""


@pytest.mark.parametrize("state,drc,same,rc", [
    ("BOUND-RECEIPT", 0, True, 0), ("UNBOUND", 0, True, G.STOP), ("BOUND-GEOMETRY", 0, True, G.STOP),
    ("BOUND-RECEIPT", 2, True, G.STOP), ("BOUND-RECEIPT", None, True, G.STOP), ("BOUND-RECEIPT", 0, False, G.STOP)])
def test_record(work, state, drc, same, rc):
    sha = hashlib.sha256(b"edited").hexdigest() if same else "0" * 64
    (work / "signoff.json").write_text(json.dumps(dict(route=dict(binding=dict(state=state, drc=drc, odb_sha256=sha)))))
    assert G.main(["record", "--odb", str(work / "6_final.odb"), "--signoff", str(work / "signoff.json")]) == rc


def test_script_writes_no_receipt_and_gates_the_signoff():
    s = (HERE / "col4pg.sh").read_text()
    assert "router_receipt" not in s and "route_bind.py check --odb" not in s
    lines = s.splitlines()

    def at(pattern):
        got = [i for i, ln in enumerate(lines) if re.search(pattern, ln)]
        assert len(got) == 1, (pattern, got)
        assert lines[got[0]].rstrip().endswith("|| exit 6") or "signoff.py run" in lines[got[0]], lines[got[0]]
        return got[0]
    pre, drop = at(r"\$GATE preflight "), next(i for i, ln in enumerate(lines) if ln.startswith("bash $B/wv/dropshort3.sh"))
    check, sign, rec = at(r"\$GATE check "), at(r"signoff\.py run "), at(r"\$GATE record ")
    routed = at(r"\$GATE routed --routed-db \$DB ")
    assert pre < routed < drop < check < sign < rec
    assert not any(ln.startswith("DB=") or "; DB=$C/drop" in ln for ln in lines[routed:drop])
