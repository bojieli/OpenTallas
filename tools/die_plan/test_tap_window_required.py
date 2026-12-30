"""tap_window_required.py: a kit window below the die need must turn the check red."""
import tap_window_required as T

# three taps in one block; clk_t1 launches into clk_t2 (capture 120 ps later: hold), clk_t3 is captured from clk_t1
ARR = {"clk": (100.0, 200.0, 1000.0), "clk_t1": (10.0, 20.0, 1000.0), "clk_t2": (30.0, 20.0, 1120.0),
       "clk_t3": (50.0, 20.0, 940.0)}


def files(tmp_path, w1=150, w2=10, w3=80, shift=0.0):
    a = tmp_path / "arr.tsv"
    a.write_text("# calc\nblock\ttap\tx_die\ty_die\tTT_rise_latest\tTT_rise_earliest\tFF_rise_latest\tFF_rise_earliest\n" +
                 "".join(f"b\t{p}\t{x + 5000}\t{y + 7000}\t{t + 2}\t{t - 2}\t{t * .766 + 2}\t{t * .766 - 2}\n"
                         for p, (x, y, t) in ARR.items()))
    p = tmp_path / "p.tsv"
    p.write_text("# pairs\nlaunch_tap\tcapture_tap\tendpoints\nclk_t1\tclk_t2\t3\nclk_t1\tclk_t3\t1\n")
    s = tmp_path / "c.sdc"
    s.write_text("".join(f"set_clock_latency -source -early -clock clk -{w}.0000 [get_ports {{{n}}}]\n"
                         f"set_clock_latency -source -late -clock clk 0.0000 [get_ports {{{n}}}]\n"
                         for n, w in (("clk_t1", w1), ("clk_t2", w2), ("clk_t3", w3))))
    t = tmp_path / "t.tsv"   # block mirrored in x (MY) in the die frame
    t.write_text("tap\tx_um\ty_um\n" + "".join(f"{n}\t{900 - x + (shift if n == 'clk_t3' else 0)}\t{y}\n"
                                               for n, (x, y, _t) in ARR.items()))
    d = tmp_path / "arr_my.tsv"
    d.write_text(a.read_text())
    return ["--arrivals", str(a), "--block", "b", "--pairs", str(p), "--sdc", str(s)], str(t)


def test_need_is_directional():
    arr = {"b": {n: (x, y, t, t) for n, (x, y, t) in ARR.items()}}
    ports = ("clk_t1", "clk_t2", "clk_t3")
    sdc = ({p: -200.0 for p in ports}, {p: 0.0 for p in ports}, set())
    w = T.required(arr, [("clk_t1", "clk_t2"), ("clk_t1", "clk_t3")], sdc, sdc)
    assert w["clk_t1"][2] == 120 and w["clk_t1"][3] == "clk_t2"     # hold into the later tap
    assert w["clk_t2"][2] == 10                                     # capture later than launch: no setup need
    assert w["clk_t3"][2] == 60                                     # setup: launched by the later clk_t1


def test_late_latency_counts(tmp_path):
    args, _ = files(tmp_path)
    sdc = args[-1]
    base = open(sdc).read()
    # E = -120, L = -100 on every port: only 20 ps allowed against a 120 ps need
    open(sdc, "w").write(base.replace("-150.0000", "-120.0000").replace("-late -clock clk 0.0000", "-late -clock clk -100.0000"))
    assert T.main(args) == 1
    # E = -20, L = +100: 120 ps allowed, enough although |E| alone is not
    text = base.replace("-late -clock clk 0.0000", "-late -clock clk 100.0000")
    for w in ("-150", "-10", "-80"):
        text = text.replace(f"-early -clock clk {w}.0000", "-early -clock clk -20.0000")
    open(sdc, "w").write(text)
    assert T.main(args) == 0
    open(sdc, "w").write(text.replace("-late -clock clk 100.0000", "-late -clock clk 99.0000"))
    assert T.main(args) == 1


