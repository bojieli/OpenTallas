"""--extra-ro: a file outside the sealed source (as-built, landing sidecar) is read inside the --cow tree through a read-only mount."""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import row_gate_cow as cow
from test_row_gate_cow import RT, materialized_view, sealed

REL = "physical/asbuilt_extra.json"


def make_extra(tmp_path, text='{"x": 1}\n'):
    p = tmp_path / "outside" / "asbuilt_extra.json"
    p.parent.mkdir(exist_ok=True)
    p.write_text(text)
    return p, hashlib.sha256(text.encode()).hexdigest()


def test_parse_extra_records_path_and_sha(tmp_path):
    src = tmp_path / "source"
    sealed(src)
    p, digest = make_extra(tmp_path)
    got = cow.parse_extra([f"{REL}={p}", f"physical/side.json={p}:{digest}"], src)
    assert got[0] == dict(rel=REL, path=str(p), sha256=digest)
    assert got[1]["sha256"] == digest
    assert cow.parse_extra([], src) == [] and cow.parse_extra(None, src) == []


def test_parse_extra_missing_file_is_refused(tmp_path):
    src = tmp_path / "source"
    sealed(src)
    with pytest.raises(ValueError, match="not an existing regular file"):
        cow.parse_extra([f"{REL}={tmp_path / 'nope.json'}"], src)
    link = tmp_path / "link.json"
    p, _ = make_extra(tmp_path)
    link.symlink_to(p)
    with pytest.raises(ValueError, match="regular file"):
        cow.parse_extra([f"{REL}={link}"], src)


def test_parse_extra_wrong_sha_is_refused(tmp_path):
    src = tmp_path / "source"
    sealed(src)
    p, digest = make_extra(tmp_path)
    with pytest.raises(ValueError, match="differs from the pinned"):
        cow.parse_extra([f"{REL}={p}:{'0' * 64}"], src)
    assert cow.parse_extra([f"{REL}={p}:{digest}"], src)


def test_parse_extra_refuses_shadowing_and_bad_paths(tmp_path):
    src = tmp_path / "source"
    sealed(src)
    p, _ = make_extra(tmp_path)
    with pytest.raises(ValueError, match="shadow a sealed file"):
        cow.parse_extra([f"physical/asbuilt.json={p}"], src)
    for rel in ("/abs/x.json", "../x.json", "a/../../x.json"):
        with pytest.raises(ValueError, match="relative path inside the tree"):
            cow.parse_extra([f"{rel}={p}"], src)
    with pytest.raises(ValueError, match="twice"):
        cow.parse_extra([f"{REL}={p}", f"{REL}={p}"], src)
    with pytest.raises(ValueError, match="REL=ABSOLUTE"):
        cow.parse_extra(["nonsense"], src)


def test_prepare_proves_the_mounted_file_inside_the_tree(tmp_path):
    src, view, _ = materialized_view(tmp_path)
    p, digest = make_extra(tmp_path)
    extras = cow.parse_extra([f"{REL}={p}"], src)
    with pytest.raises(ValueError, match="extra read-only file"):          # missing in the tree
        cow.prepare(src, view, RT, "physical/base.json", REL, "TEST", lambda *_: (None, []), extras)
    (view / 'physical').chmod(0o755)
    shutil.copy(p, view / REL)
    assert cow.prepare(src, view, RT, "physical/base.json", REL, "TEST", lambda *_: (None, []), extras)
    (view / REL).write_text("tampered\n")                                  # another sha in the tree than the one recorded
    with pytest.raises(ValueError, match="extra read-only file"):
        cow.prepare(src, view, RT, "physical/base.json", REL, "TEST", lambda *_: (None, []), extras)
    assert (src / "physical/base.json").read_text() == "original\n" and not (src / REL).exists()


