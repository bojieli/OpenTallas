"""svc_stage_count: a stage group that lost a stage, or registers that synthesis folded, must fail (no yosys needed)."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import svc_stage_count as S  # noqa: E402


def rtlil(names, kregs, top="t"):
    o = [f"module \\{top}\n"] + [f"  wire width {w} \\{n}\n" for n, w in names]
    for i, (n, w) in enumerate(names):
        o += [f"  cell $dff $f{i}\n", f"    connect \\Q \\{n}\n", "  end\n"]
    for k in kregs:
        o += [f"  cell \\ot_hdc_v41x_kreg$x \\{k}\n", "  end\n"]
    return "".join(o) + "end\n"


def full(srxa=44272, drop=()):
    W, n, k = dict(S.SET), [], []
    a = [(srxa >> (4 * t)) & 15 or 16 for t in range(4)]
    n += [(f"u.u_eng.g_srx.g_st[{j}].g_n[0].g_r.d", 8) for j in range(1, max(a) + 1)]
    n += [(f"u.u_eng.g_srx.g_lt.g_st[{j}].g_n[0].g_r.w", 8) for j in range(1, max(a) + 1)]
    n += [(f"u.u_eng.g_v1.g_xsc[{t}].g_s[{j}].y", 4) for t in range(4) for j in range(1, 12 + 16 - a[t] + 1)]
    n += [(f"u.u_eng.g_pvx.g_k[{t}].g_s[{j}].y", 4) for t in range(4) for j in range(1, 14)] + [("u.u_eng.g_pvx.v", 13)]
    n += [("u.g_selx.v", 15), ("u.g_pbx.v", 15), ("u.u_tgt.g_rdx.xv", 10)]
    n += [(f"u.g_selx.u_d.g_reg.r[{j}]", 512) for j in range(15)] + [(f"u.g_pbx.u_d.g_reg.r[{j}]", 256) for j in range(15)]
    n += [(f"u.u_tgt.g_rdx.u_d.g_reg.r[{j}]", 256) for j in range(10)]
    n += [(f"u.g_mwx.g_s[{j}].v", 5) for j in range(1, 14)]
    n += [(f"u.g_eix.g_a[{j}].c", 5) for j in range(1, 10)] + [(f"u.g_eix.g_b[{j}].v", 4) for j in range(1, 16)]
    for x, w, d in (("lv", 4, 16), ("ld", 1024, 16), ("od", 256, 16), ("ov", 1, 16), ("fv", 8, 16), ("mv", 6, 14)):
        n.append((f"u.u_smh.u_{x}.g_line.line", w * d))
    n += [(f"u.g_wtx.g_s[{j}].g_r.d", 9) for j in range(2, 13)] + [(f"u.g_lsx.g_s[{j}].d", 9) for j in range(1, 16)]
    n += [(f"u.g_setap[{j}].d", 9) for j in range(18)] + [(f"u.g_ptap[{j}].d", 9) for j in range(14)]
    k += ["u.g_wtx.g_s[1].g_k.u_d"]
    k += [f"u.g_mwx.g_s[{j}].u_{c}" for j in range(1, 14) for c in "qprs"] + [f"u.g_eix.g_a[{j}].g_n[{t}].u_rc" for j in range(1, 10) for t in range(4)]
    k += [f"u.g_lsx.g_h[{h}].g_s[{j}].u_{c}" for h in range(8) for j in range(1, 16) for c in "vt"]
    k += [f"u.u_smh.g_skc[{j}].u_r" for j in range(1, 17)]
    k += [f"u.u_smh.{g}[{j}].u_{c}{s}" for g, m in (("g_kl", 8), ("g_kp", 4)) for j in range(m) for c in "vd" for s in "12"]
    k += [f"u.u_eng.g_srx.g_st[{j}].g_n[0].g_r.g_k.u_c" for j in range(1, max(a) + 1)]
    for t in range(4):
        k += [f"u.u_eng.g_trep[{t}].g_on.g_sx.{p}[{j}].{c}" for j in range(1, a[t] + 1) for p, c in (("g_kv.g_l", "u_lv"), ("g_kv.g_i", "u_iv"), ("g_s", "u_c"))]
    return [x for x in n if x[0] not in drop], [x for x in k if x not in drop]


class T(unittest.TestCase):
    def run_(self, flat, merged, *opt):
        flat = (flat[0] + [("u.dup", 2)], flat[1])                 # an unrelated duplicate that the merge removes
        with tempfile.TemporaryDirectory() as d:
            for n, x in (("f", flat), ("m", merged)):
                Path(d, n).write_text(rtlil(*x))
            r = subprocess.run([sys.executable, S.__file__, "--flat", d + "/f", "--merged", d + "/m", "--top", "t", "--srxa", "44272", "--slice", "even", *opt],
                               capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    def test_set_passes(self):
        rc, o = self.run_(full(), full())
        self.assertEqual(rc, 0, o)

    def test_one_stage_short_fails_in_every_group(self):
        for x in ("u.u_eng.g_v1.g_xsc[2].g_s[3].y", "u.g_wtx.g_s[1].g_k.u_d", "u.g_lsx.g_h[7].g_s[15].u_v", "u.g_selx.u_d.g_reg.r[4]",
                  "u.u_smh.g_kp[3].u_d2", "u.u_eng.g_trep[3].g_on.g_sx.g_kv.g_i[1].u_iv", "u.g_ptap[13].d", "u.g_eix.g_b[15].v"):
            rc, o = self.run_(full(drop=(x,)), full(drop=(x,)))
            self.assertEqual(rc, 1, x + "\n" + o)

    def test_trunk_ends_at_the_deepest_tap(self):
        for x in (0x458A, 0x4444):
            f = full(srxa=x)
            rc, o = self.run_(f, f, "--srxa", hex(x))
            self.assertEqual(rc, 0, o)
            self.assertEqual(self.run_(f, f)[0], 1)                        # judged with another type's SRXA
            self.assertEqual(self.netlist_(f, "--srxa", hex(x))[0], 0)

    def test_last_delay_stage_is_named_q(self):
        n, k = full()
        n = [("u.g_selx.u_d.q", w) if x == "u.g_selx.u_d.g_reg.r[14]" else (x, w) for x, w in n]
        rc, o = self.netlist_((n, k))
        self.assertEqual(rc, 0, o)

    def test_missing_or_unexpected_seam_wrapper_fails(self):
        n, k = full()
        odd = (n + [("u.u_att.u_a.pres", 4)], k)
        self.assertEqual(self.run_(odd, odd, "--slice", "odd")[0], 0)
        self.assertEqual(self.run_(odd, odd)[0], 1)                          # even slice with the wrapper
        self.assertEqual(self.run_(full(), full(), "--slice", "odd")[0], 1)   # odd slice without it
        self.assertEqual(self.netlist_(full(), "--slice", "odd")[0], 1)

    def test_other_set_value_fails(self):
        self.assertEqual(self.run_(full(), full(), "--set", "LSX=14")[0], 1)

    def test_folded_register_fails(self):
        rc, o = self.run_(full(), full(drop=("u.g_lsx.g_s[2].d",)))
        self.assertEqual(rc, 1, o)
        self.assertIn("MERGED 9 bits u.g_lsx.g_s[*].d", o)

    def netlist_(self, names, *opt):
        """the register names as they stand in a kit's 1_synth_odb.v"""
        n, k = names
        L = []
        for x, w in n:
            c = "u_bound.g_u_rsv_06_u_" + S.canon(x).replace("u_u_eng_", "u_att_u_eng_driver_", 1)     # the bind puts driver_ in front of the register's scope
            L += [f" DFFHQNx1_ASAP7_75t_R \\{c}_q[{b}]$_DFF_P_  (.CLK(clk),\n" for b in range(w)]
        L += [f" DFFASRHQNx1_ASAP7_75t_R \\u_bound.u_u_rsv_06_{S.canon(x)}/q[0]$_DFF_PN0_  (.CLK(clk),\n" for x in k]
        with tempfile.TemporaryDirectory() as d:
            Path(d, "n.v").write_text("".join(L))
            r = subprocess.run([sys.executable, S.__file__, "--netlist", d + "/n.v", "--srxa", "0xACF0", "--slice", "even", *opt], capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    def test_netlist(self):
        rc, o = self.netlist_(full())
        self.assertEqual(rc, 0, o)
        self.assertNotIn("not in this netlist", o)
        for x in ("u.u_eng.g_v1.g_xsc[2].g_s[3].y", "u.g_wtx.g_s[1].g_k.u_d", "u.g_lsx.g_h[7].g_s[15].u_v", "u.g_selx.u_d.g_reg.r[4]",
                  "u.u_eng.g_trep[3].g_on.g_sx.g_kv.g_i[1].u_iv", "u.g_ptap[13].d"):
            rc, o = self.netlist_(full(drop=(x,)))
            self.assertEqual(rc, 1, x + "\n" + o)
        self.assertEqual(self.netlist_(([("u.x", 3)], []))[0], 1)

    def test_absent_group_fails_unless_partial(self):
        n, k = full()
        half = ([(x, w) for x, w in n if "g_lsx" not in x], k)
        rc, o = self.netlist_(half)
        self.assertEqual(rc, 1, o)
        self.assertIn("LSX", [x.split()[1] for x in o.splitlines() if x.startswith("BAD")])
        self.assertEqual(self.netlist_(half, "--partial")[0], 0)
        self.assertEqual(self.netlist_(([("u.x", 3)], []), "--partial")[0], 1)                # nothing at all is never a pass

    def test_folded_bits_of_a_tap_dependent_group_fail(self):
        with tempfile.TemporaryDirectory() as d:
            key = next(g + "|" + p for g, p, _ in S.RULES if g == "XSX")
            n, k = full()
            w = next(w for x, w in n if "g_xsc[" in x)
            Path(d, "b.json").write_text(json.dumps({key: {"per_stage": w}}))
            for srxa in ("0xACF0", "0x458A"):
                f = full(srxa=int(srxa, 0))
                self.assertEqual(self.netlist_(f, "--bits", d + "/b.json", "--srxa", srxa)[0], 0)
                thin = ([(x, w - 1 if "g_xsc[1]" in x else w) for x, w in f[0]], f[1])          # one register folded per stage, the stage still there
                self.assertEqual(self.netlist_(thin, "--bits", d + "/b.json", "--srxa", srxa)[0], 1)


if __name__ == "__main__":
    unittest.main()
