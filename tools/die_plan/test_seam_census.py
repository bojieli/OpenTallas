import seam_census as S

P = dict(partitions={"a": dict(type="ta", origin_um=[0, 0], orient="R0"), "b": dict(type="tb", origin_um=[110, 0], orient="R0")},
         partition_types=dict(ta=dict(outline_um=[100, 400]), tb=dict(outline_um=[100, 400])),
         ports=[dict(id="L0_0", window_um=[50, 150])])


def test_gap_and_die_clock_damage_across_an_east_west_seam():
    taps = [dict(part="a", port="t_a__c0", xy=[90, 100]), dict(part="b", port="t_b__c0", xy=[120, 100]),
            dict(part="b", port="t_b__far", xy=[200, 390])]
    arr = dict(TT={"t_a__c0": (500.0, 480.0), "t_b__c0": (530.0, 520.0), "t_b__far": (900.0, 900.0)})
    rows = [dict(id="L0_0", width_bits=8, source=dict(part="a"), sink=dict(part="b")),
            dict(id="L1_0", width_bits=4, source=dict(part="a"), sink=dict(part="b"))]
    e, = S.census(P, taps, arr, rows, near=60.0)
    assert e["gap_um"] == 10 and e["dst_taps"]["n"] == 1
    assert e["TT"]["setup_damage_ps"] == -20.0 and e["TT"]["hold_damage_ps"] == 50.0
    sta = dict(count_aligned=dict(TT=dict(rows=[dict(port="L0_0", margin_lo_ps=5.0, margin_hi_ps=9.0, lag_ok=False)])))
    e, = S.census(P, taps, arr, rows, near=60.0, sta=sta)
    assert e["count_aligned"]["TT"] == dict(margin_lo_ps=5.0, margin_hi_ps=9.0, lag_ok=False)
    nowin, = S.census(dict(P, ports=[]), taps, arr, rows, near=60.0)
    assert nowin["window_source"] == "outline overlap" and nowin["window_um"] == [0, 400]
