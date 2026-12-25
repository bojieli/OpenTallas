"""abstract_sha_gate (DIE-QC2 12-24): every abstract of `die_trial.py kit --views` names the counted db sha of the tally."""
import sys, pathlib
import pytest
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import abstract_sha_gate as G
import die_trial as DT

SHA = "a" * 64
OTHER = "b" * 64


def tally(tmp_path, rows):
    p = tmp_path / "tally.tsv"
    p.write_text("# generated\ndie\tunit\tkind\tstage1\tbasis\tsigned\toutline\trecord\todb_sha256\n"
                 + "".join("\t".join([die, unit, "type", "", "", "yes", "", "", sha]) + "\n" for die, unit, sha in rows))
    return str(p)


def flat(d, unit, sha, name=None, header=True):
    name = name or f"{unit}__db{sha[:12]}.lef"
    (d / name).write_text((f"# DIE-QC2 abstract for unit {unit} db_sha256 {sha} basis X\n" if header else "") + "MACRO m\nEND m\n")


def test_good_flat_and_nested_pass(tmp_path):
    t = tally(tmp_path, [("QC", "u1", SHA), ("QC", "u2", OTHER)])
    v = tmp_path / "v"; v.mkdir()
    flat(v, "u1", SHA)
    (v / "mod2").mkdir()
    (v / "mod2" / "mod2.lef").write_text(f"# x unit u2 db_sha256 {OTHER} y\nMACRO m\n")
    n, bad = G.check(str(v), G.read_tally(t, "QC"), "QC")
    assert (n, bad) == (2, [])


def test_mutant_name_without_sha_is_refused(tmp_path):
    t = tally(tmp_path, [("QC", "u1", SHA)])
    v = tmp_path / "v"; v.mkdir()
    flat(v, "u1", SHA, name="u1.lef")
    n, bad = G.check(str(v), G.read_tally(t, "QC"), "QC")
    assert len(bad) == 1 and "file name" in bad[0]


def test_mutant_header_sha_differs_is_refused(tmp_path):
    t = tally(tmp_path, [("QC", "u1", SHA)])
    v = tmp_path / "v"; v.mkdir()
    flat(v, "u1", OTHER, name=f"u1__db{SHA[:12]}.lef")         # name says SHA, header says OTHER
    (v / "w").mkdir(); (v / "w" / "w.lef").write_text(f"# x unit u1 db_sha256 {OTHER} y\n")   # nested: header only, differs from tally
    n, bad = G.check(str(v), G.read_tally(t, "QC"), "QC")
    assert len(bad) == 2 and any("disagree" in b for b in bad) and any("differs from the tally" in b for b in bad)


def test_mutant_unit_not_in_tally_is_refused(tmp_path):
    t = tally(tmp_path, [("QC", "u1", SHA), ("HEAD", "u3", SHA)])
    v = tmp_path / "v"; v.mkdir()
    flat(v, "u3", SHA)                                          # u3 is a HEAD unit, not a QC unit
    n, bad = G.check(str(v), G.read_tally(t, "QC"), "QC")
    assert len(bad) == 1 and "not in the tally" in bad[0]


def test_missing_header_refused_and_do_not_count_continues(tmp_path, capsys):
    t = tally(tmp_path, [("QC", "u1", SHA)])
    v = tmp_path / "v"; v.mkdir()
    flat(v, "u1", SHA, header=False)
    with pytest.raises(SystemExit):
        G.gate(str(v), t, "QC")
    rec = G.gate(str(v), t, "QC", do_not_count=True)
    assert rec["status"] == "FAIL" and rec["do_not_count"] is True


def test_no_tally_refuses_unless_do_not_count(tmp_path):
    v = tmp_path / "v"; v.mkdir()
    with pytest.raises(SystemExit):
        G.gate(str(v), None, None)
    assert G.gate(str(v), None, None, do_not_count=True)["status"] == "UNCHECKED"


def test_kit_calls_the_gate_before_any_work(tmp_path):
    """The kit entry point refuses a bad views dir; removing the call from die_trial.main turns this red."""
    t = tally(tmp_path, [("QC", "u1", SHA)])
    v = tmp_path / "v"; v.mkdir()
    flat(v, "u1", OTHER, name=f"u1__db{SHA[:12]}.lef")
    with pytest.raises(SystemExit) as e:
        DT.main(["kit", str(tmp_path / "no_plan.json"), "--out", str(tmp_path / "o"), "--views", str(v),
                 "--abstract-tally", t, "--abstract-die", "QC"])
    assert "abstract gate" in str(e.value)


def test_kit_without_tally_refuses(tmp_path):
    v = tmp_path / "v"; v.mkdir()
    with pytest.raises(SystemExit) as e:
        DT.main(["kit", str(tmp_path / "no_plan.json"), "--out", str(tmp_path / "o"), "--views", str(v)])
    assert "abstract gate" in str(e.value)


def test_pass_path_continues_and_records(tmp_path, capsys):
    """A clean views dir passes: gate() returns a PASS record, prints PASS and raises nothing."""
    t = tally(tmp_path, [("QC", "u1", SHA)])
    v = tmp_path / "v"; v.mkdir()
    flat(v, "u1", SHA)
    rec = G.gate(str(v), t, "QC")
    assert rec["status"] == "PASS" and rec["checked"] == 1 and rec["refused"] == []
    assert "ABSTRACT_SHA_GATE PASS" in capsys.readouterr().out


def test_tally_columns_are_read_by_header_name(tmp_path):
    """The sha column is found by name: a tally with the columns in another order reads the same."""
    p = tmp_path / "t.tsv"
    p.write_text("# x\nodb_sha256\tdie\tunit\n" f"{SHA}\tQC\tu1\n")      # header does not start 'die<TAB>unit': refused, not misread
    with pytest.raises(SystemExit):
        G.read_tally(str(p), "QC")
    q = tmp_path / "q.tsv"
    q.write_text("die\tunit\tx\todb_sha256\n" f"QC\tu1\t-\t{SHA}\n")
    assert G.read_tally(str(q), "QC") == {"u1": SHA}
    r = tmp_path / "r.tsv"
    r.write_text("die\tunit\tkind\n" "QC\tu1\ttype\n")
    with pytest.raises(SystemExit):
        G.read_tally(str(r), "QC")
