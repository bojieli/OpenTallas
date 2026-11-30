"""module_body's declared-name prefilter returns exactly what the plain search returned (GATE-SPEEDUP 11-30)."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bind_elab as E  # noqa: E402

SRC = """// module ghost
(* keep *) module a (input x); wire w; endmodule
  module b$x(); endmodule
module c_long(); b$x u(); endmodule
(* a, b = "module d" *)
module d2 #(parameter N=1) (); /* module e */ endmodule
macromodule f(); endmodule
"""


def plain(text, name):
    m = re.search(r"^\s*(?:\(\*[^\n]*?\*\)\s*)?module\s+" + re.escape(name) + r"\b(.*?)\bendmodule\b", text, re.S | re.M)
    return m.group(1) if m else ""


def test_prefilter_matches_the_plain_search(tmp_path):
    f = tmp_path / "s.sv"
    f.write_text(SRC)
    text = E._strip(SRC)
    for name in ("a", "b", "b$x", "c", "c_long", "d", "d2", "e", "f", "ghost", "missing", "x"):
        assert E.module_body(f, name) == plain(text, name), name


def test_prefilter_matches_on_the_repository_rtl():
    files = sorted((HERE.parents[1] / "rtl" / "lib").glob("*.sv"))[:60]
    names = set()
    for f in files:
        names |= set(E.MOD_RE.findall(E._strip(f.read_text(errors="replace"))))
    names = sorted(names)[:80]
    for f in files:
        text = E._strip(f.read_text(errors="replace"))
        for n in names:
            assert E.module_body(f, n) == plain(text, n), (f.name, n)
