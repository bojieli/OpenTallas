"""INGEST-LIB-ZST: the signed-1106 mirror stores NEW .lib files as .lib.zst; the store keeps plain names, plain sizes and plain sha256.  Pieces that run on the archive host are
exercised as the scripts they are (python3 -I -c ...), against a temp directory."""
import hashlib
import io
import json
import subprocess
import sys
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "autopilot"))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import signed_store as SS  # noqa: E402
import signed_store_ingest as SI  # noqa: E402

BODY = b"".join(b"cell (c%d) { area : %d; }\n" % (i, i) for i in range(4000))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def zst(b):
    return subprocess.run(["zstd", "-q", "-c"], input=b, capture_output=True).stdout


def py(script, stdin, *argv, cwd=None):
    return subprocess.run([sys.executable, "-I", "-c", script, *argv], input=stdin, capture_output=True, cwd=cwd)


def test_new_libs_are_stored_as_zst_after_a_verified_roundtrip_and_a_wrong_sha_keeps_the_plain_file(tmp_path):
    (tmp_path / "srv").mkdir()
    for n in ("a_tt.lib", "b_tt.lib", "c_tt.lib"):
        (tmp_path / "srv" / n).write_bytes(BODY)
    (tmp_path / "srv" / "c_tt.lib.zst").write_bytes(b"broken old")                  # a broken stored .zst is healed by a verified one
    want = {"srv/a_tt.lib": sha(BODY), "srv/b_tt.lib": "0" * 64, "srv/c_tt.lib": sha(BODY), "srv/gone_tt.lib": sha(BODY)}
    r = py(SI.ZST_LIBS_PY, json.dumps(want).encode(), str(tmp_path))
    assert r.returncode == 0 and r.stdout.strip() == b"2 of 4", r.stderr
    assert not (tmp_path / "srv/a_tt.lib").exists() and subprocess.run(["zstd", "-dc", str(tmp_path / "srv/a_tt.lib.zst")], capture_output=True).stdout == BODY
    assert (tmp_path / "srv/b_tt.lib").is_file() and not (tmp_path / "srv/b_tt.lib.zst").exists() and not list((tmp_path / "srv").glob("*.tmp"))
    assert not (tmp_path / "srv/c_tt.lib").exists() and subprocess.run(["zstd", "-dc", str(tmp_path / "srv/c_tt.lib.zst")], capture_output=True).stdout == BODY


def test_the_hash_tool_reports_the_plain_size_and_sha_of_a_stored_zst(tmp_path):
    (tmp_path / "x_tt.lib.zst").write_bytes(zst(BODY))
    (tmp_path / "y_tt.lib.zst").write_bytes(b"not zstd")
    (tmp_path / "z.log").write_bytes(b"plain")
    r = subprocess.run([sys.executable, "-I", str(HERE / "ot-autoclean.py"), "hash", "--base", str(tmp_path)], input="x_tt.lib\ny_tt.lib\nz.log\nnone_tt.lib\n", capture_output=True, text=True)
    out = json.loads(r.stdout)
    assert out["x_tt.lib"] == [len(BODY), sha(BODY)]
    assert out["y_tt.lib"] is None and "BROKEN-ZST" in r.stderr                      # broken: counts as absent (re-streamed, healed by the compress step), named on stderr
    assert out["z.log"] == [5, sha(b"plain")] and out["none_tt.lib"] is None
    (tmp_path / "w.def.zst").write_bytes(zst(BODY))                                  # only .lib names are read through a .zst
    r = subprocess.run([sys.executable, "-I", str(HERE / "ot-autoclean.py"), "hash", "--base", str(tmp_path)], input="w.def\n", capture_output=True, text=True)
    assert json.loads(r.stdout)["w.def"] is None


