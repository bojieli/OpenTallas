"""CORE-CONST-CHECK tests (issue #129): the guard text is the real qkd_ectl3_kiss_st_cols.sv of the KV view (CORE_QK 37 / CORE_RL 26 /
CORE_HXK 15).  Bad-first: a bound instance at 91/80 is named; 37/26 passes.   python3 -m pytest tools/die_plan/test_core_const_check.py"""
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import core_const_check as C  # noqa: E402

GUARD = """`default_nettype none
module qkd_ectl3_kiss_st_cols #(parameter integer HXK = 13, parameter integer MUT = 0,
    parameter integer QK_ISSUE_AGE = 37, parameter integer RESPONSE_LAT = 26) (input wire ck);
    // the values the hardened views were built at
    localparam integer CORE_QK = 37;
    localparam integer CORE_RL = 26;
    localparam integer CORE_HXK = 15;
    generate
        if (HXK != CORE_HXK || MUT != 0 || QK_ISSUE_AGE != CORE_QK || RESPONSE_LAT != CORE_RL) begin : g_param_mismatch
            qkd_ectl3_kiss_st_cols__columns_built_for_other_params u_param_mismatch ();
        end
    endgenerate
endmodule
"""
BOUND = "module top;\n    qkd_ectl3_kiss_st_cols #(.HXK(15), .MUT(0), .QK_ISSUE_AGE(%d), .RESPONSE_LAT(%d)) u_ectl (\n    .ck(ck));\nendmodule\n"


def _tree(tmp, guard=GUARD):
    d = Path(tmp) / "physical" / "die_plan" / "qwen_kvsys" / "cores" / "harden" / "ectlk_q"
    d.mkdir(parents=True)
    (d / "qkd_ectl3_kiss_st_cols.sv").write_text(guard)
    C._cache.clear()
    return tmp


def test_guards_resolve_core_constants_and_literals():
    assert C.guards(GUARD) == {"HXK": 15, "MUT": 0, "QK_ISSUE_AGE": 37, "RESPONSE_LAT": 26}
    assert C.guards("module m; endmodule") == {}


def test_bound_91_80_is_named_before_gen_lint():
    with tempfile.TemporaryDirectory() as d:
        out = C.check_bound_text(_tree(d), BOUND % (91, 80))
        assert len(out) == 2, out
        assert any("u_ectl" in m and "QK_ISSUE_AGE bound 91" in m and "is 37" in m for m in out)
        assert any("RESPONSE_LAT bound 80" in m and "is 26" in m for m in out)


def test_bound_37_26_passes():
    with tempfile.TemporaryDirectory() as d:
        assert C.check_bound_text(_tree(d), BOUND % (37, 26)) == []


def test_unguarded_module_and_unbound_parameter_are_ignored():
    with tempfile.TemporaryDirectory() as d:
        _tree(d, guard="module qkd_ectl3_kiss_st_cols #(parameter integer QK_ISSUE_AGE = 37); endmodule\n")
        assert C.check_bound_text(d, BOUND % (91, 80)) == []
    with tempfile.TemporaryDirectory() as d:
        _tree(d)
        txt = "    qkd_ectl3_kiss_st_cols #(.HXK(15), .MUT(0)) u_ectl (\n"
        assert C.check_bound_text(d, txt) == []          # parameters left at the module defaults (37/26): nothing to compare


def test_bind_emit_is_wired_to_the_check():
    """the check only protects a bind when the emit of each type calls it and turns a finding into a blocking error"""
    src = (HERE / "bind.py").read_text()
    i = src.index("import core_const_check")
    seg = src[i - 200:i + 400]
    assert 'if os.environ.get("OT_CORE_CONST_CHECK", "1") != "0"' in seg and "check_for_bind(self.base" in seg
    assert 'self.errors.append(f"CORE_CONST_MISMATCH' in seg


def test_cli_exit_code(tmp_path):
    import subprocess
    _tree(tmp_path)
    f = tmp_path / "b.sv"
    f.write_text(BOUND % (91, 80))
    r = subprocess.run([sys.executable, str(HERE / "core_const_check.py"), str(tmp_path), str(f)], capture_output=True, text=True)
    assert r.returncode == 1 and "QK_ISSUE_AGE" in r.stdout
    f.write_text(BOUND % (37, 26))
    r = subprocess.run([sys.executable, str(HERE / "core_const_check.py"), str(tmp_path), str(f)], capture_output=True, text=True)
    assert r.returncode == 0 and "PASS" in r.stdout


# ---- 12-17 follow-up: loud refusals instead of silent passes, constants from the tree actually bound --------------------------------
MULTI = ("module top;\n    qkd_ectl3_kiss_st_cols #(\n        .HXK(15),\n        .MUT(0),\n        .QK_ISSUE_AGE(91),\n"
         "        .RESPONSE_LAT(80)\n    ) u_ectl (\n    .ck(ck));\nendmodule\n")


def test_multiline_parameter_list_is_read():
    with tempfile.TemporaryDirectory() as d:
        out = C.check_bound_text(_tree(d), MULTI)
        assert len(out) == 2 and any("QK_ISSUE_AGE bound 91" in m for m in out), out


