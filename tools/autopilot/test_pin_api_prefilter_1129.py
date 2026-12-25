"""TICK-FAST-3 11-29: _pin_api_gaps skips a file that never names the pinned module; the gaps it finds are unchanged."""
import kit_wave as KW


def _tree(root, files):
    d = root / "tools" / "die_plan"
    d.mkdir(parents=True)
    for n, t in files.items():
        (d / n).write_text(t)
    return str(root)


def test_gaps_found_and_unrelated_files_not_tokenized(tmp_path, monkeypatch):
    new = _tree(tmp_path / "new", {
        "pinned.py": "def old_api():\n    pass\n",
        "user.py": "x = 1\n\n\n   \nimport pinned as P\nP.old_api()\nP.raw_tap_hold()\n",
        "frm.py": "if 1:\n    from pinned import gone\n",
        "other.py": "import os\nos.getcwd()\n",
    })
    old = _tree(tmp_path / "old", {"pinned.py": "def old_api():\n    pass\n"})
    seen = []
    real = KW._code_only_file
    monkeypatch.setattr(KW, "_code_only_file", lambda f: (seen.append(f.name), real(f))[1])
    assert KW._pin_api_gaps(new, old, ["pinned.py"]) == ["frm.py: pinned.gone", "user.py: pinned.raw_tap_hold"]
    assert sorted(seen) == ["frm.py", "user.py"]


def test_inner_steps_are_timed():
    for n in ("flush_enqueues", "enqueue_pass", "auto_visual_review_step", "kpg_rules_pass", "visual_queue_publish"):
        assert n in KW.STEP_TIMED and callable(getattr(KW, n))