def test_the_archive_check_reads_plain_and_zst_and_names_every_failure(tmp_path):
    (tmp_path / "p_tt.lib").write_bytes(BODY)
    (tmp_path / "q_tt.lib.zst").write_bytes(zst(BODY))
    (tmp_path / "r_tt.lib.zst").write_bytes(zst(BODY)[:20])
    lines = "".join("%s  %s\n" % (s_, n) for s_, n in ((sha(BODY), "p_tt.lib"), (sha(BODY), "q_tt.lib"), (sha(BODY), "r_tt.lib"), ("0" * 64, "q_tt.lib"), (sha(BODY), "s_tt.lib")))
    r = py(SI_check(), lines.encode(), cwd=tmp_path)
    out = r.stdout.decode().splitlines()
    assert r.returncode == 1 and out == ["r_tt.lib: broken .zst", "q_tt.lib: FAILED", "s_tt.lib: missing"]
    ok = py(SI_check(), ("%s  p_tt.lib\n%s  q_tt.lib\n" % (sha(BODY), sha(BODY))).encode(), cwd=tmp_path)
    assert ok.returncode == 0 and ok.stdout == b""


def SI_check():
    return SS.ARCHIVE_CHECK_PY


def test_the_archive_tar_sends_plain_bytes_for_a_stored_zst_and_fails_on_a_broken_one(tmp_path):
    (tmp_path / "d").mkdir()
    (tmp_path / "d/p_tt.lib").write_bytes(BODY)
    (tmp_path / "d/q_tt.lib.zst").write_bytes(zst(BODY))
    want = json.dumps({"d/p_tt.lib": len(BODY), "d/q_tt.lib": len(BODY)}).encode()
    r = py(SS.ARCHIVE_TAR_PY, want, cwd=tmp_path)
    assert r.returncode == 0, r.stderr
    tf = tarfile.open(fileobj=io.BytesIO(r.stdout))
    assert {m.name: tf.extractfile(m).read() for m in tf} == {"d/p_tt.lib": BODY, "d/q_tt.lib": BODY}
    (tmp_path / "d/q_tt.lib.zst").write_bytes(b"junk")
    assert py(SS.ARCHIVE_TAR_PY, want, cwd=tmp_path).returncode != 0
    assert py(SS.ARCHIVE_TAR_PY, json.dumps({"d/none": 1}).encode(), cwd=tmp_path).returncode != 0


def test_the_switch_is_off_by_default():
    assert SI.LIB_ZST is False


def _local_archive(monkeypatch, tool_text):
    import tempfile
    tool = Path(tempfile.mkdtemp()) / "ot-autoclean.py"
    tool.write_text(tool_text)
    monkeypatch.setattr(SI, "HOST_TOOL", str(tool))
    monkeypatch.setattr(SI, "AGI", ["archive-shell"])
    monkeypatch.setattr(SI, "run", lambda cmd, inp=None, timeout=3600: subprocess.run(["sh", "-c", cmd[-1]], input=inp, capture_output=True, text=True))


def test_the_archives_old_tool_copy_keeps_the_libs_plain(tmp_path, monkeypatch):
    _local_archive(monkeypatch, "def hash_main(a): pass\n")                      # no zst_plain: its `hash` would call a stored .zst absent and stream the mirror again
    (tmp_path / "n_tt.lib").write_bytes(BODY)
    msg = SI.compress_new_libs(str(tmp_path), {"n_tt.lib": [len(BODY), sha(BODY)]}, ["n_tt.lib"], [])
    assert "stay plain" in msg and (tmp_path / "n_tt.lib").is_file() and not (tmp_path / "n_tt.lib.zst").exists()


