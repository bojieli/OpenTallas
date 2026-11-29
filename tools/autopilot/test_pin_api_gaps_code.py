"""P-KIT-RT-PIN-STALE: pin_api_gaps reads code, not strings / comments, so a valid BIND-PIN set is no longer refused (whole bind rt fallback)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402


def _rt(root, files):
    d = root / "tools" / "die_plan"
    d.mkdir(parents=True)
    for n, t in files.items():
        (d / n).write_text(t)
    return str(root)


def test_strings_comments_and_non_importers_are_not_uses(tmp_path):
    old = _rt(tmp_path / "old", {"reset_tree.py": "def build():\n    pass\n"})
    new = _rt(tmp_path / "new", {
        "reset_tree.py": "def build():\n    pass\ndef raw_tap_hold():\n    pass\n",
        "check.py": "import reset_tree\nFILES = ['reset_tree.py', 'reset_tree.tcl']\n# reset_tree._kept_site is checked there\nreset_tree.build()\n",
        "doc.py": "MSG = 'see reset_tree.raw_tap_hold'\nx = f'{1} reset_tree.tcl'\n",
        "loose.py": "reset_tree.raw_tap_hold()\n",                       # never imports reset_tree
    })
    assert KW.pin_api_gaps(new, old, ["reset_tree.py", "reset_tree.tcl"]) == []


def test_real_uses_still_refused(tmp_path):
    old = _rt(tmp_path / "old", {"reset_tree.py": "def build():\n    pass\n"})
    new = _rt(tmp_path / "new", {
        "reset_tree.py": "def build():\n    pass\n",
        "gen_phys.py": "import reset_tree as RT\nRT.raw_tap_hold()\n",
        "bind.py": "def f():\n    from reset_tree import build, wf_plan as W\n",
    })
    assert KW.pin_api_gaps(new, old, ["reset_tree.py"]) == ["bind.py: reset_tree.wf_plan", "gen_phys.py: reset_tree.raw_tap_hold"]


def test_bind_pins_survive_file_list_strings(tmp_path, monkeypatch):
    old = _rt(tmp_path / "old", {"reset_tree.py": "def build():\n    pass\n"})
    new = _rt(tmp_path / "new", {"reset_tree.py": "def build():\n    return 1\n", "check.py": "import reset_tree\nG = ('reset_tree.py',)\n"})
    hashes = {old: {"reset_tree.py": "h_old"}, new: {"reset_tree.py": "h_new"}}
    monkeypatch.setattr(KW, "rt_generator_hashes", lambda d: hashes[str(d)])
    pins = KW.bind_pins({"generators": {"reset_tree.py": "h_old"}}, new, old, "7c67033baee2")
    assert pins and pins["files"] == {"reset_tree.py": "h_old"}             # newest rt + the bind's generator pinned, not the whole bind rt
