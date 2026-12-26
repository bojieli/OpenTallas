"""face_guard.collapse_clock_buffers looks at a net's load list once, not once per unloaded cell on it (KVLEAF 2026-12-25).

ot_s81sl_kv_leaf__t2 has 527,609 unloaded cells on a net with 580,740 loads: the former walk meant 309e9 pin tests (days).
The former walk is kept here as the reference; two deliberately wrong versions must be told apart from it.
"""
import importlib.util
import json
import random
import sys
import time
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parent / "face_guard.py"
FACT_CLK = "facts(rin)[0] or (clock"
FACT_OTHERS = "(any(c != ci for c in cells) or clock_rooted(rin)) and all(c == ci for c in foreign)"
OLD_OTHERS = ("(any(l[0] != ci for l in loads[rin]) or clock_rooted(rin)) and "
              "all(clk_load(*l) or l[0] in cand or l[0] in term for l in loads[rin] if l[0] != ci)")


def load(name, *edits):
    text = SRC.read_text()
    for a, b in edits:
        assert text.count(a) == 1, (text.count(a), a)
        text = text.replace(a, b)
    sys.path.insert(0, str(SRC.parent))
    spec = importlib.util.spec_from_loader(name, loader=None)
    mod = importlib.util.module_from_spec(spec)
    mod.__file__ = str(SRC)
    exec(compile(text, name, "exec"), mod.__dict__)
    return mod


def old_tokens(mod, text):
    import re
    text = re.sub(r"/\*.*?\*/", " ", text, flags=re.S)
    text = re.sub(r"\(\*.*?\*\)", " ", text, flags=re.S)
    text = re.sub(r"//[^\n]*", " ", text)
    pos, out = 0, []
    while pos < len(text):
        m = mod._TOK.match(text, pos)
        if not m or m.end() == pos:
            break
        pos = m.end()
        esc, ident, const, num, ch = m.groups()
        if esc:
            out.append(("id", esc[1:]))
        elif ident:
            out.append(("id", ident))
        elif const:
            out.append(("const", const))
        elif num:
            out.append(("num", num))
        elif ch and not ch.isspace():
            out.append(("p", ch))
    return out


def netlist(rng):
    width = rng.randint(3, 14)
    o = ["module t (clk, clk_t1, a, b, q, co);", "input clk, clk_t1;", "input [2:0] a;", "input b;", "output [2:0] q;",
         "output co;", f"wire [{width - 1}:0] n;", "(* keep *) wire \\u/x[3] ; /* c */ // d"]
    src = [f"n[{i}]" for i in range(width)] + ["clk", "clk", "clk_t1", "a[0]", "a[1]", "b", "1'h0", "\\u/x[3] "]
    dst = [f"n[{i}]" for i in range(width)] + ["q[0]", "q[1]", "q[2]", "co", "\\u/x[3] "]
    clocky = rng.random()
    for k in range(rng.randint(4, 40)):
        t = rng.random()
        a = rng.choice(src if rng.random() > clocky else ["clk", "n[0]", "n[1]", "n[2]"])
        y = rng.choice(dst)
        out = rng.choice([f", .Y({y})"] * 3 + [", .Y()", "", f", .Y(z{k})", f", .Y(z{k})"])
        s, d = rng.choice(src), rng.choice(dst)
        o.append(f"  BUFx2_ASAP7_75t_R u{k} (.A({a}){out});" if t < .45 else
                 f"  INVx1_ASAP7_75t_R u{k} (.A({a}){out});" if t < .6 else
                 f"  DFFHQNx1_ASAP7_75t_R u{k} (.CLK({a}), .D({s}), .QN({d}));" if t < .85 else
                 f"  ICGx1_ASAP7_75t_R u{k} (.CLK({a}), .ENA({s}), .SE(1'h0), .GCLK({d}));" if t < .92 else
                 f"  DLLx1_ASAP7_75t_R u{k} (.CLK({a}), .D({s}), .Q({d}));" if t < .96 else
                 f"  NAND2xp5_ASAP7_75t_R u{k} (.A({a}), .B({s}), .Y({d}));")
    return "\n".join(o + ["endmodule\n  "])


def result(mod, text):
    mods = mod.parse(text)
    flat = mod.Flat(mods, "t")
    flat.top_port_bits = [b for p in mods["t"].ports for b in mod._bits_of(mods["t"], p)]
    gone = mod.collapse_clock_buffers(flat, {flat.find("co")})
    roots = {k: flat.find(k) for k in sorted(flat.par)}
    try:
        res = json.dumps(mod.guard(text, "t", exports=[("co", "clk")]), sort_keys=True, default=str)
    except Exception as exc:  # noqa: BLE001 - an error must be the same error
        res = repr(exc)
    return gone, roots, res


OLD = (FACT_CLK, "any(clk_load(*l) for l in loads[rin]) or (clock"), (FACT_OTHERS, OLD_OTHERS)


def test_same_result_as_the_full_walk_and_wrong_versions_are_caught():
    new, old = load("fg_new"), load("fg_old", *OLD)
    wrong = [load("fg_w1", ("all(c == ci for c in foreign)", "not foreign")),
             load("fg_w2", ("any(c != ci for c in cells) or", "bool(cells) or"))]
    caught, collapsed = [0, 0], 0
    for seed in range(600):
        text = netlist(random.Random(seed))
        want = result(old, text)
        collapsed += bool(want[0])
        assert new._tokens(text) == old_tokens(new, text), seed
        assert result(new, text) == want, seed
        for k, mod in enumerate(wrong):
            caught[k] += result(mod, text) != want
    assert collapsed > 400 and min(caught) > 20, (collapsed, caught)


@pytest.mark.parametrize("n", [20000])
def test_many_unloaded_cells_on_one_net_stay_linear(n):
    text = "\n".join(["module t (clk, a, q);", "input clk;", "input a;", "output q;",
                      "DFFHQNx1_ASAP7_75t_R f (.CLK(clk), .D(a), .QN(q));"]
                     + [f"INVx1_ASAP7_75t_R u{k} (.A(a), .Y(z{k}));" for k in range(n)] + ["endmodule"])
    t = time.process_time()
    load("fg_new").guard(text, "t")
    assert time.process_time() - t < 20        # the full walk needs n * n = 4e8 pin tests here