def test_mount_extra_read_only_and_lower_untouched(tmp_path):
    bwrap = shutil.which("bwrap")
    if not bwrap or subprocess.run([bwrap, "--unshare-user", "--ro-bind", "/", "/", "true"], capture_output=True).returncode:
        pytest.skip("bubblewrap user namespace unavailable")
    if tmp_path.is_relative_to("/tmp"):
        pytest.skip("test requires pytest --basetemp on scratch, outside inner /tmp")
    src, out = tmp_path / "source", tmp_path / "output"
    sealed(src)
    before = sorted(str(q.relative_to(src)) for q in src.rglob("*"))
    p, digest = make_extra(tmp_path)
    extras = cow.parse_extra([f"{REL}={p}"], src)
    command = """
from pathlib import Path
import sys
sys.path.insert(0, sys.argv[1])
import row_gate_cow as cow
src, out, rt, extra = [Path(x) for x in sys.argv[2:6]]
assert cow.mounted(out)
view = out / 'tree'
facts = cow.prepare(src, view, rt, 'physical/base.json', 'physical/asbuilt_extra.json', 'TEST', lambda *_: (None, []),
                    [dict(rel='physical/asbuilt_extra.json', path=str(extra), sha256=sys.argv[6])])
assert (view / 'physical/asbuilt_extra.json').read_text() == extra.read_text()
try:
    (view / 'physical/asbuilt_extra.json').write_text('tamper')
except OSError:
    pass
else:
    raise AssertionError('the mounted file was writable')
(out / 'receipt.json').write_text('ok')
"""
    assert cow.run(["-c", command, str(Path(cow.__file__).parent), str(src), str(out), str(RT), str(p), digest], src, out, None, extras) == 0
    assert (out / "receipt.json").read_text() == "ok"
    assert p.read_text() == '{"x": 1}\n'                                    # the outside file is unchanged
    assert sorted(str(q.relative_to(src)) for q in src.rglob("*")) == before    # the lower tree gained no mount point and no file
    assert not (src / REL).exists()


# ---- wiring outside row_gate_cow (PR-REVIEW-4 on #846)
import json
from argparse import Namespace

import gate_preflight as GPF
import row_gate as RG


def gate_argv(src, out, *extra):
    return ["gate", "--local", "--cow", "--die", "x", "--src", str(src), "--base", "physical/base.json", "--asbuilt", REL,
            "--row", "ops:o.json", "--out", str(out), *extra]


def test_extra_ro_needs_cow_and_cannot_supply_the_base(tmp_path):
    src = tmp_path / "source"
    sealed(src)
    p, _ = make_extra(tmp_path)
    argv = gate_argv(src, tmp_path / "o", "--extra-ro", f"{REL}={p}")
    argv.remove("--cow")
    with pytest.raises(SystemExit) as e:
        RG.main(argv)
    assert e.value.code == 2                                               # --extra-ro without --cow
    with pytest.raises(SystemExit) as e:
        RG.main(gate_argv(src, tmp_path / "o2", "--extra-ro", f"physical/newbase.json={p}", "--base", "physical/newbase.json"))
    assert e.value.code == 2                                               # the base plan cannot be an extra file


def test_runner_gets_extras_only_when_given(tmp_path, monkeypatch):
    src = tmp_path / "source"
    sealed(src)
    p, digest = make_extra(tmp_path)
    seen = []
    monkeypatch.setenv("OT_ROW_GATE_CACHE", "0")
    monkeypatch.setattr(RG.COW, "mounted", lambda out: False)
    monkeypatch.setattr(RG, "preflight_stage", lambda a, argv: (argv, None))

    def launch(argv, src_, out_, ledger, extras=()):
        seen.append(list(extras))
        return 0

    monkeypatch.setattr(RG.COW, "run", launch)
    assert RG.main(gate_argv(src, tmp_path / "o", "--extra-ro", f"{REL}={p}:{digest}")) == 0
    assert seen[-1] == [dict(rel=REL, path=str(p), sha256=digest)]
    assert RG.main(gate_argv(src, tmp_path / "o3")) == 0 and seen[-1] == []


def test_receipt_records_the_extra_file_and_a_missing_asbuilt_is_not_ready(tmp_path, monkeypatch):
    src = tmp_path / "source"
    sealed(src)
    p, digest = make_extra(tmp_path)
    monkeypatch.setattr(RG, "rt_dir", lambda rt=None: str(tmp_path))
    monkeypatch.setattr(RG.COW, "mounted", lambda out: True)               # already inside the overlay: the gate itself runs
    rc = RG.main(gate_argv(src, tmp_path / "o", "--extra-ro", f"{REL}={p}"))
    rec = json.loads((tmp_path / "o" / "ROW-READY.json").read_text())
    assert rc == 1 and rec["extra_ro"] == [dict(rel=REL, path=str(p), sha256=digest)]
    assert rec["asbuilt"]["sha256"] == digest                              # the as-built is the extra file, not a source file
    argv = gate_argv(src, tmp_path / "o4", "--extra-ro", f"physical/other.json={p}")      # the as-built REL names nothing
    assert RG.main(argv) == 1
    rec = json.loads((tmp_path / "o4" / "ROW-READY.json").read_text())
    assert "input missing" in rec["why"][0]


