"""kit_lib_check.py: a kit passes only with the library files its die plan names; the one named exception (ot_s81sl_capc5r, 26 Dec 2026) stays narrow.

The real library files are not in the repository, so the script is copied with the named shas replaced by those of small stand-in files."""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).with_name("kit_lib_check.py")
CORE, TYPE = "ot_s81sl_capc5r", "dsdv_slice_c1x_C__t6"
CORNERS = ("tt", "ff", "ss")


def sha(b):
    return hashlib.sha256(b).hexdigest()


OLD = {c: f"plan {c}\n".encode() for c in CORNERS}
NEW = {c: f"corrected {c}\n".encode() for c in CORNERS}
OTHER = {c: f"other core {c}\n".encode() for c in CORNERS}


@pytest.fixture
def run(tmp_path):
    text = SCRIPT.read_text()
    for kind, files in (("old", OLD), ("new", NEW)):
        block = re.search(r'"%s": \{.*?\}' % kind, text, re.S)[0]
        fresh = block
        for c in CORNERS:
            fresh, n = re.subn(r'("%s": ")[0-9a-f]{64}' % c, lambda m: m[1] + sha(files[c]), fresh)
            assert n == 1
        text = text.replace(block, fresh)
    script = tmp_path / "check.py"
    script.write_text(text)

    def go(capc5r, other=OTHER, type_=TYPE, ss=None, plan_tt=OLD["tt"]):
        kit = tmp_path / "kit"
        (kit / "macros").mkdir(parents=True, exist_ok=True)
        libs = {f"{CORE}_tt": capc5r[0], f"{CORE}_ff": capc5r[1], "ot_other_tt": other["tt"], "ot_other_ff": other["ff"]}
        if ss is not None:
            libs[f"{CORE}_ss"] = ss
        for name, data in libs.items():
            (kit / "macros" / f"{name}.lib").write_bytes(data)
        (kit / "config.mk").write_text("export ADDITIONAL_LIBS = " + " ".join(f"/work/macros/{n}.lib" for n in libs) + "\n")
        table = tmp_path / "libs.tsv"
        table.write_text("# plan x\ntype\tmodule\ttt_sha256\tff_sha256\ttt_path\n"
                         f"{type_}\t{CORE}\t{sha(plan_tt)}\t{sha(OLD['ff'])}\ta\n"
                         f"{type_}\tot_other\t{sha(OTHER['tt'])}\t{sha(OTHER['ff'])}\tb\n")
        r = subprocess.run([sys.executable, "-I", str(script), str(kit), "--type", type_, "--libs", str(table)], capture_output=True, text=True)
        return r.returncode, r.stdout

    return go


def test_plan_set_passes_without_the_exception(run):
    code, out = run((OLD["tt"], OLD["ff"]))
    assert code == 0 and "EXC" not in out


def test_corrected_set_passes_and_is_logged_with_full_shas(run):
    code, out = run((NEW["tt"], NEW["ff"]))
    assert code == 0 and "by the named exception" in out
    assert all(sha(NEW[c]) in out for c in ("tt", "ff"))


@pytest.mark.parametrize("ss,want", [(OLD["ss"], 0), (NEW["ss"], 0), (b"unknown\n", 1)])
def test_ss_library(run, ss, want):
    assert run((NEW["tt"], NEW["ff"]), ss=ss)[0] == want


@pytest.mark.parametrize("pair", [(NEW["tt"], OLD["ff"]), (OLD["tt"], NEW["ff"]), (NEW["ff"], NEW["tt"]), (NEW["tt"] + b"x", NEW["ff"])])
def test_mixed_exchanged_or_edited_files_stop(run, pair):
    assert run(pair)[0] == 1


def test_corrected_ss_alone_stops(run):
    assert run((OLD["tt"], OLD["ff"]), ss=NEW["ss"])[0] == 1


def test_another_changed_library_still_stops(run):
    assert run((NEW["tt"], NEW["ff"]), other={"tt": b"changed\n", "ff": OTHER["ff"]})[0] == 1


def test_corrected_file_under_another_core_stops(run):
    assert run((NEW["tt"], NEW["ff"]), other={"tt": NEW["tt"], "ff": OTHER["ff"]})[0] == 1


def test_type_outside_the_list_stops(run):
    assert run((OLD["tt"], OLD["ff"]), type_="dsdv_slice_c1x_C__t2")[0] == 0
    assert run((NEW["tt"], NEW["ff"]), type_="dsdv_slice_c1x_C__t2")[0] == 1


def test_exception_ends_when_the_plan_names_another_library(run):
    assert run((NEW["tt"], NEW["ff"]), plan_tt=b"full library\n")[0] == 1


def test_types_and_shas_are_the_ones_ordered():
    text = SCRIPT.read_text()
    ns = {}
    exec(text[text.index("EXC = {"):text.index("def die(m)")], ns)
    exc = ns["EXC"]
    assert exc["core"] == CORE and len(exc["types"]) == 16
    assert {c: s[:12] for c, s in exc["new"].items()} == {"tt": "9d8f4cfb031b", "ff": "834d29f626fe", "ss": "b1b6841187f7"}


