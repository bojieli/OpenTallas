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
