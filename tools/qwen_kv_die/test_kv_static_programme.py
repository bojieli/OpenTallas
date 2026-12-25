"""Golden checks of the KV static programme compiler against the existing bench-fed programmes and calendars."""
import json
import re
import sys
import unittest
from pathlib import Path

import os  # noqa: E402
# these profiles are the die before the boot-loaded hub: no bound hub, all hub_C boot values 0 (both have to be said, see hub_boot_terms)
os.environ.setdefault('OT_KV_HUB_UNBOUND', '1')
os.environ.setdefault('OT_KV_HUB_BOOT_VALUES', 'none')
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kv_static_programme as C
import kv_static_ages as A_  # noqa: E402

ROOT = C.ROOT


class ResultFaceDelay(unittest.TestCase):
    def test_bound_result_follows_the_boot_word(self):
        ages = json.loads((ROOT / C.AGES).read_text())
        self.assertEqual(C.profile('die', ages)['f_dly'], 1)
        # Post-bind contract with 7 pvfin start stages, 46 result relays
        # and one face landing. F_DLY = 1 + 7 + 46 + 1.
        ages['schedule'] = dict(attn=dict(F_DLY=55))
        pr = C.profile('die', ages)
        self.assertEqual(pr['f_dly'], 55)
        cal = C.attention_calendar(128, pr, service_end=1901)
        self.assertEqual(cal['R'] + cal['PV_START'] + 48 + 55, 1901)

    def test_boot_ages_and_schedule_must_agree(self):
        for table in (dict(attn=dict(F_DLY=55)), dict(ages=dict(attn=dict(F_DLY=55)))):
            self.assertEqual(C.result_face_delay(dict(boot_ages=table)), 55)
            self.assertEqual(C.result_face_delay(dict(boot_ages=table, schedule=dict(attn=dict(F_DLY=55)))), 55)
            with self.assertRaisesRegex(ValueError, 'inconsistent.*F_DLY'):
                C.result_face_delay(dict(boot_ages=table, schedule=dict(attn=dict(F_DLY=54))))

    def test_null_table_is_not_a_legacy_profile(self):
        self.assertEqual(C.result_face_delay({}), 1)
        for key in ('schedule', 'boot_ages'):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, 'F_DLY'):
                C.result_face_delay({key: None})

    def test_invalid_field_does_not_default_to_one(self):
        for value in (0, -1, 128, None, False, True, 1.5, '55'):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, 'F_DLY'):
                C.result_face_delay(dict(schedule=dict(attn=dict(F_DLY=value))))
        with self.assertRaisesRegex(ValueError, 'F_DLY'):
            C.result_face_delay(dict(schedule=dict(attn={})))


