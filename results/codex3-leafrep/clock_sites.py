import argparse
import hashlib
import json
import re
from pathlib import Path


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def clock_sites(kit):
    canonical_path = kit / "plan_pins.json"
    io_path = kit / "io.tcl"
    sdc_path = kit / "constraint.sdc"
    pattern = r"(?:clk(?:_[tc]\d+)?|fclk_in_\S+)"
    canonical = {
        row["name"]: (row["layer"], row["x"], row["y"])
        for row in json.loads(canonical_path.read_text())["pins"]
        if re.fullmatch(pattern, row["name"])
    }
    emitted = {
        name: (layer, float(x), float(y))
        for name, layer, x, y in re.findall(
            r"place_pin -pin_name (\S+) -layer (\S+) -location \{([^ ]+) ([^}]+)\}",
            io_path.read_text(),
        )
        if name in canonical
    }
    sdc = sdc_path.read_text()
    window_names = set()
    for line in sdc.splitlines():
        if re.match(r"set_clock_latency .* -early ", line):
            match = re.search(r"\[get_ports \{([^}]+)\}\]", line)
            if match:
                window_names.update(match[1].split())
    moved, unchanged = [], []
    for name in sorted(canonical.keys() & emitted.keys()):
        before, after = canonical[name], emitted[name]
        if before[0] != after[0] or any(abs(a - b) > 0.001 for a, b in zip(before[1:], after[1:])):
            moved.append(dict(port=name, frozen=before, emitted=after, early_window_row=name in window_names))
        else:
            unchanged.append(name)
    return dict(
        kit=str(kit),
        frozen_clock_ports=len(canonical),
        emitted_frozen_clock_ports=len(emitted),
        missing_clock_ports=sorted(canonical.keys() - emitted.keys()),
        unchanged_clock_ports=len(unchanged),
        moved=moved,
        early_window_port_count=len(window_names),
        input_sha256={p.name: digest(p) for p in (canonical_path, io_path, sdc_path)},
    )


def main():
    parser = argparse.ArgumentParser(description="Compare generated clock pin sites with the kit freeze.")
    parser.add_argument("kit", type=Path)
    args = parser.parse_args()
    print(json.dumps(clock_sites(args.kit.resolve(strict=True)), indent=2))


if __name__ == "__main__":
    main()
