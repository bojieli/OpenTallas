import pin_gap_scan as S


def dump(tmp_path, rows, name="u-abc123def456.tsv"):
    p = tmp_path / name
    p.write_text("#DBU\t1000\n" + "".join("\t".join(map(str, r)) + "\n" for r in rows))
    return p


def pairs(path):
    return S.scan_rects(S.read_dump(str(path)))


def test_wide_m7_pair_48nm_is_flagged(tmp_path):
    # the coll_ftc shape: 80 nm wide pin above a 32 nm wide pin, gap 48 nm in y; wide rule 72 nm
    p = dump(tmp_path, [("M7", "a", 784056, 500680, 784136, 501112, "SIGNAL", "na"), ("M7", "b", 784080, 501160, 784112, 501728, "SIGNAL", "nb")])
    r = pairs(p)
    assert len(r) == 1 and r[0][1] == 48.0 and r[0][2] == "gap-in-y" and r[0][3] == 72


def test_same_net_power_and_far_pairs_are_not_flagged(tmp_path):
    a, b = (0, 0, 80, 432), (0, 480, 32, 1000)
    assert pairs(dump(tmp_path, [("M7", "a", *a, "SIGNAL", "n"), ("M7", "b", *b, "SIGNAL", "n")])) == []
    assert pairs(dump(tmp_path, [("M7", "a", *a, "POWER", "n1"), ("M7", "b", *b, "SIGNAL", "n2")])) == []
    assert pairs(dump(tmp_path, [("M7", "a", *a, "SIGNAL", "n1"), ("M7", "b", 0, 600, 32, 1000, "SIGNAL", "n2")])) == []


def test_net_comes_from_column_8_not_the_port_name(tmp_path):
    # two ports with different BTerm names but ONE net are not a pair; same BTerm name, different nets are
    a, b = (0, 0, 80, 432), (0, 480, 32, 1000)
    assert pairs(dump(tmp_path, [("M7", "p1", *a, "SIGNAL", "n"), ("M7", "p2", *b, "SIGNAL", "n")])) == []
    assert len(pairs(dump(tmp_path, [("M7", "p", *a, "SIGNAL", "n1"), ("M7", "p", *b, "SIGNAL", "n2")]))) == 1


def test_cli_writes_header_only_for_clean_dump_and_names_unit(tmp_path):
    clean = dump(tmp_path, [("M7", "a", 0, 0, 32, 432, "SIGNAL", "n1")])
    bad = dump(tmp_path, [("M7", "a", 0, 0, 80, 432, "SIGNAL", "n1"), ("M7", "b", 0, 480, 32, 1000, "SIGNAL", "n2")], "v-111111111111.tsv")
    out = tmp_path / "o.tsv"
    S.main(["x", str(out), str(clean), str(bad)])
    lines = out.read_text().splitlines()
    assert lines[0] == S.HEADER.rstrip("\n") and len(lines) == 2 and lines[1].startswith("v\t111111111111\tM7\t48.0")


def test_dump_rows_format_with_fake_block(tmp_path):
    import pin_gap_dump as D

    class L:
        def getName(self): return "M7"

    class Bx:
        def getTechLayer(self): return L()
        def xMin(self): return 1
        def yMin(self): return 2
        def xMax(self): return 3
        def yMax(self): return 4

    class N:
        def getName(self): return "net7"

    class BP:
        def getBoxes(self): return [Bx()]

    class BT:
        def getNet(self): return N()
        def getName(self): return "port7"
        def getBPins(self): return [BP()]
        def getSigType(self): return "SIGNAL"

    class Blk:
        def getBTerms(self): return [BT()]

    rows = D.dump_rows(Blk())
    assert rows == [("M7", "port7", 1, 2, 3, 4, "SIGNAL", "net7")]
    p = tmp_path / "d.tsv"
    D.write_dump(str(p), 1000, rows)
    assert p.read_text() == "#DBU\t1000\nM7\tport7\t1\t2\t3\t4\tSIGNAL\tnet7\n"


def test_exact_minimum_is_clean_and_one_nm_less_is_flagged(tmp_path):
    for gap, n in ((72, 0), (71, 1)):
        p = dump(tmp_path, [("M7", "a", 0, 0, 80, 432, "SIGNAL", "n1"), ("M7", "b", 0, 432 + gap, 32, 1000, "SIGNAL", "n2")], "b%d-111111111111.tsv" % gap)
        assert len(pairs(p)) == n


def test_dbu_scale_converts_to_nm(tmp_path):
    # 2000 dbu per um: the same 48 nm pair written in 0.5 nm units is still 48 nm; read as 1000 dbu/um it would be 96 nm and pass
    p = tmp_path / "s-222222222222.tsv"
    p.write_text("#DBU\t2000\nM7\ta\t0\t0\t160\t864\tSIGNAL\tn1\nM7\tb\t0\t960\t64\t2000\tSIGNAL\tn2\n")
    r = pairs(p)
    assert len(r) == 1 and r[0][1] == 48.0 and r[0][6] == (0.0, 0.0, 80.0, 432.0)


def test_only_layers_of_the_rule_table_are_judged(tmp_path):
    a, b = (0, 0, 80, 432), (0, 480, 32, 1000)
    assert pairs(dump(tmp_path, [("VIA7", "a", *a, "SIGNAL", "n1"), ("VIA7", "b", *b, "SIGNAL", "n2")])) == []
    assert len(pairs(dump(tmp_path, [("M7", "a", *a, "SIGNAL", "n1"), ("M7", "b", *b, "SIGNAL", "n2")]))) == 1


def test_ground_row_skipped_and_other_layer_does_not_pair(tmp_path):
    a, b = (0, 0, 80, 432), (0, 480, 32, 1000)
    assert pairs(dump(tmp_path, [("M7", "a", *a, "GROUND", "g"), ("M7", "b", *b, "SIGNAL", "n2")])) == []
    assert pairs(dump(tmp_path, [("M7", "a", *a, "SIGNAL", "n1"), ("M6", "b", *b, "SIGNAL", "n2")])) == []


def test_order_and_search_window(tmp_path):
    # input out of order; a long rect a spans x past two later rects, the pair with the far one must still be found
    rows = [("M7", "a", 0, 0, 5000, 432, "SIGNAL", "n1"), ("M7", "far", 100000, 0, 100032, 432, "SIGNAL", "nf"),
            ("M7", "b", 4990, 480, 5022, 1000, "SIGNAL", "n2"), ("M7", "mid", 2000, 5000, 2032, 5432, "SIGNAL", "nm")]
    r = pairs(dump(tmp_path, rows))
    assert len(r) == 1 and {r[0][4], r[0][5]} == {"n1", "n2"}