class Programme(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.comp = C.compile_all(C.profile('component'))
        cls.die = C.compile_all(C.profile('die', json.loads((ROOT / C.AGES).read_text())))

    def test_component_layer_image_is_the_committed_image(self):
        svh = (ROOT / 'rtl/qwen_sys/static_kv_20261014/layer_programme_image.svh').read_text()
        roots = int(re.search(r"LP_ROOTS = \d+'h([0-9a-f]+);", svh).group(1), 16)
        words = self.comp['layer']['words']
        self.assertEqual(roots, sum(w << (32 * i) for i, w in enumerate(words[:324])))
        self.assertEqual(int(re.search(r"LP_DIGEST = 64'h([0-9a-f]+);", svh).group(1), 16), words[324])
        self.assertEqual(int(re.search(r"LP_EPOCH = 16'd(\d+);", svh).group(1)), words[325])

    def test_attention_calendar_matches_the_native_endpoint_compiler(self):
        pr = C.profile('component')
        for T in (1, 2, 77, 128, 129, 1000, 2048, 4097, 6144, 8191, 8192):
            c = C.attention_calendar(T, pr)
            self.assertEqual(c, C.AC.calendar(T, pv='w16', head_g3s2=True))
            ep = C.CNE.compile_programme(1, 2, T - 1, 0, 2)
            self.assertEqual(C.AC.hexcal(c), ep['calendar_hex'])

    def test_pair_end_floor_law(self):
        # KV-FLOOR1 10-20: the component profile has no floor; the die profile follows OT_KV_PVFIN_FLOOR (default off);
        # with pv_floor the pair law is P1 = P0 (ctl_tbf), every other calendar field identical
        self.assertFalse(C.profile('component').get('pv_floor', False))
        pr = C.profile('die', json.loads((ROOT / C.AGES).read_text()))
        self.assertIs(pr['pv_floor'], C.PV_FLOOR)
        for T in (1, 129, 300, 4097, 8192):
            a, b = C.attention_calendar(T, dict(pr, pv_floor=False)), C.attention_calendar(T, dict(pr, pv_floor=True))
            self.assertEqual(b['P1'], a['P0'])
            self.assertEqual({k: v for k, v in b.items() if k != 'P1'}, {k: v for k, v in a.items() if k != 'P1'})

    def test_astk_zb_add_moves_z_by_zb_minus_dz(self):
        # DIE-KV-97 11-09: ZB_ADD 83 (bound ASTK chain) moves Z / HUB_Z / HUB_RECIP / HUB_PUB by 83 - dZ; LMAX, EXP and the
        # pair outputs stay; 0 = the calendar unchanged; a negative value is refused
        pr = C.profile('die', json.loads((ROOT / C.AGES).read_text()))
        self.assertEqual(pr['astk_zb_add'], 0)
        dz = pr['astk_law']['dZ'] if pr.get('astk_law') else 0
        for T in (1, 1000, 2048, 3000, 5000, 6144, 7000, 8192):
            a, b = C.attention_calendar(T, pr), C.attention_calendar(T, dict(pr, astk_zb_add=83))
            self.assertEqual(C.attention_calendar(T, dict(pr, astk_zb_add=0)), a)
            for f in ('Z', 'HUB_Z', 'HUB_RECIP', 'HUB_PUB'):
                self.assertEqual(b[f] - a[f], 83 - dz, (T, f))
            for f in ('LMAX', 'EXP', 'HUB_LMAX', 'P0', 'P1'):
                self.assertEqual(b[f], a[f], (T, f))
            self.assertGreaterEqual(b['PV_START'], a['PV_START'])
        with self.assertRaises(ValueError):
            C.attention_calendar(8192, dict(pr, astk_zb_add=-1))

    def test_dw_hub_publishes_two_edges_later_and_boot_terms(self):
        """KV-HG 12-25: HUB_PUB = HUB_RECIP + 75 with the dw hub (73 faults every service), EXP_ADD and PV_LAG move what they name"""
        old = dict(d_qk=0, d_rl=0, pv_floor=True)
        for T in (1, 128, 129, 2048, 5000, 7936, 8192):
            a = C.attention_calendar(T, old)
            b = C.attention_calendar(T, dict(old, fr_ofs=0, exp_add=0, pv_lag=0))
            self.assertEqual((a['HUB_PUB'] - a['HUB_RECIP'], b['HUB_PUB'] - b['HUB_RECIP']), (73, 75))
            self.assertGreaterEqual(b['PV_START'] + b['R'], b['HUB_PUB'] + C.HUB_EXPORT_AFTER_PUB)
            self.assertEqual({f: b[f] - a[f] for f in ('LMAX', 'EXP', 'Z', 'HUB_Z', 'HUB_RECIP')}, dict(LMAX=0, EXP=0, Z=0, HUB_Z=0, HUB_RECIP=0))
            c = C.attention_calendar(T, dict(old, fr_ofs=0, exp_add=70, pv_lag=0))
            self.assertEqual([c[f] - b[f] for f in ('LMAX', 'EXP', 'Z', 'HUB_Z', 'HUB_RECIP', 'HUB_PUB')], [0, 70, 70, 70, 70, 70])
            d = C.attention_calendar(T, dict(old, fr_ofs=0, pv_lag=149, exp_add=0))
            self.assertEqual((d['P0'] - b['P0'], d['P1'] - b['P1'], d['EXP'], d['HUB_PUB']), (149, 149, b['EXP'], b['HUB_PUB']))
        for bad in (dict(exp_add=-1), dict(pv_lag=1.5), dict(exp_add=True)):
            with self.assertRaises(ValueError):
                C.attention_calendar(100, dict(old, **bad))
        for miss in (dict(exp_add=0), dict(pv_lag=0), dict(exp_add=None, pv_lag=0)):   # a bound hub without one of its boot values stops
            with self.assertRaisesRegex(ValueError, 'missing'):
                C.attention_calendar(100, dict(old, fr_ofs=0, **miss))
        with self.assertRaisesRegex(ValueError, 'hub binding is missing'):
            C.attention_calendar(100, dict(old, kind='die', fr_ofs=None))
        keep = C.HUB_DW_PUB_ADD
        try:
            C.HUB_DW_PUB_ADD = 1              # red control: one edge short must stop the compiler
            with self.assertRaises(ValueError):
                C.attention_calendar(100, dict(old, fr_ofs=0, exp_add=0, pv_lag=0))
        finally:
            C.HUB_DW_PUB_ADD = keep

    def test_attention_words_follow_the_link_slot(self):
        for r in (self.comp, self.die):
            a = r['attention']
            self.assertEqual(a['compiled_end'], a['compiled_tx_first'] + 34)
            self.assertGreater(a['compiled_tx_first'], a['compiled_rx_cmd'] + 34)
            for T, s in a['samples'].items():
                self.assertEqual(C.AC.service_cycles(s['fields']), a['service_end'], T)
            # the minimal endpoint service of the longest context fits inside the link's RESULT slot
            ep = C.CNE.compile_programme(1, 2, 8191, 0, a['compiled_rx_cmd'])
            if r is self.comp:
                self.assertLessEqual(ep['compiled_tx_first'], a['compiled_tx_first'])

    def test_calendar_pacing_is_the_kv_calendar_prefix(self):
        from tools.qwen_static_kv import landing_cal_golden as G
        from tools.qwen_static_schedule import kv_calendar as K
        ks, vs = K.k_streams(8192, G.P), K.pv16_v_streams(8192)
        for name, g in self.comp['groups'].items():
            pc = g['pcs'][0]
            kp = K.pc_schedule(ks[pc], G.P, 0)['put']
            vp = K.pc_schedule_paced(vs[pc], G.P, K._layer_pc_paced(vs[pc], G.P)[0])['put']
            self.assertEqual((g['K']['P0'], g['K']['GAP']), G.pacing([x - kp[0] for x in kp]))
            self.assertEqual((g['V']['P0'], g['V']['GAP']), G.pacing([x - vp[0] for x in vp]))
        self.assertEqual({(g['V']['P0'], g['V']['GAP']) for g in self.comp['groups'].values()}, {(160, 5)})
        # die: the JEDEC-bench RD bursts (K 8 / 2, V 8 / 3) set the put law; law_check proved it at every checked T
        self.assertEqual({(g['K']['P0'], g['K']['GAP'], g['V']['P0'], g['V']['GAP']) for g in self.die['groups'].values()},
                         {(8, 2, 8, 3)})
        self.assertFalse(C.law_check(C.profile('die', json.loads((ROOT / C.AGES).read_text())), C.pc_plans(self.die['profile'])[0],
                                     Ts=[1, 77, 1000, 4097, 8192])[2])

    def test_boot_bundle_matches_the_dispatcher(self):
        rtl = (ROOT / 'rtl/qwen_sys/static_kv_20261014/qkd_static_kv_boot_dispatch.sv').read_text()
        body = re.search(r'case\(t\)(.*?)endcase', rtl, re.S).group(1)
        want = {}
        for keys, n in re.findall(r'([\d,]+):word_count=(\d+);', body):
            for k in keys.split(','):
                want[int(k)] = int(n)
        # KVJ-G2b: the DIECFG / LINKCFG / ESCFG targets (conditional word counts in the dispatcher)
        want.update({10: 32 + 43 + 2, 11: 66, 12: 1024, 13: 8})
        import program_target_frames as PTF
        self.assertEqual({t: PTF.TARGET_WORDS[t] for t in range(10, 14)}, {t: want[t] for t in range(10, 14)})
        for r in (self.comp, self.die):
            b = r['bundle']
            self.assertEqual(b['target_order'], list(range(1, 10)) + [11, 12, 13, 0])
            for im in b['images'][:-1]:
                self.assertEqual(im['program_words'], want[im['target']])
            self.assertEqual(int(b['images'][-1]['digest'], 16), r['layer']['digest'])

    def test_link_cfg_target_is_the_kv_sequencer_init_image(self):
        # KVJ-SMALL 10-17: target 11 (dispatcher LINKCFG=1) = the qkd_d2d_cal_seq init stream from d2d_cal_image.svh
        import re
        svh = (ROOT / C.LINK_IMAGE).read_text()          # KV-LINKCFG-MU: the BOUND image (_mu under OT_KV_MU=1)
        val = lambda n: int(re.search(rf"{n} = \d+'h([0-9a-f]+);", svh).group(1), 16)
        tx, rx = val('D2D_CAL_K_TX_IMG'), val('D2D_CAL_K_RX_IMG')
        want = [w for i in range(32) for w in ((tx >> 32 * i) & 0xffffffff, (rx >> 32 * i) & 0xffffffff)]
        want += [val('D2D_CAL_K_TX_SEG2'), val('D2D_CAL_K_RX_SEG2')]
        for r in (self.comp, self.die):
            self.assertEqual(r['link_cfg']['target'], 11)
            self.assertEqual(r['link_cfg']['program'], want)

    def test_es_cfg_targets_are_the_kvjc3_boot_words(self):
        # KVJ-SMALL b2 10-17: targets 12 / 13 (dispatcher ESCFG=1) replay kvjc3_pc_chain.boot_words on the shared bus
        import kvjc3_pc_chain as C3
        bw = C3.boot_words(C3.emb_calendar(C.ES_CFG_CTRL_LAT, [0, 0, 0, 0]))
        for r in (self.comp, self.die):
            e = r['es_cfg']
            self.assertEqual(e['targets'], [12, 13])
            self.assertEqual((len(e['pc']), len(e['beat'])), (1024, 8))
            got = [(a & 0xff, d) for a, d in enumerate(e['pc'])] + [(a, d) for a, d in enumerate(e['beat'])]
            want = sorted(w for w in bw if w[1] >> 62 == 0) == sorted(got[:1024])
            self.assertTrue(want)
            self.assertEqual(got[1024:1024 + 2], [w for w in bw if w[1] >> 62 == 1])
            self.assertTrue(all(d == 1 << 62 for d in e['beat'][2:]))     # unused segments: len 0 = never a slot

    def test_writer_and_ownership_follow_their_boot_checks(self):
        for r in (self.comp, self.die):
            w = r['writer']['words']
            self.assertEqual(len(w), 181)
            self.assertEqual(w[-1], C.FOOTER_WRITER)
            for s in range(36):
                t0, t1, t2, t3, stop = w[5 * s:5 * s + 5]
                self.assertTrue(t0 >= 4 and t0 < t1 < t2 < t3 and stop > t3 and stop - t3 >= 3)
            o = r['ownership']['words']
            self.assertTrue(3 <= o[0] < o[1] < o[2] and o[3] == C.OWN_SEAL)

    def test_controller_images_hold_the_kv_calendar_reads(self):
        for r in (self.comp, self.die):
            for pc, c in r['controller'].items():
                self.assertLessEqual(c['runs'], 16)
                self.assertEqual(len(c['words']), 32)
            self.assertEqual({len(v) for v in r['controller_targets'].values()}, {1024})

    def test_die_roots_carry_the_die_ages(self):
        a, b = self.comp['layer']['rows'][1]['roots'], self.die['layer']['rows'][1]['roots']
        self.assertEqual(b['attention_run'], a['attention_run'] - 3 - 3)      # programme start relays 3 + lprg -> attention 3
        self.assertLess(b['kgo'], a['kgo'])
        self.assertEqual(b['ctrl_go'], b['kgo'])

    def test_token_period_is_padded_and_every_launch_is_legal(self):
        ph = self.die['phase']
        self.assertEqual(ph['token_period_core'] % 768, 0)
        # ROOT-QLINE 10-18: production calendar (die stages + LAYERBENCH compiled token path) = unpadded 249,389 -> 249,600;
        # QLB-C4 10-18: SC_TX 2 (dv2f14bq) -> attn_kv X 5 -> 7 on L1..L35 + L0 -215 (was -217): +72 -> 249,461 -> 249,600
        self.assertEqual(ph['token_period_core'], 249600)
        # HKV-DIE 10-19: current pair (compute dv2f14bq SC_TX 2: L1 X 5 -> 7, +2 edges x 36 layers; KV landed codec) =
        # unpadded 249,461 (was 249,389) -> still 249,600
        self.assertEqual(ph['token_period_core'] - self.die['link']['token_period_unpadded'], 139)
        self.assertEqual((ph['token_phases'], ph['launches'], ph['outside_window'], ph['hold_conflicts']), (1, 108, [], []))
        # the unpadded period visits all 768 phases: no compiled launch holds at every one of them
        self.assertEqual(ph['unpadded_counterfactual']['token_phases'], 768)
        self.assertEqual(len(ph['unpadded_counterfactual']['outside_window']), 108)
        al = ph['alignment']
        self.assertLessEqual(al['v_early_used'], al['v_ring_room_core'])
        rows = self.die['layer']['rows']
        for r in rows:
            self.assertEqual(r['roots']['ctrl_go'], r['roots']['kgo'])
        self.assertEqual(self.die['leads']['vgo_minus_kgo'], rows[1]['roots']['vgo'] - rows[1]['roots']['kgo'] + al['stage_advance'][1] - al['stage_advance'][1])

    def test_ectla_qk_issue_age_and_attention_control(self):
        pt = C.priced_template(self.die['profile'])
        self.assertEqual((pt['ectla'], pt['QK_ISSUE_AGE'], pt['unpriced_left']), (32, A_.K_RT_BUDGET + 11, []))
        ctl = self.die['attention']['control']
        self.assertGreaterEqual(ctl['cal_gen']['first_issue_token_cycle'] - ctl['cal_gen']['go_token_cycle'], C.CAL_GEN_LAT)
        self.assertGreater(ctl['service_root']['pv_start_min'], 0)

    def test_operations_bind_actual_ports(self):
        ops = C.operations(self.die)
        self.assertEqual(C.check_ports(ops), len(ops))
        self.assertEqual(len({o['id'] for o in ops}), len(ops))


if __name__ == '__main__':
    unittest.main()
