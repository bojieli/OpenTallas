"""TICK-FAST-2 11-29: pin_api_gaps is memoized on the scanned files' stats, gives the same answer, and sees an edited file."""
import os, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402


def mk(root, files):
    dp = Path(root) / "tools" / "die_plan"
    dp.mkdir(parents=True, exist_ok=True)
    for n, t in files.items():
        (dp / n).write_text(t)
    return str(root)


def test_memo_same_answer_and_edit_invalidates(tmp_path, monkeypatch):
    new = mk(tmp_path / "new", {"reset_tree.py": "def a():\n    pass\n", "gen_phys.py": "import reset_tree\nreset_tree.a()\nreset_tree.b()  # 'reset_tree.c'\n"})
    old = mk(tmp_path / "old", {"reset_tree.py": "def a():\n    pass\n"})
    KW.PIN_API_MEMO.clear(); KW.CODE_ONLY_MEMO.clear()
    calls = []
    real = KW._code_only
    monkeypatch.setattr(KW, "_code_only", lambda t: calls.append(1) or real(t))
    g1 = KW.pin_api_gaps(new, old, ["reset_tree.py"])
    assert g1 == ["gen_phys.py: reset_tree.b"]
    n1 = len(calls)
    assert KW.pin_api_gaps(new, old, ["reset_tree.py"]) == g1 and len(calls) == n1          # memo hit: no tokenize
    g1.append("x")
    assert KW.pin_api_gaps(new, old, ["reset_tree.py"]) == ["gen_phys.py: reset_tree.b"]   # callers get a copy
    f = Path(new) / "tools" / "die_plan" / "gen_phys.py"
    f.write_text("import reset_tree\nreset_tree.a()\n")
    st = f.stat(); os.utime(f, ns=(st.st_atime_ns, st.st_mtime_ns + 10**9))
    assert KW.pin_api_gaps(new, old, ["reset_tree.py"]) == []                               # an edited file is rescanned
    o = Path(old) / "tools" / "die_plan" / "reset_tree.py"
    o.write_text("def a():\n    pass\ndef b():\n    pass\n")
    st = o.stat(); os.utime(o, ns=(st.st_atime_ns, st.st_mtime_ns + 10**9))
    f.write_text("import reset_tree\nreset_tree.b()\n"); st = f.stat(); os.utime(f, ns=(st.st_atime_ns, st.st_mtime_ns + 2 * 10**9))
    assert KW.pin_api_gaps(new, old, ["reset_tree.py"]) == []                               # bind rt now defines b


def test_code_only_file_shared_across_names(tmp_path, monkeypatch):
    files = {"m1.py": "x = 1\n", "m2.py": "y = 1\n"}
    files.update({f"u{i}.py": "import m1\nimport m2\nm1.x\nm2.y\n" for i in range(5)})
    new = mk(tmp_path / "new", files)
    old = mk(tmp_path / "old", {"m1.py": "x = 1\n", "m2.py": "y = 1\n"})
    KW.PIN_API_MEMO.clear(); KW.CODE_ONLY_MEMO.clear()
    calls = []
    real = KW._code_only
    monkeypatch.setattr(KW, "_code_only", lambda t: calls.append(1) or real(t))
    assert KW.pin_api_gaps(new, old, ["m1.py", "m2.py"]) == []
    assert len(calls) <= 7                                                                  # each file tokenized once, not once per name