def test_compress_step_takes_new_and_stale_replaced_libs_only(tmp_path, monkeypatch):
    _local_archive(monkeypatch, "def zst_plain(p): pass\n")
    for n in ("new_tt.lib", "stale_tt.lib", "old_tt.lib", "unverified_tt.lib", "x.log"):
        (tmp_path / n).write_bytes(BODY)
    good = {n: [len(BODY), sha(BODY)] for n in ("new_tt.lib", "stale_tt.lib", "old_tt.lib", "x.log")}      # unverified_tt.lib is not in good (hash differed)
    msg = SI.compress_new_libs(str(tmp_path), good, ["new_tt.lib", "unverified_tt.lib", "x.log"], ["stale_tt.lib"])
    assert msg.endswith("2 of 2"), msg
    assert (tmp_path / "new_tt.lib.zst").is_file() and (tmp_path / "stale_tt.lib.zst").is_file()
    for n in ("old_tt.lib", "unverified_tt.lib", "x.log"):                       # not written by this pass / not verified / not a lib: untouched
        assert (tmp_path / n).is_file() and not (tmp_path / (n + ".zst")).exists()


def test_a_symlinked_lib_is_never_compressed_or_removed(tmp_path):
    (tmp_path / "real.lib").write_bytes(BODY)
    (tmp_path / "l_tt.lib").symlink_to(tmp_path / "real.lib")
    r = py(SI.ZST_LIBS_PY, json.dumps({"l_tt.lib": sha(BODY)}).encode(), str(tmp_path))
    assert r.stdout.strip() == b"0 of 1" and (tmp_path / "l_tt.lib").is_symlink() and (tmp_path / "real.lib").is_file() and not (tmp_path / "l_tt.lib.zst").exists()


def test_the_zst_keeps_the_originals_mtime_and_mode_and_the_tar_sends_them(tmp_path):
    import os
    p = tmp_path / "m_tt.lib"; p.write_bytes(BODY); os.chmod(p, 0o640); os.utime(p, (1_000_000_000, 1_000_000_000))
    py(SI.ZST_LIBS_PY, json.dumps({"m_tt.lib": sha(BODY)}).encode(), str(tmp_path))
    z = tmp_path / "m_tt.lib.zst"
    assert (z.stat().st_mode & 0o7777, int(z.stat().st_mtime)) == (0o640, 1_000_000_000)
    r = py(SS.ARCHIVE_TAR_PY, json.dumps({"m_tt.lib": len(BODY)}).encode(), cwd=tmp_path)
    m = tarfile.open(fileobj=io.BytesIO(r.stdout)).getmembers()[0]
    assert (m.mode, m.mtime) == (0o640, 1_000_000_000)


def test_a_declared_size_smaller_than_the_real_one_ends_the_tar_with_an_error_not_a_hang(tmp_path):
    (tmp_path / "s_tt.lib.zst").write_bytes(zst(BODY))
    r = subprocess.run([sys.executable, "-I", "-c", SS.ARCHIVE_TAR_PY], input=json.dumps({"s_tt.lib": len(BODY) - 100}).encode(), capture_output=True, cwd=tmp_path, timeout=30)
    assert r.returncode != 0 and b"size mismatch" in r.stderr
    r = subprocess.run([sys.executable, "-I", "-c", SS.ARCHIVE_TAR_PY], input=json.dumps({"s_tt.lib": len(BODY) + 100}).encode(), capture_output=True, cwd=tmp_path, timeout=30)
    assert r.returncode != 0                                                    # declared LARGER: tarfile reports the short data


def test_next_pass_cleans_only_its_own_leftovers(tmp_path):
    (tmp_path / "t_tt.lib").write_bytes(BODY)                                   # a pass of ours crashed after the rename, before the unlink: plain + .zst of equal bytes
    (tmp_path / "t_tt.lib.zst").write_bytes(zst(BODY))
    (tmp_path / "u_tt.lib").write_bytes(BODY)                                   # plain + a .zst of OTHER bytes: both kept
    (tmp_path / "u_tt.lib.zst").write_bytes(zst(BODY + b"x"))
    (tmp_path / "v_tt.lib.zst.tmp").write_bytes(b"half written")                # our own temp name: removed
    (tmp_path / "foreign.tmp").write_bytes(b"not ours")                         # anything else: never touched
    (tmp_path / "w_tt.lib").write_bytes(BODY)
    py(SI.ZST_LIBS_PY, json.dumps({"w_tt.lib": sha(BODY)}).encode(), str(tmp_path))
    assert not (tmp_path / "t_tt.lib").exists() and (tmp_path / "t_tt.lib.zst").is_file()
    assert (tmp_path / "u_tt.lib").is_file() and (tmp_path / "u_tt.lib.zst").is_file()
    assert not (tmp_path / "v_tt.lib.zst.tmp").exists() and (tmp_path / "foreign.tmp").is_file()


