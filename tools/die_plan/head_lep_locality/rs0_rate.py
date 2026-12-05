"""Price the common 6 ns laboratory clock with the hl1 interface allocation."""
import re
from pathlib import Path
import sys


def model(text):
    changed = 0
    def replace(line):
        nonlocal changed
        if line.startswith("create_clock "):
            assert "-period 833.0000" in line
            changed += 1
            return line.replace("-period 833.0000", "-period 6000.0000")
        if line.startswith(("set_input_delay ", "set_output_delay ")) and "-max" in line:
            # A 20% IO allocation is 1200 ps; the 200 ps tap offset is absolute.
            # Preserve the partition-specific tap-window shift on input max.
            pattern = r"^(set_(?:input|output)_delay (?:-max )?)(-?\d+\.\d+)"
            def allocate(match):
                original = float(match[2])
                if original not in {166.6, -33.4, -35.1}:
                    raise ValueError(f"Unexpected hl1 max IO budget {original}")
                return f"{match[1]}{original + 0.2 * (6000 - 833):.4f}"
            updated, count = re.subn(pattern, allocate, line)
            assert count == 1
            return updated
        return line
    updated = "".join(replace(line) for line in text.splitlines(keepends=True))
    assert changed in (2, 6)
    # Both forms of set_max_delay (generator SDC and serialized OpenSTA SDC).
    updated = re.sub(r"(set_max_delay -ignore_clock_latency )416\.5000", r"\g<1>3000.0000", updated)
    updated = re.sub(r"(-to \[get_clocks \{(?:clk|fclk_in_\w+)\}\] )416\.5000", r"\g<1>3000.0000", updated)
    return updated


if __name__ == "__main__":
    print(model(Path(sys.argv[1]).read_text()), end="")
