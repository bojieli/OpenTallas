"""A read recorded by stat of an executable file (content digest + ":x") must hit again while content and exec bit are unchanged."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ot_action as A  # noqa: E402


class HC:
    def __init__(self):
        self.n_hash = self.n_hit = 0

    def get(self, *a):
        return None

    def put(self, *a):
        pass


def test_executable_stat_read_hits_and_misses_on_a_change(tmp_path, monkeypatch):
    monkeypatch.setattr(A, "file_digest", lambda p, roots, hc, st: Path(p).read_text())
    f = tmp_path / "run.sh"
    f.write_text("one")
    f.chmod(0o755)
    roots = A.Roots([("T", str(tmp_path))])
    np = roots.norm(str(f))
    want = A.fingerprint(str(f), "S", roots, HC())
    assert want == "F:one:x"
    entry = {"reads": {np: want}}
    assert A.check_entry(entry, roots, HC(), str(tmp_path / "w")) is None
    f.chmod(0o644)
    assert A.check_entry(entry, roots, HC(), str(tmp_path / "w"))
    f.chmod(0o755)
    f.write_text("two")
    assert A.check_entry(entry, roots, HC(), str(tmp_path / "w"))
