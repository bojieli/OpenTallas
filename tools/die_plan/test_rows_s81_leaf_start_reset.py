import unittest

from rows_s81_leaf_start_reset import CONSUMER, LEAF, preserve_start_reset


class StartResetTest(unittest.TestCase):
    def test_restores_only_the_affected_consumer(self):
        shared = {"name": "fstart_1", "consumers": [CONSUMER, "other"]}
        keeper = {"name": "other_copy", "consumers": ["elsewhere"]}
        clock = {"landing_local_resets": [shared, keeper], "taps": ["clk_t2"]}
        plan = {"partition_types": {LEAF: {"clock": clock}, "other": {"clock": {}}}}
        preserve_start_reset(plan)
        self.assertEqual(clock["landing_local_resets"], [
            {"name": "fstart_1", "consumers": ["other"]}, keeper,
        ])
        self.assertEqual(clock["taps"], ["clk_t2"])
        self.assertEqual(plan["partition_types"]["other"], {"clock": {}})

    def test_drops_empty_copy_list(self):
        clock = {"landing_local_resets": [{"name": "fstart_1", "consumers": [CONSUMER]}]}
        plan = {"partition_types": {LEAF: {"clock": clock}}}
        preserve_start_reset(plan)
        self.assertNotIn("landing_local_resets", clock)

    def test_unexpected_consumer_fails_closed(self):
        row = {"name": "fstart_1", "consumers": ["different"]}
        plan = {"partition_types": {LEAF: {"clock": {"landing_local_resets": [row]}}}}
        with self.assertRaisesRegex(ValueError, CONSUMER):
            preserve_start_reset(plan)
        self.assertEqual(row["consumers"], ["different"])


if __name__ == "__main__":
    unittest.main()

