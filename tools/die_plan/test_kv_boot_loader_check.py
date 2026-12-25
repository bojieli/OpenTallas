import json
import re
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

TREE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(TREE / "tools/die_plan"))
import kv_boot_loader_check as K  # noqa: E402

CTL = "rtl/qwen_sys/static_kv_die_20261017/qkd_kvs_ctl_nc32.sv"
B32 = {0: "32'b" + "0" * 32, 1: "32'b" + "0" * 31 + "1"}


def tree(tmp, loader=(1, 1), disp=(1, 1), types=("kv3_hub_Wi",), listed="/elsewhere/tree/" + CTL):
    """a die source tree with one host wrapper and one dispatcher, and the bind's list of elaborated sources"""
    w = tmp / K.WRAPPER
    w.parent.mkdir(parents=True)
    ports = "" if loader is None else f"#(.AGES({B32[loader[1]]}), .DIECAP({B32[1]}), .MU({B32[loader[0]]}), .NRST({B32[1]})) "
    w.write_text(f"module qkd_hr_core_prompt (input wire ck);\n    qkd_host_program_loader_target {ports}u_program (.ck(ck));\nendmodule\n")
    c = tmp / CTL
    c.parent.mkdir(parents=True)
    d = "" if disp is None else f"    qkd_static_kv_boot_dispatch_mu_nc32 #(.MUT(0), .AGES({disp[1]}), .MU({disp[0]}), .WMUT(0)) u_boot (.ck(ck));\n"
    c.write_text(f"module qkd_kvs_ctl (input wire ck);\n{d}endmodule\n")
    out = tmp / "out"
    out.mkdir()
    (out / "asbuilt_sources.json").write_text(json.dumps({"modules": 1, "lib_files": 1, "lib": [listed], "full": [], "tops": []}))
    return NS(base=str(tmp), plan=dict(partition_types={t: {} for t in types})), out


@pytest.mark.parametrize("v", [(1, 1), (0, 0), (1, 0)])
def test_same_values_pass(tmp_path, v):
    assert K.errors(*tree(tmp_path, v, v)) == []


@pytest.mark.parametrize("loader,names", [((0, 1), ["MU"]), ((1, 0), ["AGES"]), ((0, 0), ["MU", "AGES"]), (None, ["MU", "AGES"])])
def test_a_loader_with_other_image_lengths_stops(tmp_path, loader, names):
    e = K.errors(*tree(tmp_path, loader))
    assert [x.split()[1].rstrip(":") for x in e] == names and all("wouldn't start" in x for x in e)


def test_a_missing_side_stops(tmp_path):
    b, out = tree(tmp_path, disp=None)
    assert len(K.errors(b, out)) == 1 and "no boot dispatcher" in K.errors(b, out)[0]
    (out / "asbuilt_sources.json").unlink()
    assert "no boot dispatcher" in K.errors(b, out)[0]
    (tmp_path / K.WRAPPER).write_text("module qkd_hr_core_prompt ();\nendmodule\n")
    assert "no boot loader" in K.errors(b, out)[0]


def test_a_missing_wrapper_stops(tmp_path):
    b, out = tree(tmp_path)
    (tmp_path / K.WRAPPER).unlink()
    e = K.errors(b, out)
    assert len(e) == 1 and "is missing" in e[0]


def test_the_elaborated_file_counts_not_this_trees_copy(tmp_path):
    other = tmp_path / "elaborated" / CTL
    b, out = tree(tmp_path, (1, 1), (1, 1), listed=str(other))
    other.parent.mkdir(parents=True)
    other.write_text((tmp_path / CTL).read_text().replace(".AGES(1), .MU(1)", ".AGES(0), .MU(0)"))
    assert len(K.errors(b, out)) == 2
    other.unlink()
    assert K.errors(b, out) == []


def test_only_with_the_host_part(tmp_path):
    assert K.errors(*tree(tmp_path, (0, 0), types=("s81_head",))) == []


def test_comments_and_expressions():
    assert K.params("// qkd_host_program_loader_target #(.MU(1)) u_x (\n", K.LOADER) == []
    assert K.params("qkd_host_program_loader_target #(.MU(MU), .AGES(1'b1)) u_x (", K.LOADER) == [{"MU": None, "AGES": 1}]


@pytest.mark.parametrize("w", ["wrappers_s", "wrappers_e"])
def test_the_wrappers_of_this_repo_fit_its_dispatcher(w):
    d = K.params((TREE / CTL).read_text(), K.DISPATCH)
    p = K.params((TREE / K.WRAPPER.replace("wrappers_s", w)).read_text(), K.LOADER)
    assert d == [{"MU": 1, "AGES": 1}] and p == d


def test_every_host_source_passes_the_values_on():
    """no host module may instantiate the loader, or a module that contains it, without handing the two values down"""
    files = [f for f in (TREE / "rtl/qwen_sys").rglob("*.*v") if f.suffix in (".v", ".sv")]
    files.append(TREE / "physical/die_plan/qwen_kvsys/bind/kv45/qkd_host_root_admission_obsx_bo1_c45.sv")
    text = {f: f.read_text(errors="replace") for f in files}
    text = {f: t for f, t in text.items() if "qkd_host_program_loader_target" in t or "qkd_host_ra" in t or "qkd_host_root_admission" in t}
    seen, bad = 0, []
    for f, t in text.items():
        for mod, names in ((K.LOADER, ("MU", "AGES")), (r"qkd_host_(?:rank_services|root)_admission\w*", ("LOADER_MU", "LOADER_AGES"))):
            for m in re.finditer(rf"(?m)^[^\n/]*?(?<![\w.]){mod}\s*(#\s*\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\))?\s*u_\w+\s*\(", t):
                seen += 1
                if not all(f".{n}(" in (m[1] or "") for n in names):
                    bad.append(f"{f.name}: {m[0].strip()[:80]}")
    assert seen >= 15 and bad == []


def test_the_bind_calls_it():
    src = (TREE / "tools/die_plan/bind.py").read_text()
    assert src.count("B.errors.extend(KBL.errors(B, out))") == 1
    assert src.index("    B.regen_params()\n") < src.index("B.errors.extend(KBL.errors(B, out))")
