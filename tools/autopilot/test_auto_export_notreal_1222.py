"""NOTREAL-GATE 12-22: a database that holds an OT_NOTREAL_* master is never exported.  Real path: the host PROBE script (hash mode) reads the files' own
bytes, the hub's export_one calls notreal_refuse before anything is exported, the refusal lands in the ledger and in lanes/NOTREAL-MASTER.tsv."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import auto_export as AE  # noqa: E402
import export_gate as EG  # noqa: E402

NAME = b"OT_NOTREAL_START_STAGE_CLK_ANCHOR"


def probe_hash(tmp_path, paths):
    probe = tmp_path / "probe.py"
    probe.write_text(AE.PROBE)
    r = subprocess.run([sys.executable, "-I", str(probe), "hash", json.dumps(dict(paths=[str(p) for p in paths]))],
                       capture_output=True, text=True, cwd=str(tmp_path), env=dict(os.environ, HOME=str(tmp_path)))
    assert r.returncode == 0, r.stderr[-400:]
    return json.loads(r.stdout.splitlines()[-1])


def unit(d, files=("6_final.odb", "6_final.v")):
    return dict(host="h1", odb=str(Path(d) / "6_final.odb"), signoff="/x/signoff.json", files=[(str(d), f) for f in files], display=[])


def mk(tmp_path, odb=b"clean", v=b"module m; endmodule\n"):
    d = tmp_path / "kit"; d.mkdir(exist_ok=True)
    (d / "6_final.odb").write_bytes(odb); (d / "6_final.v").write_bytes(v)
    return d


def test_probe_hash_returns_sha_size_and_the_notreal_names_of_the_real_bytes(tmp_path):
    d = mk(tmp_path, odb=b"a" * ((4 << 20) - 10) + NAME + b"_2" + b"c" * 9 + b" st_s0 " + b"b" * 100)   # the name straddles the 4 MiB read edge
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v"])
    o, v = hs[str(d / "6_final.odb")], hs[str(d / "6_final.v")]
    assert o[0] == hashlib.sha256((d / "6_final.odb").read_bytes()).hexdigest() and o[1] == (d / "6_final.odb").stat().st_size
    assert o[2] == [NAME.decode() + "_2" + "c" * 9], o
    assert v[2] == []
    assert o[2] == EG.notreal_scan_file(d / "6_final.odb")               # the probe and the hub-side scanner are one rule


def test_notreal_in_the_netlist_only_is_found_too(tmp_path):
    d = mk(tmp_path, v=b"module m;\n  " + NAME + b" st_s0 (.clk(t));\nendmodule\n")
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v"])
    assert AE.notreal_err(unit(d), hs).startswith("NOTREAL-MASTER OT_NOTREAL_START_STAGE_CLK_ANCHOR")


def test_clean_database_passes_and_is_not_refused(tmp_path):
    d = mk(tmp_path)
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v"])
    L = dict(units={})
    assert AE.notreal_err(unit(d), hs) is None
    assert AE.notreal_refuse(L, unit(d), hs, tsv=str(tmp_path / "n.tsv")) is False and L["units"] == {} and not (tmp_path / "n.tsv").exists()


def test_refusal_goes_into_the_ledger_and_the_tally_file(tmp_path):
    d = mk(tmp_path, odb=b"x" + NAME + b"y")
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v"])
    L = dict(units={}); tsv = tmp_path / "lanes" / "N.tsv"
    assert AE.notreal_refuse(L, unit(d), hs, tsv=str(tsv)) is True
    k = "h1:" + str(d / "6_final.odb")
    assert L["units"][k]["state"] == "err" and L["units"][k]["tries"] >= 3 and "NOTREAL-MASTER" in L["units"][k]["err"]
    row = tsv.read_text().split("\t")
    assert row[1:4] == ["h1", str(d / "6_final.odb"), hs[str(d / "6_final.odb")][0]]
    # --list-only drains write nothing
    L2 = dict(units={}); t2 = tmp_path / "l2.tsv"
    assert AE.notreal_refuse(L2, unit(d), hs, list_only=True, tsv=str(t2)) is True and L2["units"] == {} and not t2.exists()


def test_a_file_that_was_not_scanned_fails_closed(tmp_path):
    d = mk(tmp_path)
    hs = {str(d / "6_final.odb"): ["a" * 64, 5], str(d / "6_final.v"): ["b" * 64, 5, []]}     # an old two-value answer
    assert AE.notreal_err(unit(d), hs).startswith("NOTREAL-NOT-SCANNED")


def test_every_die_every_tier_counted_or_not_no_exemption(tmp_path):
    d = mk(tmp_path, odb=NAME)
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v"])
    for extra in (dict(), dict(counted=True), dict(tier="ROUTED"), dict(die="s81"), dict(die="qwen_compute", counted=True)):
        assert AE.notreal_err(dict(unit(d), **extra), hs), extra


def test_export_one_calls_the_gate_before_anything_is_exported():
    src = Path(AE.__file__).read_text()
    body = src[src.index("    def export_one(u):"):]
    i = body.index("notreal_refuse(L, u, hs")
    for later in ("shas = {f: hs[", "signed_drc_gate(u, osha", "codex_lift_export_err(u, osha", "copy_bulk(", "append_index"):
        j = body.find(later)
        assert j == -1 or i < j, later
    assert body[i - 200:i].count("hs = probe(") == 1 or "hs = probe(" in body[:i]


def test_a_non_list_scan_value_fails_closed(tmp_path):
    d = mk(tmp_path)
    for bad in (None, "OT_NOTREAL_X", 0):
        hs = {str(d / "6_final.odb"): ["a" * 64, 5, bad], str(d / "6_final.v"): ["b" * 64, 5, []]}
        assert AE.notreal_err(unit(d), hs).startswith("NOTREAL-NOT-SCANNED"), bad


def test_display_files_are_scanned_too(tmp_path):
    d = mk(tmp_path)
    (d / "view.def").write_bytes(b"COMPONENTS " + NAME + b"\n")
    u = unit(d); u["display"] = [(str(d), "view.def")]
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v", d / "view.def"])
    assert AE.notreal_err(u, hs).startswith("NOTREAL-MASTER")


# ---- the real drain (AE.drain -> export_one), host answers faked at the probe boundary ---------------------------------------------------------
import argparse
import test_auto_export_supersede_record_1205 as SR


def real_drain(tmp_path, monkeypatch, L, rows, cands, odb_names, list_only=False):
    monkeypatch.setattr(AE, 'STATE', str(tmp_path))
    monkeypatch.setattr(AE, 'NOTREAL_TSV', str(tmp_path / 'lanes' / 'NOTREAL-MASTER.tsv'))
    for f in ('write_guard_exported', 'save_ledger', 'finish', 'kick_view_packs'):
        monkeypatch.setattr(AE, f, lambda *a, **k: None)
    monkeypatch.setattr(AE, 'load_ledger', lambda: L)
    monkeypatch.setattr(AE, 'agi_index', lambda: rows)
    monkeypatch.setattr(AE, 'infer', lambda u, rows: ('s81', 'wing', 't', 'INDEX element'))
    monkeypatch.setattr(AE, 'collect_counted', lambda L, hosts, **k: [])
    monkeypatch.setattr(AE, 'release_held', lambda L, **k: False)
    monkeypatch.setattr(AE, 'probe', lambda h, mode, arg, timeout=0: [{p: ((SR.OSHA if p.endswith('6_final.odb') else 'sha-' + p), 10, odb_names if p.endswith('6_final.odb') else [])
                                                                         for p in arg['paths']}] if mode == 'hash' else [])
    out = []
    monkeypatch.setattr(AE, 'export_agi_meta', lambda u: out.append(dict(u)) and None)
    monkeypatch.setattr(AE, 'collect', lambda hosts, scan, spool=True: [dict(c) for c in cands] if spool else [])
    assert AE.drain(argparse.Namespace(hosts='h1', evidence=False, scan=False, list_only=list_only, budget_s=60)) == 0
    return out


def test_drain_exports_a_clean_unit_and_refuses_the_same_unit_with_a_notreal_master(tmp_path, monkeypatch):
    L, rows = SR.ledger(), [SR.irow()]
    out = real_drain(tmp_path, monkeypatch, L, rows, [SR.cand()], [])
    assert len(out) == 1                                                        # control: the harness exports
    L, rows = SR.ledger(), [SR.irow()]
    out = real_drain(tmp_path, monkeypatch, L, rows, [SR.cand()], ["OT_NOTREAL_START_STAGE_CLK_ANCHOR"])
    assert out == []                                                            # nothing exported
    errs = [v for v in L["units"].values() if v.get("state") == "err" and "NOTREAL-MASTER" in str(v.get("err"))]
    assert len(errs) == 1 and errs[0]["tries"] >= 3
    assert "OT_NOTREAL_START_STAGE_CLK_ANCHOR" in (tmp_path / "lanes" / "NOTREAL-MASTER.tsv").read_text()


def test_drain_list_only_refuses_without_writing(tmp_path, monkeypatch):
    L, rows = SR.ledger(), [SR.irow()]
    before = json.dumps(L['units'], sort_keys=True)
    assert real_drain(tmp_path, monkeypatch, L, rows, [SR.cand()], ["OT_NOTREAL_X"], list_only=True) == []
    assert json.dumps(L['units'], sort_keys=True) == before and not (tmp_path / "lanes").exists()


# --- COORD 12-23: the database is never compressed; stage2_kit.tar.gz is read as a stream, not refused ---
import gzip, io, tarfile


def tgz(path, members):
    with tarfile.open(path, "w:gz") as tf:
        for n, data in members.items():
            ti = tarfile.TarInfo(n); ti.size = len(data); tf.addfile(ti, io.BytesIO(data))


def kit_unit(d):
    u = unit(d, files=("6_final.odb", "6_final.v", "stage2_kit.tar.gz"))
    return u


def test_a_clean_kit_tarball_is_scanned_and_not_refused(tmp_path):
    d = mk(tmp_path)
    tgz(d / "stage2_kit.tar.gz", {"config.mk": b"export X=1\n", "views/a.lef": b"MACRO m\n" * 1000})
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v", d / "stage2_kit.tar.gz"])
    assert hs[str(d / "stage2_kit.tar.gz")][2] == [] and AE.notreal_err(kit_unit(d), hs) is None


@pytest.mark.parametrize("where", ["member_bytes", "member_name", "straddle"])
def test_a_master_inside_the_kit_tarball_is_found(tmp_path, where):
    d = mk(tmp_path)
    members = {"member_bytes": {"a.v": b"x " + NAME + b" u (.clk(c));\n"}, "member_name": {"cells/" + NAME.decode() + ".lef": b"MACRO\n"},
               "straddle": {"big.v": b"a" * ((4 << 20) - 10) + NAME + b" u;\n"}}[where]
    tgz(d / "stage2_kit.tar.gz", members)
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v", d / "stage2_kit.tar.gz"])
    assert hs[str(d / "stage2_kit.tar.gz")][2] == [NAME.decode()]
    assert AE.notreal_err(kit_unit(d), hs).startswith("NOTREAL-MASTER OT_NOTREAL_START_STAGE_CLK_ANCHOR")


def test_an_unreadable_kit_tarball_is_refused(tmp_path):
    d = mk(tmp_path)
    (d / "stage2_kit.tar.gz").write_bytes(b"\x1f\x8b\x08\x00" + b"not a real stream" * 20)
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v", d / "stage2_kit.tar.gz"])
    assert "unreadable tarball" in AE.notreal_err(kit_unit(d), hs)


@pytest.mark.parametrize("magic", [b"\x1f\x8b\x08\x00", b"\x28\xb5\x2f\xfd", b"\xfd7zXZ\x00", b"PK\x03\x04", b"BZh91AY&SY"])
def test_a_compressed_database_is_refused_but_a_compressed_netlist_is_not(tmp_path, magic):
    d = mk(tmp_path, odb=magic + b"z" * 40)
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v"])
    assert "6_final.odb is compressed" in AE.notreal_err(unit(d), hs)
    d2 = mk(tmp_path / "b", v=magic + b"z" * 40) if (tmp_path / "b").mkdir() is None else None
    hs2 = probe_hash(tmp_path, [d2 / "6_final.odb", d2 / "6_final.v"])
    assert AE.notreal_err(unit(d2), hs2) is None                                # a compressed non-database file: not refused


def test_a_database_starting_with_bzh_letters_is_a_plain_file(tmp_path):
    d = mk(tmp_path, odb=b"BZh9 and then plain text, not bzip2 " + b"x" * 40)
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v"])
    assert AE.notreal_err(unit(d), hs) is None


# ---- NOTREAL-TARBALL 12-24: the kit's own tool source inside stage2_kit.tar.gz is not a placeholder -----------------------------------------------
REPO = HERE.parent.parent
KIT_SOURCE = {"signoff.py": (REPO / "tools/die_plan/signoff.py").read_bytes(),          # the real files that triggered the 9 false refusals: they hold the
              "tools/die_plan/export_gate.py": (REPO / "tools/die_plan/export_gate.py").read_bytes()}   # regex text rb"OT_NOTREAL_[A-Za-z0-9_]*"


def test_the_real_kit_tool_source_holds_the_bare_prefix_text():
    for n, data in KIT_SOURCE.items():
        assert b"OT_NOTREAL_" in data, n                                  # else the tests below prove nothing


def test_kit_tarball_with_tool_source_is_not_refused(tmp_path):
    d = mk(tmp_path)
    tgz(d / "stage2_kit.tar.gz", dict(KIT_SOURCE, **{"config.mk": b"X=1\n", "run_kit.sh": b"echo OT_NOTREAL_ in a comment\n", "views/a.lef": b"MACRO m\n"}))
    paths = [d / "6_final.odb", d / "6_final.v", d / "stage2_kit.tar.gz"]
    hs = probe_hash(tmp_path, paths)
    assert hs[str(d / "stage2_kit.tar.gz")][2] == []
    assert AE.notreal_err(kit_unit(d), hs) is None
    assert EG.notreal_scan_file(d / "stage2_kit.tar.gz") == []             # the hub-side scanner is the same rule


def test_real_placeholder_in_6_final_v_is_refused_with_the_kit_source_beside_it(tmp_path):
    d = mk(tmp_path, v=b"module m;\n  " + NAME + b" st_s0 (.clk(t));\nendmodule\n")
    tgz(d / "stage2_kit.tar.gz", dict(KIT_SOURCE))
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v", d / "stage2_kit.tar.gz"])
    assert AE.notreal_err(kit_unit(d), hs).startswith("NOTREAL-MASTER OT_NOTREAL_START_STAGE_CLK_ANCHOR")


@pytest.mark.parametrize("member", ["gen/1_synth.v", "netlist/6_final.v", "views/a.lef", "x.def", "x.lib", "x.json", "data.bin"])
def test_placeholder_hidden_in_a_tarball_member_is_refused_even_with_the_kit_source(tmp_path, member):
    d = mk(tmp_path)
    tgz(d / "stage2_kit.tar.gz", dict(KIT_SOURCE, **{member: b"module m;\n  " + NAME + b" st_s0 (.clk(t));\nendmodule\n"}))
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v", d / "stage2_kit.tar.gz"])
    assert hs[str(d / "stage2_kit.tar.gz")][2] == [NAME.decode()]            # the real name shows, not the bare prefix the source text also holds
    assert AE.notreal_err(kit_unit(d), hs).startswith("NOTREAL-MASTER OT_NOTREAL_START_STAGE_CLK_ANCHOR")
    assert EG.notreal_scan_file(d / "stage2_kit.tar.gz") == [NAME.decode()]


def test_a_bare_prefix_in_a_netlist_still_refuses_but_never_hides_a_real_name(tmp_path):
    d = mk(tmp_path, v=b"// OT_NOTREAL_\n")
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v"])
    assert hs[str(d / "6_final.v")][2] == ["OT_NOTREAL_"]                     # alone: a master spelled exactly so is a placeholder (fail closed)
    d2 = tmp_path / "b"; d2.mkdir()
    d2 = mk(d2, v=b"// OT_NOTREAL_\n" + NAME + b" u;\n")
    hs2 = probe_hash(tmp_path, [d2 / "6_final.odb", d2 / "6_final.v"])
    assert hs2[str(d2 / "6_final.v")][2] == [NAME.decode()] == EG.notreal_scan_file(d2 / "6_final.v")


def test_probe_copy_of_the_source_rule_equals_export_gate():
    src = AE.PROBE
    for name in ("NR_SRC", "nr_is_source", "nr_reduce"):
        assert name in src
    assert tuple(eval(src.split("NR_SRC = ", 1)[1].split("\n", 1)[0])) == EG.NOTREAL_SOURCE_SUFFIXES
    for n in ("a/b/signoff.py", "x.sh", "run.tcl", "README.md", "Makefile", "config.mk", "a.v", "6_final.def", "x.lef", "x.lib", "x.json", "x.odb", "py"):
        assert EG.notreal_member_is_source(n) == (n.endswith(EG.NOTREAL_SOURCE_SUFFIXES) or n in EG.NOTREAL_SOURCE_NAMES)


# ---- NOTREAL-SOURCE-SCAN 12-24 (COORD, follow-up of #1029; PR-REVIEW-2 asks): tool-source members are scanned too, only the bare prefix is ignored there --
import re

SRC_MEMBERS = ["a.py", "run.sh", "x/run.tcl", "config.mk", "README.md", "notes.txt", "Makefile", "tools/die_plan/signoff.py"]


def both(tmp_path, members):
    """the probe (host side) and export_gate (hub side) on one kit tarball: -> (probe names, hub names); the two must agree"""
    d = mk(tmp_path)
    tgz(d / "stage2_kit.tar.gz", members)
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v", d / "stage2_kit.tar.gz"])
    return hs[str(d / "stage2_kit.tar.gz")][2], EG.notreal_scan_file(d / "stage2_kit.tar.gz"), d, hs


def test_the_real_kit_tool_source_holds_no_suffixed_name_only_the_bare_prefix():
    """else the real tarball would refuse under the new rule: a doc / comment that spells a full master name in signoff.py or export_gate.py goes red here"""
    for n, data in KIT_SOURCE.items():
        assert not re.search(rb"OT_NOTREAL_[A-Za-z0-9_]", data), n


@pytest.mark.parametrize("member", SRC_MEMBERS)
def test_a_real_name_in_a_tool_source_member_is_refused(tmp_path, member):
    probe, hub, d, hs = both(tmp_path, dict(KIT_SOURCE, **{member: b"# st: " + NAME + b" st_s0\n"}))
    assert probe == hub == [NAME.decode()]
    assert AE.notreal_err(kit_unit(d), hs).startswith("NOTREAL-MASTER OT_NOTREAL_START_STAGE_CLK_ANCHOR")


@pytest.mark.parametrize("member", SRC_MEMBERS)
def test_the_bare_prefix_alone_in_a_tool_source_member_is_ignored(tmp_path, member):
    probe, hub, d, hs = both(tmp_path, dict(KIT_SOURCE, **{member: b'RX = re.compile(rb"OT_NOTREAL_[A-Za-z0-9_]*")  # OT_NOTREAL_* \n'}))
    assert probe == hub == []
    assert AE.notreal_err(kit_unit(d), hs) is None


def test_the_bare_prefix_beside_a_real_name_in_a_source_member_shows_the_real_name(tmp_path):
    probe, hub, _, _ = both(tmp_path, {"a.py": b"# OT_NOTREAL_\nx = '" + NAME + b"'\n"})
    assert probe == hub == [NAME.decode()]


def test_the_bare_prefix_in_a_non_source_member_still_counts(tmp_path):
    probe, hub, _, _ = both(tmp_path, {"views/a.lef": b"# OT_NOTREAL_\n"})
    assert probe == hub == ["OT_NOTREAL_"]                                    # fail closed outside tool source: a master spelled exactly so is a placeholder


def test_a_name_cut_by_the_chunk_edge_in_a_source_member_is_found_whole(tmp_path):
    cut = b"a" * ((4 << 20) - len(b"OT_NOTREAL_")) + b"OT_NOTREAL_" + b"FOO_BAR\n"          # the bare prefix ends exactly at the 4 MiB probe chunk edge
    probe, hub, _, _ = both(tmp_path, {"big.py": cut})
    assert probe == hub == ["OT_NOTREAL_FOO_BAR"]
    assert EG.notreal_scan_file(tmp_path / "kit" / "stage2_kit.tar.gz", chunk=64) == ["OT_NOTREAL_FOO_BAR"]


# hub-side guards PR-REVIEW-2 found untested (each survived as a mutant): the member NAME scan, and the unreadable-tarball fallback, through export_gate
def test_hub_scanner_finds_a_master_in_a_tarball_member_name(tmp_path):
    d = mk(tmp_path)
    tgz(d / "stage2_kit.tar.gz", {"cells/" + NAME.decode() + ".lef": b"MACRO\n", "ok.v": b"module m; endmodule\n"})
    assert EG.notreal_scan_file(d / "stage2_kit.tar.gz") == [NAME.decode()]
    tgz(d / "b.tar.gz", {"cells/" + NAME.decode() + ".py": b"print(1)\n"})                   # a source-named member: the NAME still counts
    assert EG.notreal_scan_file(d / "b.tar.gz") == [NAME.decode()]


def test_hub_scanner_marks_an_unreadable_or_truncated_tarball(tmp_path):
    d = mk(tmp_path)
    tgz(d / "good.tar.gz", {"a.v": b"x" * 100000})
    raw = (d / "good.tar.gz").read_bytes()
    (d / "trunc.tar.gz").write_bytes(raw[: len(raw) // 2])
    (d / "junk.tgz").write_bytes(b"\x1f\x8b\x08\x00" + b"not a real stream" * 20)
    for n in ("trunc.tar.gz", "junk.tgz"):
        assert "UNSCANNED:tar-unreadable" in EG.notreal_scan_file(d / n), n
    assert EG.notreal_scan_file(d / "good.tar.gz") == []


def test_probe_and_hub_scanner_agree_on_every_case_above(tmp_path):
    cases = [{"a.py": b"OT_NOTREAL_\n"}, {"a.py": NAME}, {"a.v": b"OT_NOTREAL_"}, {"a.v": NAME}, {"x/OT_NOTREAL_ABC.txt": b""},
             {"Makefile": b"# " + NAME}, {"a.PY": NAME}, {"a.v.txt": NAME}, {}]
    for i, members in enumerate(cases):
        d = tmp_path / ("c%d" % i); d.mkdir()
        probe, hub, _, _ = both(d, members)
        assert probe == hub, (i, probe, hub)


def test_a_name_list_cached_under_the_previous_rule_is_not_reused(tmp_path):
    """NR4 (NOTREAL-SOURCE-SCAN 12-24): a host that cached [] for a tarball under the old rule (tool source skipped, key |NR3) must re-scan it; pins the cache key"""
    d = mk(tmp_path)
    tar = d / "stage2_kit.tar.gz"
    tgz(tar, {"a.py": b"x = '" + NAME + b"'\n"})
    st = os.stat(tar)
    k = "%s|%d|%d" % (tar, st.st_size, int(st.st_mtime))
    cache = tmp_path / ".local/state/ot-auto-export/sha_cache.json"
    cache.parent.mkdir(parents=True)
    cache.write_text(json.dumps({k: "0" * 64, k + "|NR3": []}))
    hs = probe_hash(tmp_path, [tar])
    assert hs[str(tar)][2] == [NAME.decode()]
    assert json.loads(cache.read_text())[k + "|NR4"] == [NAME.decode()]


def test_hub_scanner_counts_the_bare_prefix_in_a_plain_file(tmp_path):
    """a plain (non-tarball) file is never tool source: the bare OT_NOTREAL_ there still counts (a plain-file pass with ignore_bare=True would hide it)"""
    f = tmp_path / "6_final.v"; f.write_bytes(b"// OT_NOTREAL_\nmodule m; endmodule\n")
    assert EG.notreal_scan_file(f) == ["OT_NOTREAL_"]
    f2 = tmp_path / "x.py"; f2.write_bytes(b'RX = "OT_NOTREAL_"\n')                      # even a file NAMED like source: only tarball members get the source rule
    assert EG.notreal_scan_file(f2) == ["OT_NOTREAL_"]
