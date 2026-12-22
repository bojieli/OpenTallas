"""COORD 12-22: ONE dump_marks.py on main.  Its classify wrapper must accept whatever drc_truth passes TODAY (load_box, historical, need), tested against the real drc_truth."""
import ast
import inspect
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import drc_truth as T
import dump_marks as D
from test_drc_truth import mk, A_GAP, A_OWN, B_MARK, B_NEAR


def marker():
    return mk("Metal Spacing", [271621, 326496, 271727, 326544], "M6", ["net:VDD", "net:cland_raw_reset_out[0]"],
              [([6516, 326208, 1488396, 326496], "VDD"), ([271621, 326544, 271675, 326576], "cland_raw_reset_out[0]")])


def test_the_wrapper_dumps_the_marks_and_returns_the_real_result(tmp_path):
    out = tmp_path / "m.json"
    want = T.classify([marker()])
    orig = D.install(T, str(out))
    try:
        got = T.classify([marker()])
    finally:
        T.classify = orig
    assert got == want and json.loads(out.read_text()) == json.loads(json.dumps([marker()]))


def test_every_keyword_of_todays_classify_goes_through(tmp_path):
    orig = D.install(T, str(tmp_path / "m.json"))
    try:
        kws = [n for n, p in inspect.signature(orig).parameters.items() if p.kind is inspect.Parameter.KEYWORD_ONLY]
        assert "load_box" in kws                                   # the keyword that broke the private copies
        assert T.classify([marker()], 24, historical=True, load_box=None)["real_candidates"] in (0, 1)
        for k in kws:
            assert T.classify([marker()], **{k: inspect.signature(orig).parameters[k].default})
    finally:
        T.classify = orig


def test_the_call_drc_truth_run_makes_is_accepted():
    """the actual call site in drc_truth.run: classify(marks, load_box=...) (read from the source, so a new keyword there is caught)"""
    tree = ast.parse((Path(T.__file__)).read_text())
    run = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "run")
    calls = [n for n in ast.walk(run) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "classify"]
    assert calls
    for c in calls:
        kw = {k.arg: None for k in c.keywords if k.arg}
        sig = inspect.signature(T.classify)
        sig.bind([marker()], *([24] * (len(c.args) - 1)), **kw)    # the real classify accepts it ...
        orig = D.install(T, "/dev/null")
        try:
            T.classify([marker()], *([24] * (len(c.args) - 1)), **kw)    # ... and so does the wrapper
        finally:
            T.classify = orig


def test_private_style_wrapper_breaks_and_this_one_does_not(tmp_path):
    def old_spy(marks, need=T.MIN_GAP_NM):               # the private copy
        return None
    try:
        old_spy([marker()], load_box=None)
        raised = False
    except TypeError:
        raised = True
    assert raised


def test_no_hard_coded_rt_path():
    src = Path(D.__file__).read_text()
    assert "/rt/" not in src.replace("pinned rt version", "")


def test_a_keyword_that_changes_the_result_is_really_forwarded(tmp_path):
    marks = [mk("Lef58EolKeepOut", A_GAP, "M5", ["net:n1"], A_OWN), mk("Metal Spacing", B_MARK, "M4", ["net:n1", "net:n2"], B_NEAR),
             mk("Short", B_MARK, "M4", ["net:n1", "net:n2"], B_NEAR), mk("Lef58EolKeepOut", A_GAP, "M5", ["net:n1"], A_OWN[:2])]
    plain, hist = T.classify(marks), T.classify(marks, historical=True)
    assert (plain["class_a"], plain["class_b"], plain["real_candidates"]) != (hist["class_a"], hist["class_b"], hist["real_candidates"])
    orig = D.install(T, str(tmp_path / "m.json"))
    try:
        got = T.classify(marks, historical=True)
    finally:
        T.classify = orig
    assert (got["class_a"], got["class_b"], got["real_candidates"]) == (hist["class_a"], hist["class_b"], hist["real_candidates"])
