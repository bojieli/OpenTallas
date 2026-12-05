def test_native_diagnostics_match_published_summary():
    import json
    from pathlib import Path
    from diagnostic_summary import summarize

    root = Path(__file__).parent
    assert summarize(root) == json.loads((root / "family-diagnostics.json").read_text())
