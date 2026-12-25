"""count_inputs: dirty inputs are committed, so restoring the checkout keeps the rows; a failing commit tool is reported."""
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import count_inputs as C


def repo(tmp_path, tool):
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")
    os.environ.update({k: env[k] for k in env if k.startswith("GIT_")})
    (tmp_path / "lanes").mkdir()
    (tmp_path / "bin").mkdir()
    (tmp_path / "lanes" / "SIGNED-EXCLUDE.tsv").write_text("a\n")
    (tmp_path / "bin" / "coord-commit.sh").write_text(tool)
    (tmp_path / "bin" / "coord-commit.sh").chmod(0o755)
    for argv in (["init", "-q"], ["add", "-A"], ["commit", "-qm", "0"]):
        subprocess.run(["git", "-C", str(tmp_path)] + argv, check=True)


def test_rows_survive_a_restore_after_commit(tmp_path):
    repo(tmp_path, "#!/bin/sh\nm=$1; shift; git add -- \"$@\" && git commit -qm \"$m\"\n")
    f = tmp_path / "lanes" / "SIGNED-EXCLUDE.tsv"
    f.write_text("a\nb\n")
    (tmp_path / "lanes" / "DB-OUTLINE.tsv").write_text("new\n")
    ok, files = C.commit(tmp_path)
    assert ok and sorted(files) == ["lanes/DB-OUTLINE.tsv", "lanes/SIGNED-EXCLUDE.tsv"]
    subprocess.run(["git", "-C", str(tmp_path), "checkout", "--", "."], check=True)
    assert f.read_text() == "a\nb\n"


def test_a_failed_commit_is_not_ok(tmp_path):
    repo(tmp_path, "#!/bin/sh\nexit 1\n")
    (tmp_path / "lanes" / "SIGNED-EXCLUDE.tsv").write_text("a\nb\n")
    ok, why = C.commit(tmp_path)
    assert not ok and "SIGNED-EXCLUDE" in why
