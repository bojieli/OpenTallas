"""KV-PC-LDPR 12-25: PC cores that follow the running context (rtl_rf5): generator, landing group, marks of the PC programme."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

R = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(R), str(R / 'tools'), str(R / 'tools/qwen_kv_die'), str(R / 'tools/qwen_static_kv')]
import test_kv_pcc_rf4 as T4  # noqa: E402
from tools.qwen_static_schedule import kv_calendar as KC  # noqa: E402
from tools.qwen_kv_die import static_kv_calendar as SKC  # noqa: E402

GEN = R / 'physical/die_plan/qwen_kvsys/cores/harden/rf_kv5_context.py'
RF5 = R / 'results/kv_host_regen_1/rtl_rf5'
CORES = ('qkd_kvs_pcc', 'qkd_kvs_pcc_h_head_p', 'qkd_kvs_pcf', 'qkd_kvs_pcf_h_head_p')
RF4 = dict(OT_KV_PCC_RF4='1', OT_KV_CONTROLLER_CORE='1', OT_KV_CTRL_LEAD='335')
CTX = dict(RF4, OT_KV_PCC_CTX='1')
SOURCED = dict(KC.SOURCED)
K, V = [i + i // 8 * 2 for i in range(256)], [i + i // 8 * 6 for i in range(256)]



def programme(**env):
    KC.SOURCED = dict(SOURCED)      # the compiler rescales these when it is loaded; a second load must start from the source
    return T4.programme(**env)


class Core(unittest.TestCase):
    def test_generated(self):
        """the committed cores are the generator's output; tops (ports) unchanged"""
        with tempfile.TemporaryDirectory() as td:
            subprocess.run([sys.executable, str(GEN), td], check=True)
            for c in CORES:
                a, b = Path(td, c), RF5 / c
                self.assertEqual(sorted(p.name for p in a.iterdir()), sorted(p.name for p in b.iterdir()))
                for p in a.iterdir():
                    self.assertEqual(p.read_bytes(), (b / p.name).read_bytes(), p.name)
                src = R / 'results/kv_host_regen_1' / ('rtl_rf4' if '_pcc' in c else 'rtl_rf3') / c / f'{c}.sv'
                self.assertEqual(src.read_bytes(), (b / f'{c}.sv').read_bytes())

    def test_core_json(self):
        for c in CORES:
            files = json.loads((RF5 / c / f'{c}_core.json').read_text())['files']
            own = [f for f in files if f.startswith('results/')]
            self.assertTrue(own)
            self.assertEqual([f for f in own if Path(f).parent != Path(f'results/kv_host_regen_1/rtl_rf5/{c}') or not (R / f).is_file()], [])
            names = {Path(f).name for f in files}
            self.assertNotIn('qkd_controller_hbm_calendar.sv', names)
            self.assertEqual('qkd_controller_context_calendar.sv' in names, '_pcc' in c)
            self.assertEqual('qkd_kv_context_shape.sv' in names, '_pcc' in c)

    def test_group_of_pc(self):
        """the core's own table pc[4:2] -> landing group is the die's"""
        for c in CORES[:2]:
            s = (RF5 / c / 'qkd_static_kv_pc_path_nc.sv').read_text()
            line = re.search(r'wire \[2:0\] ctx_group = (.*?);', s)[1]
            got = {int(p): int(g) for p, g in re.findall(r"pc\[4:2\] == 3'd(\d) \? 3'd(\d)", line)}
            got[7] = int(re.search(r": 3'd(\d)$", line)[1])
            self.assertEqual(got, {SKC.physical_pc(0, g, 0) // 4: g for g in range(8)})


class Group(unittest.TestCase):
    TILE = R / 'rtl/qwen_sys/static_kv_die_20261017/qkd_kvs_tiles_hroot_ff_k_hl_mu_ba_n32_pj_nc32_ldx.sv'

    def test_boot_register(self):
        """the group's boot register is qkd_static_kv_boot_cdc plus the context on the idle data lines, nothing else"""
        mod = lambda f, n: re.search(rf'module {n} #\(.*?endmodule', f.read_text(), re.S)[0]
        a = mod(R / 'rtl/qwen_sys/static_kv_20261014/qkd_static_kv_boot_cdc.sv', 'qkd_static_kv_boot_cdc')
        b = mod(self.TILE, 'qkd_static_kv_boot_cdc_ctx')
        extra = [x for x in b.splitlines() if x not in a.splitlines()]
        self.assertEqual(extra, ['module qkd_static_kv_boot_cdc_ctx #(parameter integer HAS_SEAL=0,MUT=0)(', ' input wire[13:0]ctx_h,',
                                 '   if(applied_hbm)sink_data[13:0]<=ctx_h;'])
        self.assertEqual(len(b.splitlines()), len(a.splitlines()) + 2)

    def test_every_core_bus(self):
        s = self.TILE.read_text()
        self.assertEqual(sorted(re.findall(r'qkd_static_kv_boot_cdc_ctx #\([^;]*?u_bcdc([0-3]) \(\.ctx_h\(w_phase__ctx_t_h\[13:0\]\)', s)), list('00112233'))


class Programme(unittest.TestCase):
    def both(self, k_edge=483, v_edge=1684, stack=0, g=1):
        a, b = programme(**RF4), programme(**CTX)
        return a.pc_programme(K, V, k_edge, v_edge)[0]['words'], b.pc_programme(K, V, k_edge, v_edge, (stack, g))[0]['words']

    def test_marks(self):
        old, new = self.both()
        mark = {0: 1 << 86 | 1 << 88, 2: 1 << 86, 3: 2 << 86 | 1 << 88, 5: 2 << 86}
        for i, (a, b) in enumerate(zip(old, new)):
            if not a:
                self.assertEqual(b, 0)
                continue
            self.assertEqual(b >> 16, a >> 16 | mark.get(i, 0) >> 16, i)
            if i:                                       # same pin edge: the rf5 calendar uses its go two edges later
                self.assertEqual((b & 0xffff) + 2, a & 0xffff, i)
        self.assertEqual((new[0] & 0xffff) + 4, 12)     # first command: fixed edge after ctrl_go, whatever the group's shift

    def test_refusals(self):
        P = programme(**CTX)
        with self.assertRaisesRegex(ValueError, 'lead too small'):
            P.pc_programme(K, V, 60, 1684, (0, 1))
        with self.assertRaisesRegex(ValueError, 'one run of 256 rows'):
            P.pc_programme(K[:-8] + [x + 5 for x in K[-8:]], V, 483, 1684, (0, 1))
        with self.assertRaisesRegex(ValueError, 'needs OT_KV_PCC_RF4'):
            programme(OT_KV_PCC_CTX='1', OT_KV_CONTROLLER_CORE='1')

    def test_context_pause(self):
        """order B: the pause where the K pass changes its bank half is 4 edges on one bank group at 833 ps"""
        import controller_calendar_image as CCI
        for T, k0 in ((4353, 72), (4361, 80), (4500, 80)):
            r = CCI.Run(100, count=256, burst=8, gap=0, mask=1, context_mode=1)
            z = CCI.compile_image([r], context=(T, 0, 1), pin_edges=4, spacing=4)
            e = sorted(z['events'])
            n0 = sum(1 for t in range(T) if t >> 7 & 3 == 0 and t & 7 == 1 and not t & 64)
            self.assertGreaterEqual(e[n0] - e[n0 - 1], 1 if n0 % 4 == 0 else 5 - n0 % 4)


if __name__ == '__main__':
    unittest.main()
