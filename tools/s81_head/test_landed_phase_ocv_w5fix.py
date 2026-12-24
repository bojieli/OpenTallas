import importlib.util, os, sys, tempfile, json, re
here = os.path.dirname(os.path.abspath(__file__))
def load(n, f):
    sp = importlib.util.spec_from_file_location(n, os.path.join(here, f)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
new = load("new", "landed_phase_ocv.py"); new_src = open(os.path.join(here, "landed_phase_ocv.py")).read()
def mk(corners=("TT", "FF"), clk=True, gate=("TT", "FF"), old_layout=False):
    d = tempfile.mkdtemp()
    os.makedirs(d + ("/clock" if old_layout else "/clk"))
    if clk: open(d + ("/clock" if old_layout else "/clk") + "/tree.json", "w").write("{}")
    for c in corners:
        os.makedirs(f"{d}/out_{c}"); open(f"{d}/out_{c}/arr_{c}.txt", "w").write("T p 1.0\n")
    for c in gate: open(f"{d}/tap_arrivals_{c}.json", "w").write(json.dumps({"taps": [{"port": "p", "late_ps": 1.0}]}))
    return d
def bad(d, **kw):
    try: new.require_inputs(d, **kw)
    except SystemExit as e: return e.code == 2
    return False

def mutant(old, new_, bad_case):
    assert new_src.count(old) == 1, old
    ns = {"__name__": "mut"}; exec(compile(new_src.replace(old, new_), "mut", "exec"), ns)
    try: ns["require_inputs"](bad_case()); return True      # accepted -> guard was live
    except SystemExit: return False
def both(bad_case):
    o1, o2 = 'if (run / "clock").is_dir() and not (run / "clk").is_dir():', 'if not (run / "clk" / "tree.json").is_file():'
    assert new_src.count(o1) == 1 and new_src.count(o2) == 1
    ns = {"__name__": "mut"}; exec(compile(new_src.replace(o1, "if False:").replace(o2, "if False:"), "mut", "exec"), ns)
    try: ns["require_inputs"](bad_case()); return True
    except SystemExit: return False

def test_complete_layout_accepted():
    assert not bad(mk()), "complete layout must pass"
def test_gate_check_off_accepts_missing_gate_files():
    assert not bad(mk(gate=()), source_check="off"), "gate files not required when the check is explicitly off"

def test_refuse_missing_ff_arrival():
    assert bad(mk(corners=("TT",))), "planted missing FF arr must fail"
def test_refuse_missing_ff_tap_arrivals():
    assert bad(mk(gate=("TT",))), "missing FF tap_arrivals must fail"
def test_refuse_empty_tap_arrivals():
    d = mk(); open(d + "/tap_arrivals_FF.json", "w").close(); assert bad(d), "empty tap_arrivals must fail"
def test_refuse_empty_arrival():
    d = mk(); open(d + "/out_FF/arr_FF.txt", "w").close(); assert bad(d), "empty arr must fail"
def test_refuse_old_layout():
    assert bad(mk(old_layout=True)), "RUN/clock/ (a5e_proof3 layout) must be refused"
def test_refuse_missing_tree_json():
    assert bad(mk(clk=False)), "missing tree.json must fail"
def test_refuse_missing_ff_arrival_even_with_check_off():
    assert bad(mk(corners=("TT",)), source_check="off"), "missing FF arr fails even with the check off"
def test_silent_corner_skip_is_gone():
    # the pre-fix code skipped a missing corner silently (`if not f.is_file(): continue` in main's corner loop): it must be gone
    assert not re.search(r"if not f\.is_file\(\):\n\s+continue", new_src), "silent corner skip is back"
def test_refuse_old_layout_with_exit_2():
    # old layout is refused with its own message (not only through the missing tree.json)
    try: new.require_inputs(mk(old_layout=True))
    except SystemExit as e: assert e.code == 2
    else: assert False, "old layout accepted"

def test_mutant_skip_restored_accepts_missing_ff():
    # MUTANT: restore the skip -> the missing-FF case is accepted (guard is live)
    try: new.require_inputs(mk(corners=("TT",)), _skip_missing_corner=True); mutant_accepts = True
    except SystemExit: mutant_accepts = False
    assert mutant_accepts, "mutant (skip restored) must accept the missing FF file"
def test_mutant_M1():
    assert mutant('if not f.is_file() or f.stat().st_size == 0:', 'if False:', lambda: mk(corners=("TT",))), "M1 missing corner arrival not an error"
def test_mutant_M2():
    assert mutant('if not f.is_file() or f.stat().st_size == 0:', 'if not f.is_file():', lambda: (lambda d: (open(d + "/out_FF/arr_FF.txt", "w").close(), d)[1])(mk())), "M2 empty arrival file not an error"
def test_mutant_M3():
    assert mutant('if not g.is_file() or g.stat().st_size == 0:', 'if False:', lambda: mk(gate=("TT",))), "M3 missing tap_arrivals not an error"
def test_mutant_M4():
    assert mutant('if not g.is_file() or g.stat().st_size == 0:', 'if not g.is_file():', lambda: (lambda d: (open(d + "/tap_arrivals_FF.json", "w").close(), d)[1])(mk())), "M4 empty tap_arrivals not an error"
def test_mutant_M5():
    assert mutant('if not (run / "clk" / "tree.json").is_file():', 'if False:', lambda: mk(clk=False)), "M5 missing clk/tree.json not an error"
def test_mutant_old_layout_guard_alone_covered():
    # the old-layout guard alone is redundant with the tree.json guard (an old-layout dir has no clk/tree.json): breaking only one of the two stays red,
    # breaking both accepts the old layout -> the pair is what refuses it
    assert not mutant('if (run / "clock").is_dir() and not (run / "clk").is_dir():', 'if False:', lambda: mk(old_layout=True)), "old-layout guard alone is covered by the tree.json guard"
def test_mutant_M7_both_layout_guards_off():
    assert both(lambda: mk(old_layout=True)), "M7 old (non start.sh proof) layout accepted when both layout guards are off"
def test_mutant_M6():
    assert mutant('        raise InputError(2)', '        pass', lambda: mk(corners=("TT",))), "M6 errors collected but never raised"

def test_main_calls_guard_before_tools():
    # main() really calls the guard before touching tools
    import subprocess
    r = subprocess.run([sys.executable, "-I", os.path.join(here, "landed_phase_ocv.py"), "plan.json", mk(corners=("TT",)), "--tools", "/nonexistent"], capture_output=True, text=True)
    assert r.returncode == 2 and "corner FF" in r.stderr, (r.returncode, r.stderr[-300:])
