"""SIGNOFF-INTEG 12-03, owner rule: the hard-core database is a REPORT AND SELECT item only.  Known and offered: picked.
Unknown or not offered: picked and judged as before, flagged.  Nothing is refused, held or uncounted for it."""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "autopilot"))
import merged_drc_gate as G  # noqa: E402
import merged_drc_queue as Q  # noqa: E402
import merged_drc_record as MDR  # noqa: E402
import merged_gds_drc as M  # noqa: E402
import view_sources as VS  # noqa: E402

A, B = "a" * 64, "b" * 64


@pytest.fixture(autouse=True)
def _env(monkeypatch):
    monkeypatch.delenv("OT_VIEW_SOURCES", raising=False)
    monkeypatch.setenv("OT_CORE_GDS_PACK", "/nonexistent")


def kit(tmp_path, monkeypatch, beside=None, pack=None, sidecar=None):
    """a kit with one gated view; beside / pack = database named by that core GDS ('' = names none, None = no such GDS)"""
    mac = tmp_path / "kit" / "macros"
    mac.mkdir(parents=True)
    lef = mac / "ot_core.lef"
    lef.write_text("MACRO ot_core\n  SIZE 1 BY 1 ;\nEND ot_core\n")
    lefsha = hashlib.sha256(lef.read_bytes()).hexdigest()
    packdir = tmp_path / "pack"
    packdir.mkdir()
    monkeypatch.setenv("OT_CORE_GDS_PACK", str(packdir))
    for g, db in ((lef.with_suffix(".gds"), beside), (packdir / ("ot_core__%s.gds" % lefsha[:12]), pack)):
        if db is not None:
            g.write_bytes(b"gds " + str(g.parent.name).encode())
            if db:
                g.with_suffix(".gds.json").write_text(json.dumps(dict(db_sha256=db)))
    if sidecar:
        (mac / "ot_core.odb.sha").write_text("%s %s\n" % (sidecar, lefsha))
    (tmp_path / "kit" / "x.def").write_text("DESIGN x ;\n")
    monkeypatch.setattr(M, "needs_gate", lambda l: True)
    return tmp_path / "kit", lef


def plan(k):
    kp = M.kit_plan(k)
    kp["parent_def"] = str(k / "x.def")
    return kp


def verdict_of(kp, tool=None):
    return dict(verdict="PASS", mode=M.FLAT_MODE, parent_def_sha256=M.sha256_file(kp["parent_def"]),
                deck_sha256=M.PINNED_BEOL_DECK_SHA256, deck="beol", halo_um=M.DEFAULT_HALO_UM, allow_empty=kp["allow_empty"],
                tool_sha256=tool or M.tool_sha256(), core_sha256={m: M.sha256_file(g) for m, g in kp["cores"]})


@pytest.mark.parametrize("beside,pack,sidecar,picked,flag", [
    (B, A, None, "macros", "unknown"),         # unidentified view: the first layout, as before
    ("", None, A, "macros", "unknown"),        # a layout naming no database
    (B, None, A, "macros", "false"),           # the named build is not offered: as before, flagged
    (B, A, A, "pack", "true"),                 # offered: picked ahead of the search order
    (A, B, A, "macros", "true"),
    (None, B, A, "pack", "false")])
def test_kit_selection_and_flags(tmp_path, monkeypatch, beside, pack, sidecar, picked, flag):
    k, lef = kit(tmp_path, monkeypatch, beside, pack, sidecar)
    kp = M.kit_plan(k)
    assert Path(kp["cores"][0][1]).parent.name == picked and kp["exact"] == flag and "refused_core_gds" not in kp
    if flag != "true" and sidecar is None:
        assert kp["cores"] == [("ot_core", str(M._first_gds_of(lef)))] and "first_selection" not in kp


def test_a_database_difference_never_stops_the_kit_step(tmp_path, monkeypatch):
    k, _ = kit(tmp_path, monkeypatch, beside=B, sidecar=A)
    (k / "config.mk").write_text("export DESIGN_NAME = x\n")
    d = k / "run/results/asap7/x/base"
    d.mkdir(parents=True)
    (d / "6_final.def").write_text("DESIGN x ;\n")

    def run(ns):
        (Path(ns.out) / "verdict.json").write_text(json.dumps(dict(verdict="PASS", core=ns.core)))
        return 0
    monkeypatch.setattr(M, "run", run)
    assert M.main(["kit", "--kit", str(k), "--local"]) == 0
    v = json.loads((k / "merged_gds_drc/verdict.json").read_text())
    assert v["verdict"] == "PASS" and v["exact"] == "false" and v["core_exact"]["ot_core"]["view_db"] == A


