"""tap stub on the block's own terminal, through the real port-line writer: a stub that misses the terminal moves onto it, a touching one
stays, PG clearance holds, two taps never get the same place, an M8 obstruction of the abstract is refused, off = unchanged"""
import pytest
import die_trial as DT

W, L = DT.TAP_PIN_W_UM, DT.TAP_PIN_LEN_UM


class Plan:
    parts = {"pa": {"type": "ta"}, "pb": {"type": "ta"}}

    def to_die(self, part, pt):
        return (pt[0] + 10.0, pt[1] + 20.0)

    def to_type(self, part, pt):
        return (pt[0] - 10.0, pt[1] - 20.0)


def abstract(tmp_path, pins, obs_m8=()):
    d = tmp_path / "abstracts"
    d.mkdir(exist_ok=True)
    txt = "MACRO m\n"
    for pin, (layer, r) in pins.items():
        txt += f"  PIN {pin}\n    PORT\n      LAYER {layer} ;\n        RECT {' '.join(f'{v:.3f}' for v in r)} ;\n    END\n  END {pin}\n"
    txt += "  OBS\n    LAYER M8 ;\n" + "".join(f"      RECT {' '.join(f'{v:.3f}' for v in r)} ;\n" for r in obs_m8) + "  END\nEND m\n"
    (d / "sta.lef").write_text(txt)
    return d


@pytest.fixture
def on(monkeypatch):
    monkeypatch.setattr(DT, "die_m8_stripes", lambda P: [])
    monkeypatch.setattr(DT, "TAP_PIN_PG_CLEAR", True)
    monkeypatch.setattr(DT, "TAP_STUB_MOVED", [])
    return monkeypatch


def lines(taps, root=(0.0, 0.0)):
    out = DT.clock_port_lines(Plan(), root, taps)
    got = {}
    for ln in out[1:]:
        t = ln.split()
        got[t[2]] = tuple(float(v) for v in ln.split("{")[1].split("}")[0].split())
    return got


def overlaps(xy, r):
    x, y = xy
    return x - L / 2 < r[2] and x + L / 2 > r[0] and y - W / 2 < r[3] and y + W / 2 > r[1]


TERM = (0.100, 0.000, 0.132, 0.768)
TERM_DIE = (10.100, 20.0, 10.132, 20.768)


def setup(on, tmp_path, pins=None, obs=()):
    d = abstract(tmp_path, pins or {"clk_t3": ("M7", TERM)}, obs)
    smod = {"ta": "sta"}
    on.setattr(DT, "TAP_STUB_ON_TERMINAL", True)
    on.setattr(DT, "TAP_TERMINAL_LEF", DT.tap_terminal_resolver(Plan(), d, smod))
    on.setattr(DT, "TAP_STUB_OBS", DT.tap_stub_obs_resolver(Plan(), d, smod))


def test_stub_above_the_terminal_end_moves_onto_it_and_is_recorded(on, tmp_path):
    setup(on, tmp_path)
    taps = [("t_a__clk_t3", 10.116, 20.868, "pa", "clk_t3", 0)]
    on.setattr(DT, "TAP_STUB_ON_TERMINAL", False)
    base = lines(taps)["t_a__clk_t3"]
    assert not overlaps(base, TERM_DIE)                       # the old stub misses (the START 140)
    on.setattr(DT, "TAP_STUB_ON_TERMINAL", True)
    new = lines(taps)["t_a__clk_t3"]
    assert overlaps(new, TERM_DIE) and abs((new[1] - 0.04) / 0.08 - round((new[1] - 0.04) / 0.08)) < 1e-6
    rec = DT.tap_stub_record()
    assert rec["count"] == 1 and rec["first"][0][0] == "t_a__clk_t3"


def test_switch_off_is_unchanged_and_missing_rectangle_falls_back(on, tmp_path):
    setup(on, tmp_path, pins={"other": ("M7", TERM)})              # the terminal is not in the LEF: fallback
    taps = [("t_a__clk_t3", 10.116, 20.868, "pa", "clk_t3", 0)]
    a = lines(taps)
    on.setattr(DT, "TAP_STUB_ON_TERMINAL", False)
    assert lines(taps) == a and DT.TAP_STUB_MOVED == []


