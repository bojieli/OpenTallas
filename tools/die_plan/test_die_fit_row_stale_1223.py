"""TOOLFIX 12-23 (COORD, DIE-KV): a FITS row carries the plan sha it was measured on; `stale` shows a FITS row whose plan changed as STALE (report only)."""
import gzip, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_fit_row as D

P = {"pins": {"a[0]": ["M5", 1.0, 2.0, "E"], "b[0]": ["M5", 1.0, 3.0, "E"]}, "errors": []}
SLOT = (100.0, 50.0)
DB = {"a[0]": ["M5", 1.0, 2.0], "b[0]": ["M5", 1.0, 3.0]}
BBOX = [0, 0, 100.0, 50.0]
SHA = "ab" * 32
HEADER = D.HEADER


def row(P=P, slot=SLOT, plan=True):
    return D.row_for("KV", "u", SHA, "yes", "yes", P, DB, BBOX, slot, plan=D.plan_sha(P, slot) if plan else None)


def test_plan_sha_changes_with_outline_pin_side_pin_position_and_extra_key_but_not_errors():
    base = D.plan_sha(P, SLOT)
    assert D.plan_sha(P, (100.0, 51.0)) != base                                                     # outline
    Q = json.loads(json.dumps(P)); Q["pins"]["a[0]"][3] = "W"
    assert D.plan_sha(Q, SLOT) != base                                                              # pin side
    Q = json.loads(json.dumps(P)); Q["pins"]["a[0]"][2] = 2.5
    assert D.plan_sha(Q, SLOT) != base                                                              # pin position
    Q = json.loads(json.dumps(P)); Q["cuts"] = [[1, 2]]
    assert D.plan_sha(Q, SLOT) != base                                                              # cuts (any other key)
    Q = json.loads(json.dumps(P)); Q["errors"] = ["interior pins 3"]
    assert D.plan_sha(Q, SLOT) == base                                                              # notices are not the plan
    assert D.plan_sha(P, None) != base


def test_row_carries_the_plan_sha_and_old_rows_have_none():
    r = row()
    assert D.verdict_of(r) == "FITS" and D.row_plan(r) == D.plan_sha(P, SLOT) and len(r.split("\t")) == 10
    assert D.row_plan(row(plan=False)) is None
    assert D.row_plan("\t".join(["KV", "u", "yes", "yes", "abababababab", "FITS", "0", "0", "0", "plan ports vs pin dump (die_fit_row)"])) is None


def test_stale_state_cases():
    r = row()
    cur = D.plan_sha(P, SLOT)
    assert D.stale_state(r, cur) == "FITS"
    assert D.stale_state(r, "0" * 12) == "STALE"
    assert D.stale_state(r, None) == "UNKNOWN-CURRENT"
    assert D.stale_state(row(plan=False), cur) == "FITS-NO-PLAN-SHA"
    bad = r.replace("\tFITS\t", "\tOUTLINE\t")
    assert D.stale_state(bad, "0" * 12) == "OUTLINE"                                                # only FITS is judged


def _setup(tmp_path, P2=P, slot2="100\t50"):
    f = tmp_path / "DIE-FIT.tsv"
    f.write_text(HEADER + "\n" + row() + "\n" + row(plan=False).replace("\tu\t", "\tv\t").replace(SHA[:12], "cdcdcdcdcdcd") + "\n")
    so = tmp_path / "SLOT-OUTLINES.tsv"
    so.write_text("# die unit w h\nKV\tu\t%s\nKV\tv\t100\t50\n" % slot2)
    ports = tmp_path / "ports.json"
    ports.write_text(json.dumps({"u": P2, "v": P}))
    return f, so, ports


def test_stale_subcommand_reports_and_never_writes(tmp_path, capsys):
    f, so, ports = _setup(tmp_path)
    before = f.read_text()
    assert D.main(["stale", "--file", str(f), "--slot-outlines", str(so), "--ports", "KV=" + str(ports)]) == 0
    out = capsys.readouterr().out
    assert "DIE KV FITS=1 FITS-NO-PLAN-SHA=1" in out and "STALE " not in out and f.read_text() == before
    # the slot of u changes: its FITS row is STALE now, the legacy row still cannot be judged
    f, so, ports = _setup(tmp_path, slot2="100\t60")
    assert D.main(["stale", "--file", str(f), "--slot-outlines", str(so), "--ports", "KV=" + str(ports)]) == 0
    out = capsys.readouterr().out
    assert "DIE KV FITS-NO-PLAN-SHA=1 STALE=1" in out and "STALE KV u db ababababab" in out and f.read_text() == before
    # a pin side change makes it STALE as well
    Q = json.loads(json.dumps(P)); Q["pins"]["b[0]"][3] = "N"
    f, so, ports = _setup(tmp_path, P2=Q)
    D.main(["stale", "--file", str(f), "--slot-outlines", str(so), "--ports", "KV=" + str(ports)])
    assert "STALE=1" in capsys.readouterr().out


def test_stale_refuses_another_header_and_missing_ports_spec(tmp_path, capsys):
    f, so, ports = _setup(tmp_path)
    f.write_text("die\tunit\n")
    assert D.main(["stale", "--file", str(f), "--slot-outlines", str(so), "--ports", "KV=" + str(ports)]) == 2
    f, so, ports = _setup(tmp_path)
    assert D.main(["stale", "--file", str(f), "--slot-outlines", str(so), "--ports", str(ports)]) == 2


def test_unknown_current_when_the_die_has_no_ports_file(tmp_path, capsys):
    f, so, ports = _setup(tmp_path)
    assert D.main(["stale", "--file", str(f), "--slot-outlines", str(so)]) == 0
    assert "UNKNOWN-CURRENT=1" in capsys.readouterr().out


def test_the_row_the_tool_writes_ends_with_the_plan_sha_of_its_inputs(tmp_path, capsys):
    import test_die_fit_row as T
    Y = "8" * 64
    sub = tmp_path
    ports = {"a": {"pins": {"p[0]": T.pp()}, "errors": []}}
    (sub / "ports.json").write_text(json.dumps(ports))
    (sub / "pins.json").write_text(json.dumps({"sha": Y, "pins": {"p[0]": ["M5", 0.0, 0.0]}, "bbox": [0, 0, 10, 5], "error": None}))
    (sub / "tally.tsv").write_text(T.tally_text(("KV", "a", "yes", "no", "7" * 64)))
    (sub / "cand.tsv").write_text(T.cand_text(("KV", "a", Y)))
    (sub / "slots.tsv").write_text("KV\ta\t10.0\t5.0\tp\n")
    fit = sub / "DIE-FIT.tsv"
    fit.write_text(D.HEADER + "\n")
    args = ["KV", "a", Y, "--ports", str(sub / "ports.json"), "--pins", str(sub / "pins.json"), "--tally", str(sub / "tally.tsv"),
            "--slot-outlines", str(sub / "slots.tsv"), "--candidates", str(sub / "cand.tsv"), "--file", str(fit)]
    assert D.main(args + ["--write"]) == 0
    last = fit.read_text().strip().split("\n")[-1]
    assert D.verdict_of(last) == "FITS" and D.row_plan(last) == D.plan_sha(ports["a"], (10.0, 5.0))
    # the slot outline moves: the same row is STALE against the new plan
    assert D.stale_state(last, D.plan_sha(ports["a"], (10.0, 6.0))) == "STALE"