@pytest.mark.parametrize("tool", [None] + sorted(M.PRIOR_TOOL_SHA256))
def test_a_pass_stays_a_pass_when_a_database_is_named_later(tmp_path, monkeypatch, tool):
    k, lef = kit(tmp_path, monkeypatch, beside=B, pack=A)
    v = verdict_of(plan(k), tool)
    (k / "merged_gds_drc").mkdir()
    (k / "merged_gds_drc/verdict.json").write_text(json.dumps(v))
    monkeypatch.setattr(M, "kit_plan", lambda x, real=M.kit_plan: dict(real(x), parent_def=str(k / "x.def")))
    assert M.gate_check(k)["verdict"] == "PASS"
    (k / "macros/ot_core.odb.sha").write_text("%s %s\n" % (A, M.sha256_file(lef)))       # a sidecar appears: A is now picked
    got = M.gate_check(k)
    assert got["verdict"] == "PASS" and got["exact"] == "false"                         # the PASS judged B, and says so
    assert M.kit_plan(k)["exact"] == "true"
    (k / "merged_gds_drc/verdict.json").write_text(json.dumps(dict(v, tool_sha256="0" * 64)))
    assert M.gate_check(k)["verdict"] == "NOT RUN"                                      # the other bindings still hold


def test_a_tool_copy_without_view_sources_behaves_as_before(tmp_path):
    d = tmp_path / "tools"
    d.mkdir()
    for f in ("merged_gds_drc.py", "merged_gds_drc_pya.py", "merged_drc_record.py", "mdrc_extract.py", "abstract_exact.py",
              "abstract_detail.py"):
        shutil.copy(HERE / f, d / f)
    code = ("import sys; sys.path.insert(0, sys.argv[1]); import merged_gds_drc as M, merged_drc_record as R; "
            "print(M.VS, R.VS, M.view_source('x.lef')[0], R.named_source('m', {}, [], None)[0])")
    r = subprocess.run([sys.executable, "-I", "-B", "-c", code, str(d)], capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout.split() == ["None"] * 4, r.stderr[-400:]


def record_run(tmp_path, monkeypatch, named, builds, exact_builds=(), pins=lambda n: (1, 1), call=None):
    """merged_drc_record with extraction and the merged run replaced.  builds = {dir: (content, false PG ports)}"""
    def offer(root, names):
        for n, content in names:
            d = tmp_path / root / n
            d.mkdir(parents=True)
            (d / "6_final.odb").write_bytes(content)
    offer("cores", [(n, c) for n, (c, _) in builds.items()])
    offer("exact", [(n, c) for n, (c, _) in dict(exact_builds).items()])
    (tmp_path / "exact").mkdir(exist_ok=True)
    (tmp_path / "p.odb").write_bytes(b"parent")
    (tmp_path / "p.def").write_text("DESIGN p ;\n")
    false = {n: f for n, (_, f) in list(builds.items()) + list(dict(exact_builds).items())}

    def extract(odb, out, mem_gb=48, *, views_only=False):
        out = Path(out)
        (out / "lef").mkdir(parents=True, exist_ok=True)
        (out / "views.json").write_text(json.dumps(dict(design="p", views={"ot_core": dict(insts=1)})))
        if not views_only:
            (out / "self.json").write_text(json.dumps(dict(name=Path(odb).parent.name)))
        return out

    def passing(cmd, env=None):
        out = Path(cmd[cmd.index("--out") + 1])
        out.mkdir(parents=True, exist_ok=True)
        (out / "verdict.json").write_text(json.dumps(dict(verdict="PASS", cores=[c for c in cmd if c.startswith("ot_core=")])))
        return 0
    monkeypatch.setattr(MDR, "extract", extract)
    monkeypatch.setattr(MDR.subprocess, "call", call or passing)
    monkeypatch.setattr(MDR, "view_key", lambda v: "k")
    monkeypatch.setattr(MDR, "pin_match", lambda v, c: pins(c["name"]))
    monkeypatch.setattr(MDR, "false_pg_ports", lambda v, c: dict(false=false[c["name"]]))
    monkeypatch.setattr(MDR, "extra_pin_metal", lambda v, c: 0)
    monkeypatch.setattr(MDR, "plain_def", lambda s, d: Path(s))
    monkeypatch.setattr(VS, "geom_of_view", lambda v: None)
    monkeypatch.setattr(VS, "resolve", lambda *a, **k: dict(odb=named, why=None if named else "no digest"))
    MDR.main(["--odb", str(tmp_path / "p.odb"), "--def", str(tmp_path / "p.def"), "--cores", str(tmp_path / "cores"),
              "--exact-cores", str(tmp_path / "exact"), "--out", str(tmp_path / "out")])
    return json.loads((tmp_path / "out/record.json").read_text())


H = lambda b: hashlib.sha256(b).hexdigest()
TWO = {"ot_core__a": (b"one", 0), "ot_core__b": (b"two", 3)}


@pytest.mark.parametrize("named,core,flag", [(None, "ot_core__a", "unknown"), (H(b"two"), "ot_core__b", "true"),
                                             (H(b"gone"), "ot_core__a", "false")])
def test_record_selection(tmp_path, monkeypatch, named, core, flag):
    rec = record_run(tmp_path, monkeypatch, named, TWO)
    assert rec["verdict"] == "PASS" and rec["static"]["ot_core"]["core"] == core and rec["exact"] == flag


def test_record_takes_the_named_build_from_the_exact_offer_only_for_the_view_that_names_it(tmp_path, monkeypatch):
    extra = {"ot_core__" + H(b"far"): (b"far", 0)}
    assert record_run(tmp_path / "a", monkeypatch, H(b"far"), TWO, extra)["static"]["ot_core"]["core"] == "ot_core__" + H(b"far")
    worse = {"ot_core__a": (b"one", 5)}
    assert record_run(tmp_path / "b", monkeypatch, None, worse, extra)["static"]["ot_core"]["core"] == "ot_core__a"


def test_record_unverifiable_only_for_the_old_reasons(tmp_path, monkeypatch):
    rec = record_run(tmp_path, monkeypatch, H(b"two"), TWO, pins=lambda n: (0, 1))
    assert rec["verdict"] == "UNVERIFIABLE" and "regenerate the core GDS" in rec["why"]


def test_no_row_is_uncounted_for_a_database_flag(tmp_path):
    ledger = tmp_path / "MERGED-DRC.tsv"
    row = lambda o, v, mark: "\t".join([o, "r" + o[:3], "h:/d" + o[:1], "d", "e", v, "", "2026-12-09", "", mark]) + "\n"
    ledger.write_text(row(A, "PASS", "exact=false;m=%s:%s" % (A, B)) + row(B, "PASS", "exact=unknown")
                      + row(A, "NONEXACT", "nonexact:NONEXACT"))
    done = G.load_passed(ledger)
    assert A in done and B in done and not hasattr(G, "voided_pending")


def test_the_row_carries_the_flag_and_the_audit_publishes_nothing(tmp_path, monkeypatch):
    rec = dict(verdict="PASS", exact="false", static={"m": dict(view_src_odb_sha256=A, core_odb_sha256=B)})
    r = Q.row_of(dict(odb_sha=A, record=B, where="-", die="d", element="e"), rec, "2026-12-09")
    assert r[5] == "PASS" and r[9] == "exact=false;m=%s:%s" % (A, B)
    for name in ("publish", "sh"):
        monkeypatch.setattr(Q, name, lambda *a, **k: pytest.fail("the audit writes or runs nothing here"))
    monkeypatch.setattr(Q, "exports", lambda: [])
    monkeypatch.setattr(Q, "hub_rows", lambda: [r])
    monkeypatch.setattr(Q, "judged_runs", lambda loc: [])
    monkeypatch.setattr(Q, "view_registry", lambda m, u: [])
    monkeypatch.setattr(Q, "STATE", tmp_path / "state")
    assert Q.main(["audit", "--report", str(tmp_path / "r.tsv")]) == 0
    assert (tmp_path / "r.tsv").read_text().splitlines()[1].split("\t")[4] == "unknown"


def test_a_failing_exact_lookup_offers_nothing_and_raises_nothing(monkeypatch):
    def boom(*a):
        raise OSError("hub unreachable")
    monkeypatch.setattr(Q, "view_registry", boom)
    monkeypatch.setattr(Q.G, "mgd_hard_macros", lambda r: ["ot_core"])
    assert Q.exact_offer(dict(signoff={}, element="e"), []) == ([], {})


def test_the_exact_build_in_the_core_store_is_offered(tmp_path, monkeypatch):
    d = tmp_path / "store" / "ot_core__12345678"
    d.mkdir(parents=True)
    (d / "6_final.odb").write_bytes(b"far")
    monkeypatch.setattr(Q, "CORE_STORE", tmp_path / "store")
    monkeypatch.setattr(Q, "view_registry", lambda m, u: [])
    monkeypatch.setattr(Q.G, "mgd_hard_macros", lambda r: ["ot_core"])
    monkeypatch.setattr(VS, "possible", lambda m, reg, libs=None: [H(b"far")])
    assert Q.exact_offer(dict(signoff={}, element="e"), [])[1] == {"ot_core__" + H(b"far"): str(d)}


def test_a_runner_copy_without_view_sources_still_runs(tmp_path, monkeypatch):
    sent = []
    real = Q.tool_src
    monkeypatch.setattr(Q, "tool_src", lambda n: tmp_path / "absent" if n == "view_sources.py" else real(n))
    monkeypatch.setattr(Q, "push", lambda *a: None)
    monkeypatch.setattr(Q, "core_exports", lambda *a: {})
    monkeypatch.setattr(Q, "exact_offer", lambda *a: ([], {}))
    monkeypatch.setattr(Q, "note_tried", lambda *a: None)
    monkeypatch.setattr(Q, "sh", lambda host, cmd, *a, **k: sent.append(cmd) or '{"verdict": "PASS"}')
    # This staging test uses a synthetic host. Never acquire a live fleet hold.
    monkeypatch.setattr(Q, "stage_hold", lambda name: None)
    monkeypatch.setattr(Q, "release_hold", lambda handle: None)
    monkeypatch.setattr(Q.subprocess, "run", lambda *a, **k: None)
    monkeypatch.setattr(Q.G, "mgd_hard_macros", lambda r: ["ot_core"])
    u = dict(die="d", element="e", odb_sha=A, dir=str(tmp_path), signoff={})
    assert Q.run_one(u, [u])["verdict"] == "PASS" and not any("view_sources.py" in c for c in sent)


def failing_first(first):
    """a merged run whose first call gives no measured verdict (an ERROR verdict, or an exception) and then PASSes"""
    calls = []

    def run(cores, out):
        calls.append(list(cores))
        if len(calls) == 1:
            if first == "raise":
                raise OSError("klayout died")
            out.mkdir(parents=True, exist_ok=True)
            (out / "verdict.json").write_text(json.dumps(dict(verdict=first, problems=["x"])))
            return
        out.mkdir(parents=True, exist_ok=True)
        looked = dict(counts={"place clean": 0, "marker here": 0, "NOT LOOKED AT": 0}, table_sha256="e" * 64)      # the run's pin cut lookup found nothing: without it the row waits
        (out / "verdict.json").write_text(json.dumps(dict(verdict="PASS", pin_cut_places=looked)))
    return calls, run


@pytest.mark.parametrize("first,verdict,runs", [("ERROR", "PASS", 2), ("raise", "PASS", 2), ("FAIL", "FAIL", 1)])
def test_record_falls_back_to_the_usual_pick(tmp_path, monkeypatch, first, verdict, runs):
    calls, run = failing_first(first)
    rec = record_run(tmp_path, monkeypatch, H(b"two"), TWO,
                     call=lambda cmd, env=None: run([c for c in cmd if c.startswith("ot_core=")], Path(cmd[cmd.index("--out") + 1])) or 0)
    assert rec["verdict"] == verdict and len(calls) == runs
    if runs == 2:
        assert "ot_core__b" in calls[0][0] and "ot_core__a" in calls[1][0]
        assert rec["static"]["ot_core"]["core"] == "ot_core__a" and rec["exact"] == "false" and "usual pick" in rec["exact_reason"]
        row = Q.row_of(dict(odb_sha=A, record=B, where="-", die="d", element="e"), rec, "2026-12-09")
        assert row[5] == "PASS" and row[9].startswith("exact=false;") and "reason=" in row[9]


def test_record_skips_an_extra_build_that_cannot_be_read(tmp_path, monkeypatch):
    extra = {"ot_core__" + H(b"far"): (b"far", 0)}

    def pins(name):
        if name == "ot_core__" + H(b"far"):
            raise ValueError("bad self.json")
        return (1, 1)
    rec = record_run(tmp_path, monkeypatch, H(b"far"), TWO, extra, pins=pins)
    assert rec["verdict"] == "PASS" and rec["static"]["ot_core"]["core"] == "ot_core__a" and rec["exact"] == "false"


@pytest.mark.parametrize("first,verdict,runs", [("ERROR", "PASS", 2), ("NOT-FLAT", "PASS", 2), ("raise", "PASS", 2), ("FAIL", "FAIL", 1)])
def test_kit_step_falls_back_to_the_usual_pick(tmp_path, monkeypatch, first, verdict, runs):
    k, _ = kit(tmp_path, monkeypatch, beside=B, pack=A, sidecar=A)
    (k / "config.mk").write_text("export DESIGN_NAME = x\n")
    d = k / "run/results/asap7/x/base"
    d.mkdir(parents=True)
    (d / "6_final.def").write_text("DESIGN x ;\n")
    calls, run = failing_first(first)
    monkeypatch.setattr(M, "run", lambda ns: run(ns.core, Path(ns.out)) or 0)
    M.main(["kit", "--kit", str(k), "--local"])
    v = json.loads((k / "merged_gds_drc/verdict.json").read_text())
    assert v["verdict"] == verdict and len(calls) == runs and "pack" in calls[0][0]
    if runs == 2:
        assert "macros" in calls[1][0] and v["exact"] == "false" and "usual pick" in v["exact_reason"]
    else:
        assert v["exact"] == "true"


def test_mains_current_tool_digest_is_accepted():
    """fails when main changed merged_gds_drc.py / merged_gds_drc_pya.py and its digest was not appended to PRIOR_TOOL_SHA256"""
    h = hashlib.sha256()
    for f in ("merged_gds_drc.py", "merged_gds_drc_pya.py"):
        r = subprocess.run(["git", "-C", str(HERE), "show", "origin/main:tools/die_plan/" + f], capture_output=True, timeout=120)
        if r.returncode:
            pytest.skip("no origin/main here")
        h.update(r.stdout)
    assert h.hexdigest() in M.PRIOR_TOOL_SHA256 | {M.tool_sha256()}


def test_store_hashes_are_cached(tmp_path, monkeypatch):
    d = tmp_path / "store" / "ot_core__1"
    d.mkdir(parents=True)
    (d / "6_final.odb").write_bytes(b"far")
    monkeypatch.setattr(Q, "STATE", tmp_path / "state")
    assert Q.store_shas(tmp_path / "store") == {H(b"far"): str(d)}
    monkeypatch.setattr(Q, "file_sha", lambda p: pytest.fail("hashed again"))
    assert Q.store_shas(tmp_path / "store") == {H(b"far"): str(d)}


def test_the_exact_offer_is_removed_after_the_run(tmp_path, monkeypatch):
    sent, pushed = [], []
    monkeypatch.setattr(Q, "push", lambda s, d, *a: pushed.append(d))
    monkeypatch.setattr(Q, "core_exports", lambda *a: {})
    monkeypatch.setattr(Q, "exact_offer", lambda *a: ([], {"ot_core__" + A: str(tmp_path)}))
    monkeypatch.setattr(Q, "note_tried", lambda *a: None)
    monkeypatch.setattr(Q, "sh", lambda host, cmd, *a, **k: sent.append(cmd) or '{"verdict": "PASS"}')
    # This staging test uses a synthetic host. Never acquire a live fleet hold.
    monkeypatch.setattr(Q, "stage_hold", lambda name: None)
    monkeypatch.setattr(Q, "release_hold", lambda handle: None)
    monkeypatch.setattr(Q.subprocess, "run", lambda *a, **k: sent.append("RUN"))
    monkeypatch.setattr(Q.G, "mgd_hard_macros", lambda r: ["ot_core"])
    u = dict(die="d", element="e", odb_sha=A, dir=str(tmp_path), signoff={})
    Q.run_one(u, [u])
    offer = "%s/core-exact/%s" % (Q.WORK, Q.name_of(u))
    assert offer + "/ot_core__" + A in pushed
    gone = [i for i, c in enumerate(sent) if "rmtree" in c and offer in c]
    assert gone and gone[0] > sent.index("RUN")


@pytest.fixture(autouse=True)
def _coverage_without_docker(monkeypatch):
    """the fake core builds here cannot be exported by OpenROAD: view coverage reads equal, the ranking stays the PG / pin one"""
    import merged_drc_record
    monkeypatch.setattr(merged_drc_record, "view_gap_um2", lambda *a, **k: 0.0)
