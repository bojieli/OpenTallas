import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW   # noqa: E402


def test_bind_pin_skew_lines_are_summarised(capsys, monkeypatch):
    monkeypatch.setattr(KW, "BIND_PIN_SKEW_SEEN", KW.collections.Counter())
    for _ in range(50):
        KW.bind_pin_skew_note(["reset_tree.py -> check.py"])
    for i in range(5):
        KW.bind_pin_skew_note([f"g{i}.py"])
    out = capsys.readouterr().out
    assert out.count("KW_BIND_PIN_SKEW pin refused") == 3
    KW._bind_pin_skew_summary()
    assert "KW_BIND_PIN_SKEW_SUMMARY 55 refusal(s), 6 distinct" in capsys.readouterr().out