def test_resume_key_changes_with_the_extra_file(tmp_path, monkeypatch):
    src = tmp_path / "source"
    sealed(src)
    p, _ = make_extra(tmp_path)
    for name in ("row_inputs", "env_inputs", "tool_identity"):
        monkeypatch.setattr(RG.RZ, name, (lambda *a, **k: ({}, set())) if name == "row_inputs" else (lambda *a, **k: {}))
    monkeypatch.setattr(RG.RZ, "tree_identity", lambda s: "tree")
    monkeypatch.setattr(RG.RZ, "json_paths", lambda path: [])
    class Opts(Namespace):                                              # every option the gate reads, unset = empty
        def __getattr__(self, name):
            return ""

    a = Opts(die="x", plan_name=None, row_id=None, overrides=[], drop_failed_rows=False, base="physical/base.json", asbuilt=REL,
                  row_meta=None, prior_writes=None, env=[], cow=True, extra_ro=[f"{REL}={p}"])
    R = {"base": {"sha256": "b"}, "asbuilt": {"sha256": "a"}}
    one = RG.resume_inputs(a, [], src, "rt", tmp_path, {}, "lane", R)
    assert "extra_ro" in one["apply"]
    p.write_text("another as-built\n")
    two = RG.resume_inputs(a, [], src, "rt", tmp_path, {}, "lane", R)
    assert one["apply"]["extra_ro"] != two["apply"]["extra_ro"]                              # a changed extra file re-runs the checkpointed steps
    a.extra_ro = []
    assert RG.resume_inputs(a, [], src, "rt", tmp_path, {}, "lane", R)["apply"]["extra_ro"] != two["apply"]["extra_ro"]


def test_preflight_sees_the_extra_as_built(tmp_path):
    src = tmp_path / "source"
    sealed(src)
    p, _ = make_extra(tmp_path)
    a = Namespace(extra_ro=[f"{REL}={p}:{'0' * 64}"])
    assert GPF.extra_map(a) == {REL: str(p)} and GPF.extra_map(Namespace()) == {}
    ok = GPF.inputs_visible(src, "physical/base.json", REL, [], [], None, extra=GPF.extra_map(a))
    assert ok["verdict"] == "PASS"
    miss = GPF.inputs_visible(src, "physical/base.json", REL, [], [], None)           # without the extra the as-built is missing
    assert miss["verdict"] == "FAIL" and "as-built" in miss["detail"] if "detail" in miss else miss["verdict"] == "FAIL"


def test_preflight_run_hands_the_extra_map_to_the_input_check(tmp_path, monkeypatch):
    seen = {}

    class Stop(Exception):
        pass

    def fake_inputs(*args, **kw):
        seen.update(kw)
        raise Stop

    monkeypatch.setattr(GPF, "rt_full", lambda rt: dict(verdict="PASS"))
    monkeypatch.setattr(GPF, "inputs_visible", fake_inputs)
    p, _ = make_extra(tmp_path)

    class Opts(Namespace):
        def __getattr__(self, name):
            return None

    a = Opts(out=str(tmp_path / "o"), base="physical/base.json", asbuilt=REL, extra_ro=[f"{REL}={p}"], env=[])
    with pytest.raises(Stop):
        GPF.run(a, [], tmp_path / "source", "rt", {}, None, None)
    assert seen["extra"] == {REL: str(p)}


def test_gate_inputs_declare_the_extra_file(tmp_path):
    p, _ = make_extra(tmp_path)

    class Opts(Namespace):
        def __getattr__(self, name):
            return None

    a = Opts(row=[], env=[], extra_ro=[f"{REL}={p}:{'0' * 64}"])
    assert any(str(p).startswith(d) for d in RG.gate_inputs(a, {}))          # the container declares the file's root
    assert not any(str(p).startswith(d) for d in RG.gate_inputs(Opts(row=[], env=[], extra_ro=[]), {}))