def test_with_the_switch_off_no_archive_call_is_made_and_with_it_on_the_step_runs(monkeypatch):
    calls = []
    monkeypatch.setattr(SI, "run", lambda *a, **k: calls.append(a) or (_ for _ in ()).throw(AssertionError("archive called")))
    monkeypatch.setattr(SI, "say", lambda *a: calls.append(("say",) + a))
    monkeypatch.setattr(SI, "LIB_ZST", False)
    SI.lib_zst_step("h", "/b", {"x.lib": [1, "0" * 64]}, ["x.lib"], [])
    assert calls == []
    monkeypatch.setattr(SI, "LIB_ZST", True)
    monkeypatch.setattr(SI, "compress_new_libs", lambda *a: "ran")
    SI.lib_zst_step("h", "/b", {}, [], [])
    assert calls == [("say", "h", "ran")]


def test_broken_zst_named_by_the_hash_tool_is_logged(monkeypatch):
    said = []
    monkeypatch.setattr(SI, "say", lambda *a: said.append(" ".join(map(str, a))))
    class R:
        stdout = "{}"; stderr = "BROKEN-ZST /x/y_tt.lib.zst\nnoise\n"
    monkeypatch.setattr(SI, "run", lambda *a, **k: R())
    assert SI.hash_on_archive("epyc9", "hashcmd", "l\n", 60) == "{}"
    assert said == ["epyc9 BROKEN-ZST /x/y_tt.lib.zst"]


def test_archive_host_calls_the_lib_step_with_the_pass_results_after_the_verified_hash():
    """archive_host is far too wired to the fleet to run here; this pins the call itself: lib_zst_step(h, base, good, todo, free) comes AFTER `good` is built from the host-vs-archive hash and before the return"""
    import ast
    import inspect
    fn = ast.parse(inspect.getsource(SI.archive_host)).body[0]
    calls = [n for n in ast.walk(fn) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "lib_zst_step"]
    assert len(calls) == 1 and [a.id for a in calls[0].args] == ["h", "base", "good", "todo", "free"]
    good_line = next(n.lineno for n in ast.walk(fn) if isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "good" for t in n.targets))
    ret_line = max(n.lineno for n in ast.walk(fn) if isinstance(n, ast.Return))
    assert good_line < calls[0].lineno < ret_line
    assert not any(isinstance(n, ast.If) and getattr(n.test, "id", "") == "LIB_ZST" for n in ast.walk(fn))       # the switch is read in lib_zst_step only, one gate


def test_archive_host_reads_both_hashes_through_hash_on_archive_and_never_runs_the_hash_directly():
    """a revert to run(AGI + [hash_], ...).stdout at either hash call would drop BROKEN-ZST from the log with every other test green"""
    import ast
    import inspect
    fn = ast.parse(inspect.getsource(SI.archive_host)).body[0]
    named = [n for n in ast.walk(fn) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "hash_on_archive"]
    assert len(named) == 2 and all(getattr(c.args[0], "id", "") == "h" and getattr(c.args[1], "id", "") == "hash_" for c in named)
    first, second = sorted(c.lineno for c in named)
    assert first < second
    for n in ast.walk(fn):                                                  # no direct call of run(...) with the hash command left
        if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "run":
            assert "hash_" not in ast.dump(n), "a hash call that bypasses hash_on_archive at line %d" % n.lineno