def test_touching_stub_stays(on, tmp_path):
    setup(on, tmp_path)
    taps = [("t_a__clk_t3", 10.116, 20.40, "pa", "clk_t3", 0)]
    got = lines(taps)
    on.setattr(DT, "TAP_STUB_ON_TERMINAL", False)
    assert got == lines(taps) and DT.TAP_STUB_MOVED == []


def test_two_taps_on_one_terminal_never_get_the_same_place(on, tmp_path):
    setup(on, tmp_path)
    taps = [("t_a__clk_t3", 10.116, 20.868, "pa", "clk_t3", 0), ("t_b__clk_t3", 10.116, 20.868, "pb", "clk_t3", 1)]
    got = lines(taps)
    a, b = got["t_a__clk_t3"], got["t_b__clk_t3"]
    assert a != b and abs(a[1] - b[1]) >= W + DT.TAP_STUB_GAP_UM - 1e-9                 # distinct tracks, spacing kept
    assert overlaps(a, TERM_DIE) and overlaps(b, TERM_DIE)


def test_m8_obstruction_over_the_terminal_is_refused(on, tmp_path):
    # M8 OBS of the abstract covers the whole terminal's y range: no stub place on it
    setup(on, tmp_path, obs=[(0.0, -0.05, 0.3, 0.80)])
    taps = [("t_a__clk_t3", 10.116, 20.868, "pa", "clk_t3", 0)]
    with pytest.raises(ValueError, match="t_a__clk_t3"):
        lines(taps)


def test_m8_obstruction_over_part_of_the_terminal_picks_a_clear_track(on, tmp_path):
    setup(on, tmp_path, obs=[(0.0, 0.60, 0.3, 0.80)])               # top of the terminal blocked
    taps = [("t_a__clk_t3", 10.116, 20.868, "pa", "clk_t3", 0)]
    xy = lines(taps)["t_a__clk_t3"]
    assert overlaps(xy, TERM_DIE) and xy[1] + W / 2 <= 20.60 + 1e-9


def test_pg_clearance_holds_and_no_track_raises(on, tmp_path):
    setup(on, tmp_path)
    on.setattr(DT, "die_m8_stripes", lambda P: [(20.30, 20.42, 0.0, 99.0)])
    xy = lines([("t_a__clk_t3", 10.116, 20.868, "pa", "clk_t3", 0)])["t_a__clk_t3"]
    g = DT.TAP_PIN_PG_GAP_UM
    assert xy[1] - W / 2 - g >= 20.42 - 1e-9 or xy[1] + W / 2 + g <= 20.30 + 1e-9
    on.setattr(DT, "die_m8_stripes", lambda P: [(19.0, 21.0, 0.0, 99.0)])
    with pytest.raises(ValueError):
        lines([("t_a__clk_t3", 10.116, 20.868, "pa", "clk_t3", 0)])


def test_cli_guard_and_resolver(tmp_path, capsys):
    with pytest.raises(SystemExit) as e:
        DT.main(["kit", str(tmp_path / "plan.json"), "--out", str(tmp_path / "o"), "--tap-stub-on-terminal"])
    assert e.value.code == 2 and "needs --tap-pins-pg-clear" in capsys.readouterr().err
    d = abstract(tmp_path, {"clk_t3": ("M7", TERM)})
    r = DT.tap_terminal_resolver(Plan(), d, {"ta": "sta"})
    assert r("pa").endswith("sta.lef") and DT.tap_terminal_resolver(Plan(), d, {"ta": "nope"})("pa") is None


def _write_kit_src():
    import ast, pathlib
    tree = ast.parse(pathlib.Path(DT.__file__).read_text())
    return next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "write_kit")


