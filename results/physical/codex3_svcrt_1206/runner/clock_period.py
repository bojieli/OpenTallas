"""Read the primary literal clock as emitted by OpenSTA in the saved SDC."""
import re

def core_clock_period(sdc):
    commands = sdc.read_text().replace("\\\n", " ").splitlines()
    periods = set()
    for command in commands:
        if not re.match(r"^\s*create_clock\s", command):
            continue
        if re.search(r"(?:^|\s)-name\s+(?:clk|\{clk\}|\"clk\")(?=\s|$)", command):
            value = re.search(r"(?:^|\s)-period\s+(\d+(?:\.\d*)?)(?=\s|$)", command)
            if value:
                periods.add(float(value.group(1)))
    return periods.pop() if len(periods) == 1 else None