# --- the file the line really names, and everything that cannot be resolved (review of 26 Dec) ---
A, MEM = "ot_a", "ot_sram_x"
T_A, F_A, T_M, F_M = b"a tt\n", b"a ff\n", b"m tt\n", b"m ff\n"
CELL = "$(PLATFORM_DIR)/lib/NLDM/asap7sc7p5t_AO_RVT_TT_nldm_211120.lib.gz /work/nomcap/asap7sc7p5t_SEQ_RVT_TT_nldm_220123.lib.gz"
GOOD = "export TC_LIB_FILES = $(TC_NLDM_LIB_FILES) /work/macros/ot_a_tt.lib\nexport BC_LIB_FILES = /work/macros/ot_a_ff.lib\n"


@pytest.fixture
def kit(tmp_path):
    def go(config=GOOD, files=None, more=None, want_plan=""):
        k = tmp_path / "k"
        for name, data in {"macros/ot_a_tt.lib": T_A, "macros/ot_a_ff.lib": F_A, **(files or {})}.items():
            (k / name).parent.mkdir(parents=True, exist_ok=True)
            (k / name).write_bytes(data)
        (k / "config.mk").write_text(config + (more or ""))
        table = tmp_path / "t.tsv"
        table.write_text(f"# plan y\ntype\tmodule\ttt\tff\tp\nT\t{A}\t{sha(T_A)}\t{sha(F_A)}\tx\n*memory*\t{MEM}\t{sha(T_M)}\t{sha(F_M)}\ty\n{want_plan}")
        r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(k), "--type", "T", "--libs", str(table)], capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    return go


def test_usual_kit_passes_and_names_what_it_did_not_check(kit):
    code, out = kit(f"export TC_NLDM_LIB_FILES = {CELL}\n" + GOOD)
    assert code == 0 and "not checked: 2 ASAP7 cell library file(s)" in out


BAD = {
    "wrong file in another folder": (GOOD.replace("macros/ot_a_tt", "other/ot_a_tt"), {"other/ot_a_tt.lib": b"wrong\n"}),
    "right and wrong file on one line": (GOOD.replace("/work/macros/ot_a_tt.lib", "/work/macros/ot_a_tt.lib /work/other/ot_a_tt.lib"), {"other/ot_a_tt.lib": b"wrong\n"}),
    "named folder does not hold the file": (GOOD.replace("macros/ot_a_tt", "other/ot_a_tt"), {}),
    "core library on an NLDM line": (GOOD + "export TC_NLDM_LIB_FILES = /work/macros/ot_b_tt.lib\n", {"macros/ot_b_tt.lib": b"b\n"}),
    "core library in the nomcap folder": (GOOD + "export ADDITIONAL_LIBS = /work/nomcap/ot_a_tt.lib\n", {"nomcap/ot_a_tt.lib": b"wrong\n"}),
    "variable with another name": (GOOD + "TT_LIBS = /work/other/ot_a_tt.lib\n", {"other/ot_a_tt.lib": b"wrong\n"}),
    "included file": (GOOD + "include /work/more.mk\n", {"more.mk": b"X = /work/other/ot_a_tt.lib\n", "other/ot_a_tt.lib": b"wrong\n"}),
    "included file is missing": (GOOD + "include /work/more.mk\n", {}),
    "include by an unknown variable": (GOOD + "include $(ELSEWHERE)/more.mk\n", {}),
    "path by an unknown variable": (GOOD + "export ADDITIONAL_LIBS = $(ELSEWHERE)/ot_a_tt.lib\n", {}),
    "path by a variable of the kit": ("M = /work/other\n" + GOOD + "export ADDITIONAL_LIBS = $(M)/ot_a_tt.lib\n", {"other/ot_a_tt.lib": b"wrong\n"}),
    "wildcard": (GOOD + "export ADDITIONAL_LIBS = $(wildcard /work/macros/*.lib)\n", {}),
    "unknown core": (GOOD + "export ADDITIONAL_LIBS = /work/macros/ot_b_tt.lib\n", {"macros/ot_b_tt.lib": b"b\n"}),
    "library named by the plan is missing": (GOOD.split("\n")[0] + "\n", {}),
    "right library only in a variable that is no library line": (GOOD.replace("BC_LIB_FILES", "NOTHING"), {}),
    "memory tt file under the ff name": (GOOD + "export ADDITIONAL_LIBS = /work/macros/ot_sram_x_ff.lib\n", {"macros/ot_sram_x_ff.lib": T_M}),
}


@pytest.mark.parametrize("case", BAD)
def test_wrong_or_unresolved_libraries_stop(kit, case):
    code, out = kit(*BAD[case])
    assert code == 1 and "STOP" in out and "PASS" not in out


def test_kit_env_beside_config_is_read_too(kit):
    assert kit(files={"kit.env": b"export ADDITIONAL_LIBS=/work/other/ot_a_tt.lib\n", "other/ot_a_tt.lib": b"wrong\n"})[0] == 1


def test_right_cases_beside_the_wrong_ones_pass(kit):
    code, out = kit("M = /work/macros\n" + GOOD.replace("/work/macros/ot_a_ff", "$(M)/ot_a_ff") + "include /work/more.mk\n-include /work/none.mk\n# TT_LIBS = /work/x_tt.lib\n",
                    {"more.mk": b"export ADDITIONAL_LIBS = /work/macros/ot_sram_x_tt.lib\n", "macros/ot_sram_x_tt.lib": T_M, "extra.tcl": b"read_liberty /x/y.lib\n"})
    assert code == 0 and "not checked: optional include" in out and "not checked: script extra.tcl" in out
