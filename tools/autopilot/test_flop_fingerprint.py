import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flop_fingerprint as F


def test_counts_sequential_cells_and_tolerance():
    v = "  DFFHQNx1_ASAP7_75t_R u1 (.D(a));\n  NAND2xp5_ASAP7_75t_R u2 (.A(a));\n  DLLx1_ASAP7_75t_R u3 (.D(a));\n"
    assert F.count(v) == 2
    assert F.matches(36826, 36826) and F.matches(36900, 36826) and not F.matches(48052, 36826)