def test_missing_physical_dir_is_a_loud_finding_not_a_pass():
    with tempfile.TemporaryDirectory() as d:
        C._cache.clear()
        out = C.check_bound_text(d, BOUND % (91, 80))
        assert len(out) == 1 and "could not run" in out[0] and "physical" in out[0], out


def test_same_module_name_in_two_files_with_different_guards_is_refused():
    with tempfile.TemporaryDirectory() as d:
        _tree(d)
        other = Path(d) / "physical" / "die_plan" / "qwen_kvsys" / "cores" / "harden" / "old"
        other.mkdir(parents=True)
        (other / "qkd_ectl3_kiss_st_cols.sv").write_text(GUARD.replace("CORE_QK = 37", "CORE_QK = 34"))
        C._cache.clear()
        out = C.check_bound_text(d, BOUND % (37, 26))
        assert any("several files whose guards disagree on QK_ISSUE_AGE" in m for m in out), out


def test_same_module_name_in_two_identical_copies_is_fine():
    with tempfile.TemporaryDirectory() as d:
        _tree(d)
        other = Path(d) / "physical" / "copy"
        other.mkdir(parents=True)
        (other / "qkd_ectl3_kiss_st_cols.sv").write_text(GUARD)
        C._cache.clear()
        assert C.check_bound_text(d, BOUND % (37, 26)) == []


def test_non_literal_bound_parameter_is_refused_not_skipped():
    with tempfile.TemporaryDirectory() as d:
        txt = "    qkd_ectl3_kiss_st_cols #(.HXK(15), .MUT(0), .QK_ISSUE_AGE(QK), .RESPONSE_LAT(26)) u_ectl (\n"
        out = C.check_bound_text(_tree(d), txt)
        assert len(out) == 1 and "not an integer literal" in out[0], out


def test_unclosed_parameter_list_is_refused():
    with tempfile.TemporaryDirectory() as d:
        out = C.check_bound_text(_tree(d), "    qkd_ectl3_kiss_st_cols #(.HXK(15), .MUT(0)\n")
        assert len(out) == 1 and "does not close" in out[0], out


def test_constants_come_from_the_tree_that_is_bound_not_the_repo_head():
    # view tree CORE_HXK 15 vs main's 19: the same bound .HXK(15) passes against the first and is refused against the second, naming the file
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
        _tree(a)
        _tree(b, guard=GUARD.replace("CORE_HXK = 15", "CORE_HXK = 19"))
        C._cache.clear()
        assert C.check_bound_text(a, BOUND % (37, 26)) == []
        out = C.check_bound_text(b, BOUND % (37, 26))
        assert len(out) == 1 and "HXK bound 15" in out[0] and "is 19" in out[0] and b in out[0], out


# ---- review round 2: bare fixture trees, instance forms ---------------------------------------------------------------------------
def test_bind_entry_skips_a_bare_tree_with_a_note_and_checks_a_real_tree_in_full():
    with tempfile.TemporaryDirectory() as bare:
        C._cache.clear()
        found, note = C.check_for_bind(bare, BOUND % (91, 80))
        assert found == [] and "skipped" in note and "bare tree" in note
    with tempfile.TemporaryDirectory() as d:
        found, note = C.check_for_bind(_tree(d), BOUND % (91, 80))
        assert note is None and len(found) == 2


def test_instance_forms_no_space_after_module_same_line_escaped_and_arrayed():
    forms = [
        "    qkd_ectl3_kiss_st_cols#(.HXK(15), .MUT(0), .QK_ISSUE_AGE(91), .RESPONSE_LAT(26)) u_ectl (\n",
        "  wire a; qkd_ectl3_kiss_st_cols #(.HXK(15), .MUT(0), .QK_ISSUE_AGE(91), .RESPONSE_LAT(26)) u_ectl (\n",
        "    qkd_ectl3_kiss_st_cols\n      #(.HXK(15), .MUT(0), .QK_ISSUE_AGE(91), .RESPONSE_LAT(26)) u_ectl (\n",
        "    qkd_ectl3_kiss_st_cols #(.HXK(15), .MUT(0), .QK_ISSUE_AGE(91), .RESPONSE_LAT(26)) \\u_ectl[3] (\n",
        "    qkd_ectl3_kiss_st_cols #(.HXK(15), .MUT(0), .QK_ISSUE_AGE(91), .RESPONSE_LAT(26)) u_ectl [3:0] (\n",
    ]
    for txt in forms:
        with tempfile.TemporaryDirectory() as d:
            out = C.check_bound_text(_tree(d), txt)
            assert len(out) == 1 and "QK_ISSUE_AGE bound 91" in out[0], (txt, out)


def test_a_module_declaration_header_is_not_an_instance():
    with tempfile.TemporaryDirectory() as d:
        decl = "module qkd_ectl3_kiss_st_cols #(parameter integer QK_ISSUE_AGE = 91) (input wire ck);\nendmodule\n"
        assert C.check_bound_text(_tree(d), decl) == []
