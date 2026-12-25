"""R40: only the hub posts HOST-DOWN / HOST-UP; a build host's own book never does."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import host_health as H
class HubOnly(unittest.TestCase):
    def test_is_hub(self):
        old = os.environ.get("OT_HUB_NODE")
        try:
            os.environ["OT_HUB_NODE"] = "some-other-host"
            self.assertFalse(H._is_hub())
            import socket
            os.environ["OT_HUB_NODE"] = socket.gethostname().split(".")[0]
            self.assertTrue(H._is_hub())
        finally:
            os.environ.pop("OT_HUB_NODE", None) if old is None else os.environ.__setitem__("OT_HUB_NODE", old)
if __name__ == "__main__":
    unittest.main()
