import die_reserve as R


def test_die_cells_are_mapped_into_the_master_frame():
    blocks = [("m", (1000, 2000, 11000, 12000), "R0", 10000, 10000), ("m", (20000, 2000, 30000, 12000), "MX", 10000, 10000)]
    cells = [(1100, 2100, 1200, 2370), (20100, 2100, 20200, 2370), (50000, 0, 50100, 270)]
    got = R.under_cells(blocks, cells)["m"]
    assert sorted(got) == [(100, 100, 200, 370), (100, 9630, 200, 9900)]
