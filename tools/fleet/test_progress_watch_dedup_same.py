"""R37-1210: the same PROGRESS-WATCH alert (numbers aside) is not reposted every hour."""
import os, sys, unittest
from datetime import datetime, timedelta
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import progress_watch as PW
class SameAlert(unittest.TestCase):
    def test_same_text_waits_12h_changed_text_posts(self):
        now = datetime(2026, 12, 10, 12, 0)
        f = {"die": "qwen_kvsys", "cls": "NO-PROGRESS", "text": "0 launch for 1984 min (last 15:14)"}
        seen = {("qwen_kvsys", "NO-PROGRESS"): now - timedelta(hours=2)}
        texts = {("qwen_kvsys", "NO-PROGRESS"): PW.re.sub(r"\d+", "#", "0 launch for 1900 min (last 15:14)")}
        self.assertEqual(PW.dedup([f], seen, now, texts), [])
        g = dict(f, text="0 launch for 1984 min (last 15:14) and a new thing")
        self.assertEqual(PW.dedup([g], seen, now, texts), [g])
        seen2 = {("qwen_kvsys", "NO-PROGRESS"): now - timedelta(hours=13)}
        self.assertEqual(PW.dedup([f], seen2, now, texts), [f])
if __name__ == "__main__":
    unittest.main()
