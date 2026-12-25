import hashlib, pathlib
H = pathlib.Path(__file__).resolve().parent / 'image_r5f_ld_1204'

def test_sums():
    for line in (H / 'SHA256SUMS').read_text().splitlines():
        s, n = line.split()
        assert hashlib.sha256((H / n).read_bytes()).hexdigest() == s, n

def test_landing_ld_per_group():
    w = [int(x, 16) for x in (H / 'target4.hex').read_text().split()]
    assert len(w) == 192
    for g in range(32):
        ld = (w[6 * g + 3] >> 4) & 0xf
        assert ld == (3 if g in (1, 9, 17, 25) else 2), (g, ld)
