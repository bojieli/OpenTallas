"""Check site alignment, row orientation, immovable obstacles, and exhaustion."""
import pathlib
import subprocess
import sys
import tempfile

binary = pathlib.Path(sys.argv[1]).absolute()
with tempfile.TemporaryDirectory(dir=pathlib.Path(__file__).parent) as tmp:
    root = pathlib.Path(tmp)
    geometry = root / 'geom'
    seats = root / 'seats'
    geometry.write_text('R 100 100 10 5 20 R0\nR 100 120 10 5 20 MX\n'
                        'F 111 99 129 121\nC 119 100 20 20\nC 119 120 20 20\n'
                        'C 101 100 10 20\nC 101 120 10 20\n')
    subprocess.run([binary, geometry, seats], check=True)
    report = [line.split() for line in seats.read_text().splitlines()]
    assert len(report) == 4
    seen = set()
    for index, x, y, orient in report:
        i, x, y = int(index), int(x), int(y)
        width = 20 if i < 2 else 10
        assert x % 10 == 0 and 100 <= x <= 150 - width
        assert orient == {100: 'R0', 120: 'MX'}[y]
        for site in range(x, x+width, 10):
            assert not 110 <= site < 130
            assert (site, y) not in seen
            seen.add((site, y))
    geometry.write_text('R 100 100 10 1 20 R0\nC 100 100 20 20\n')
    assert subprocess.run([binary, geometry, seats]).returncode == 6
print('PASS split rows, snapped blockage, legal orientation, no overlap, exhausted row')