def test_write_kit_wires_the_hook_before_the_clock_stage_and_records_the_move():
    """AST, as #761: write_kit must (1) set TAP_TERMINAL_LEF / TAP_STUB_OBS from the resolvers, inside `if TAP_STUB_ON_TERMINAL`,
    BEFORE _kit_stage("clock tree"), and (2) store meta["tap_stub_moved"] = tap_stub_record() under the same flag"""
    import ast
    fn = _write_kit_src()
    sets, stage_line, rec = {}, None, None
    for n in ast.walk(fn):
        if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Subscript):
            t = n.targets[0]
            if isinstance(t.slice, ast.Constant) and isinstance(n.value, ast.Call):
                f = n.value.func
                if t.slice.value in ("TAP_TERMINAL_LEF", "TAP_STUB_OBS") and isinstance(t.value, ast.Call) and getattr(t.value.func, "id", "") == "globals":
                    sets[t.slice.value] = (n.lineno, getattr(f, "id", None))
                if t.slice.value == "tap_stub_moved" and getattr(f, "id", None) == "tap_stub_record":
                    rec = n.lineno
        if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "_kit_stage" and n.args and getattr(n.args[0], "value", None) == "clock tree":
            stage_line = n.lineno
    assert sets.get("TAP_TERMINAL_LEF", (0, 0))[1] == "tap_terminal_resolver", sets
    assert sets.get("TAP_STUB_OBS", (0, 0))[1] == "tap_stub_obs_resolver", sets
    assert stage_line and all(l < stage_line for l, _ in sets.values()), (sets, stage_line)
    assert rec and rec > stage_line, (rec, stage_line)
    guarded = [n for n in ast.walk(fn) if isinstance(n, ast.If) and getattr(n.test, "id", "") == "TAP_STUB_ON_TERMINAL"]
    assert len(guarded) >= 2


def test_stubs_20_and_30_nm_apart_are_refused_and_spacing_is_exact():
    r = DT.StubRegistry()
    r.add("a", 10.0, 20.0)
    for dy in (0.0, 0.02, 0.03, 0.11):                      # centre offsets: touching, 20 nm, 30 nm, 110 nm (< 80 + 40 nm)
        assert not r.ok("b", 10.0, 20.0 + dy), dy
    assert r.ok("b", 10.0, 20.0 + 0.12) and r.ok("a", 10.0, 20.0)      # exactly width + gap clear; own place is fine
    assert not r.ok("b", 10.0 + 0.30, 20.02) and r.ok("b", 10.0 + 0.36 + 0.04, 20.02)


def test_two_stubs_20_nm_apart_through_the_writer_split_and_the_refusal_names_the_obstruction(on, tmp_path):
    setup(on, tmp_path)
    taps = [("t_a__clk_t3", 10.116, 20.868, "pa", "clk_t3", 0), ("t_b__clk_t3", 10.116, 20.868 + 0.02, "pb", "clk_t3", 1)]
    got = lines(taps)
    assert abs(got["t_a__clk_t3"][1] - got["t_b__clk_t3"][1]) >= W + DT.TAP_STUB_GAP_UM - 1e-9
    setup(on, tmp_path, obs=[(0.0, -0.05, 0.3, 0.80)])
    with pytest.raises(ValueError, match="refused by: an M8 obstruction of the abstract"):
        lines(taps[:1])
    setup(on, tmp_path)                                     # one terminal, room for ~9 tracks; fill it with 12 taps
    many = [(f"t_{i}__clk_t3", 10.116, 20.868, "pa", "clk_t3", i) for i in range(12)]
    with pytest.raises(ValueError, match="refused by: another tap stub within M8 spacing"):
        lines(many)


def test_main_passes_the_switch_on():
    """AST: the CLI main() copies a.tap_stub_on_terminal into globals()["TAP_STUB_ON_TERMINAL"] (removing it leaves the flag inert)"""
    import ast, pathlib
    tree = ast.parse(pathlib.Path(DT.__file__).read_text())
    hits = [n for n in ast.walk(tree) if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Subscript)
            and isinstance(n.targets[0].value, ast.Call) and getattr(n.targets[0].value.func, "id", "") == "globals"
            and getattr(n.targets[0].slice, "value", None) == "TAP_STUB_ON_TERMINAL"
            and isinstance(n.value, ast.Attribute) and n.value.attr == "tap_stub_on_terminal"]
    assert len(hits) == 1
