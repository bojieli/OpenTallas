"""Check that native leaf mapping validates the complete set before edits."""

import unittest
from unittest.mock import Mock, patch

import clock_native_bind as native


class NativeClockBindings(unittest.TestCase):
    def setUp(self):
        self.block = Mock()
        self.standin = self.block.findBTerm.return_value
        self.net = self.standin.getNet.return_value
        self.net.getName.return_value = "ck_n42"
        self.pin = self.block.findInst.return_value.findITerm.return_value
        self.pin.getIoType.return_value = "INPUT"
        self.pin.getNet.return_value = None
        self.row = {"port": "t_turnE0a__clk", "part": "turnE0a", "tap": "clk"}
        self.boxes = [("M7", (10, 20, 50, 80))]

    def test_tree_reuses_provider_net_and_keeps_die_owned_rows_out(self):
        other = {"port": "t_st_1__clk", "die_owned": True}
        with patch.object(native.tiles, "pin_boxes", return_value=self.boxes):
            result = native.native_leaf_bindings(self.block, [self.row, other])
        self.assertEqual(result, [(self.standin, self.pin, self.net, self.boxes)])
        self.block.findBTerm.assert_called_once_with("t_turnE0a__clk")
        self.pin.connect.assert_not_called()

    def test_duplicate_refuses_before_any_terminal_is_changed(self):
        odb = Mock()
        with patch.object(native.tiles, "pin_boxes", return_value=self.boxes):
            with self.assertRaisesRegex(ValueError, "Duplicate provider"):
                native.bind_native_m7(odb, self.block, [self.row, self.row], 1350)
        self.pin.connect.assert_not_called()
        odb.dbBTerm_destroy.assert_not_called()

    def test_foreign_logical_net_is_not_rebound(self):
        self.pin.getNet.return_value = Mock()
        self.pin.getNet.return_value.getName.return_value = "different_net"
        with self.assertRaisesRegex(ValueError, "Existing foreign binding"):
            native.native_leaf_bindings(self.block, [self.row])
        self.pin.connect.assert_not_called()


if __name__ == "__main__":
    unittest.main()