def test_two_planned_core_taps_are_judged(tmp_path, capsys):
    args, _ = files(tmp_path)
    sdc = args[-1]
    open(sdc, "w").write("set_clock_latency -source -clock clk 100.0000 [get_ports {clk_t1 clk_t2 clk_t3}]\n")
    arr = args[1]
    text = open(arr).read().replace("\t1122.0\t1118.0\t", "\t1302.0\t1298.0\t")     # clk_t2 300 ps after clk_t1 at TT
    open(arr, "w").write(text)
    assert T.main(args) == 1
    assert "need 300.0" in capsys.readouterr().out


def test_pass_and_planted_short_window_is_red(tmp_path, capsys):
    args, _ = files(tmp_path)
    assert T.main(args) == 0
    assert "TAPWINREQ NOT_SHORT" in capsys.readouterr().out
    args, _ = files(tmp_path, w1=119)          # control: 1 ps under the 120 ps need
    assert T.main(args) == 1
    assert "clk_t1 allowed 119" in capsys.readouterr().out
    args, _ = files(tmp_path, w3=59)
    assert T.main(args) == 1
    args, _ = files(tmp_path)
    assert T.main(args + ["--margin-ps", "40"]) == 1


def test_own_latency_core_port_is_measured_against_its_plan(tmp_path):
    args, _ = files(tmp_path, w1=150)
    sdc = args[-1]
    text = open(sdc).read() + "set_clock_latency -source -clock clk 120.0000 [get_ports {clk_t2}]\n"
    open(sdc, "w").write(text)
    ff = tmp_path / "ff.sdc"
    ff.write_text("set_clock_latency -source -clock clk 91.9200 [get_ports {clk_t2}]\n")
    assert T.main(args + ["--sdc-ff", str(ff)]) == 0      # planned 120 (TT) / 91.92 (FF) late and arriving so
    assert T.main(args) == 1                              # without the FF overlay the TT plan is wrong at FF
    ff.write_text("set_clock_latency -source -clock clk 200.0000 [get_ports {clk_t2}]\n")
    assert T.main(args + ["--sdc-ff", str(ff)]) == 1


def test_refuses_missing_window_arrival_and_moved_tap(tmp_path, capsys):
    args, taps = files(tmp_path)
    assert T.main(args + ["--taps", taps]) == 0
    args, taps = files(tmp_path, shift=40.0)
    assert T.main(args + ["--taps", taps]) == 2
    assert "stand elsewhere" in capsys.readouterr().out
    args, _ = files(tmp_path)
    pairs = args[args.index("--pairs") + 1]
    open(pairs, "a").write("clk_t9\tclk_t1\t1\n")
    assert T.main(args) == 2
    args, _ = files(tmp_path)
    sdc = args[-1]
    lines = [l for l in open(sdc) if "clk_t3" not in l]
    open(sdc, "w").writelines(lines)
    assert T.main(args) == 2


def test_reads_write_sdc_form_and_other_clocks_are_left_alone(tmp_path):
    s = tmp_path / "w.sdc"
    s.write_text("set_clock_latency -source -early -115.0000  -clock [get_clocks {clk}] [get_ports {clk_t1}]\n"
                 "set_clock_latency -source -late -0.0000  -clock [get_clocks {clk}] [get_ports {clk_t1}]\n"
                 "set_clock_latency -source -clock clk 40.0000 [get_ports {clk_c1 clk_c2}]\n"
                 "set_clock_latency -source -early -5.0000 -clock [get_clocks {fclk}] [get_ports {clk_t2}]\n")
    assert T.read_sdc(s) == ({"clk_t1": -115.0, "clk_c1": 40.0, "clk_c2": 40.0},
                             {"clk_t1": -0.0, "clk_c1": 40.0, "clk_c2": 40.0}, {"clk_c1", "clk_c2"})
