"""MDRC-CORES 12-08: a parent pad on a macro pin of another net must be a violation (negative controls)."""
import merged_landing_check as L

PIN = ("M4", (0, 0, 24, 200), "u0", "d[0]", "net_a", "SIGNAL")


def run(shapes, pin=PIN):
    c = L.Landing([pin])
    for s in shapes:
        c.feed(*s)
    return c.result()


def test_own_net_landing_is_legal():
    r = run([("M4", (0, 100, 24, 400), "net_a", "SIGNAL")])
    assert (r["violations"], r["landed_pin_shapes"]) == (0, 1)


def test_pad_of_another_net_on_the_pin_fails():
    r = run([("M4", (0, 100, 24, 400), "net_b", "SIGNAL")])
    assert r["violations"] == 1 and r["examples"][0]["parent_net"] == "net_b"


def test_abutment_fails_and_a_corner_touch_does_not():
    assert run([("M4", (24, 50, 60, 74), "net_b", "SIGNAL")])["violations"] == 1
    assert run([("M4", (24, 200, 60, 224), "net_b", "SIGNAL")])["violations"] == 0


def test_other_layer_and_distant_metal_are_ignored():
    assert run([("M5", (0, 0, 24, 200), "net_b", "SIGNAL"), ("M4", (48, 0, 72, 200), "net_b", "SIGNAL")])["violations"] == 0


def test_signal_on_an_unconnected_pin_fails_and_supply_pins_take_their_supply():
    nc = PIN[:4] + (None, "SIGNAL")
    assert run([("M4", (0, 0, 24, 50), "net_b", "SIGNAL")], nc)["violations"] == 1
    vdd = ("M5", (0, 0, 100, 24), "u0", "VDD", None, "POWER")
    assert run([("M5", (0, 0, 100, 24), "VDD", "POWER")], vdd)["violations"] == 0
    assert run([("M5", (0, 0, 100, 24), "VSS", "GROUND")], vdd)["violations"] == 1


def test_place_follows_the_instance_orientation():
    r = (1, 2, 3, 5)      # on a 10 x 20 master placed at (100, 200)
    assert L.place(r, "R0", 100, 200, 10, 20) == (101, 202, 103, 205)
    assert L.place(r, "MY", 100, 200, 10, 20) == (107, 202, 109, 205)
    assert L.place(r, "MX", 100, 200, 10, 20) == (101, 215, 103, 218)
    assert L.place(r, "R180", 100, 200, 10, 20) == (107, 215, 109, 218)
    assert L.place(r, "R90", 100, 200, 10, 20) == (115, 201, 118, 203)


def test_view_gap_module_loads_when_run_isolated():
    """python3 -I leaves the tool directory off sys.path: the view-coverage pick silently never ran"""
    import pathlib, subprocess, sys
    here = pathlib.Path(__file__).resolve().parent
    code = ("import runpy,sys; m=runpy.run_path(%r); g=m['view_gap_um2'];\n"
            "try: g('/nonexistent.lef','/nonexistent','/dev/null/x')\n"
            "except ModuleNotFoundError: sys.exit(1)\n"
            "except Exception: pass") % str(here / "merged_drc_record.py")
    assert subprocess.run([sys.executable, "-I", "-c", code]).returncode == 0


def test_record_errors_loudly_without_view_sources(tmp_path, monkeypatch):
    import json
    import merged_drc_record as R
    monkeypatch.setattr(R, "VS", None)
    monkeypatch.setattr(R, "VS_ERROR", "No module named view_sources")
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"x")
    assert R.main(["--odb", str(odb), "--out", str(tmp_path / "o")]) == 1
    rec = json.loads((tmp_path / "o" / "record.json").read_text())
    assert rec["verdict"] == "ERROR" and "view_sources" in rec["why"]


def test_view_sources_imports_when_run_isolated():
    import pathlib, subprocess, sys
    here = pathlib.Path(__file__).resolve().parent
    code = "import runpy,sys; m=runpy.run_path(%r); sys.exit(0 if m['VS'] is not None else 1)" % str(here / "merged_drc_record.py")
    assert subprocess.run([sys.executable, "-I", "-c", code]).returncode == 0


def test_wire_on_a_view_pin_shape_without_core_metal_is_an_open():
    """ot_s81_cfg7_seq_bfp clk[0]: the view offers a big rectangle, the core has metal only in a small one"""
    view = [("M5", (0, 0, 11000, 1500), "u0", "clk", "n", "CLOCK"), ("M5", (10000, 600, 10048, 1080), "u0", "clk", "n", "CLOCK")]
    real = [("M5", (10000, 600, 10048, 1080), "u0", "clk", "n")]
    c = L.Landing(view, real)
    c.feed("M5", (100, 0, 124, 3000), "n", "CLOCK")          # lands on the false part only
    r = c.result()
    assert (r["violations"], r["opens"]) == (0, 1) and r["open_examples"][0]["pin"] == "clk"
    c = L.Landing(view, real)
    c.feed("M5", (10000, 900, 10048, 3000), "n", "CLOCK")
    assert c.result()["opens"] == 0


def test_unrouted_and_abutted_pins_are_not_opens():
    real = [("M4", (0, 0, 24, 100), "u0", "d", "n"), ("M4", (24, 0, 48, 100), "u1", "q", "n")]
    c = L.Landing([], real)
    c.feed("M4", (500, 0, 524, 100), "n", "SIGNAL")
    assert c.result()["opens"] == 0                          # the two real pins abut each other
    assert L.Landing([], real[:1]).result()["opens"] == 0    # a net without any wire is not judged here


def test_staged_klayout_tech_has_no_unparsable_map(tmp_path):
    import re, xml.dom.minidom
    import merged_gds_drc as M
    for stack in ("stack13", "stack14"):
        M.stage_stack(tmp_path, stack)
        text = (tmp_path / "stack.lyt").read_text()
        xml.dom.minidom.parseString(text.encode())
        assert "layer_map(;" not in text
        lefdef = re.search(r"<layer-map>layer_map\('BOUNDARY[^<]*</layer-map>", text).group(0)
        assert "'M9 : 90/0'" in lefdef and "'M10 : 110/0'" in lefdef and "'M13 : 140/0'" in lefdef

        assert (tmp_path / "stack.lef").read_bytes() == M.stack_file(stack + ".lef").read_bytes()
        assert M.stream_lefs(tmp_path, "/out") == ["/out/stack.lef", *M.STD_CELL_LEFS]
        if stack == "stack13":
            assert "VIA OT_PG_V4_M5_120" in (tmp_path / "stack.lef").read_text()


def test_missing_fixed_pg_via_blocks_stream_out(tmp_path):
    import subprocess
    import merged_gds_drc as M

    log = tmp_path / "stream log"
    check = M.check_stream_vias(str(log))
    log.write_text("stream complete\n")
    assert subprocess.run(["bash", "-ec", check], capture_output=True).returncode == 0
    log.write_text("Warning: Invalid via name: OT_PG_V4_M5_120 (line=99)\n")
    assert subprocess.run(["bash", "-ec", check], capture_output=True).returncode == 6


def test_wire_on_internal_metal_of_the_port_net_is_connected():
    """an exact view offers the core's own wire behind the pin; the real metal list must carry it (port_metal), else false opens"""
    real = [("M5", (0, 900, 24, 984), "u0", "d", "n"), ("M4", (0, 700, 600, 724), "u0", "d", "n")]
    c = L.Landing([], real)
    c.feed("M4", (500, 700, 900, 724), "n", "SIGNAL")
    assert c.result()["opens"] == 0


def test_parallel_windows_fit_the_container(monkeypatch):
    import merged_gds_drc as M
    monkeypatch.setenv("OT_MDRC_JOBS", "8")
    assert [M.window_jobs(g) for g in (80, 64, 8, 0)] == [5, 4, 1, 8]
    monkeypatch.delenv("OT_MDRC_JOBS")
    assert M.window_jobs(128) == 6


def test_killed_window_is_retried_and_failure_still_fails(tmp_path):
    import subprocess, merged_gds_drc as M
    (tmp_path / "win").mkdir()
    (tmp_path / "bin").mkdir()
    # fake klayout: window "b" dies the first time, "c" always dies when asked; stale reports must not count
    (tmp_path / "bin" / "klayout").write_text("""#!/bin/bash
for a in "$@"; do case "$a" in in_gds=*) f=${a#in_gds=};; report_file=*) r=${a#report_file=};; esac; done
[ -z "$r" ] && exit 0
case "$f" in *merged_b.gds) [ -e "$f.tried" ] || { : > "$f.tried"; echo partial > "$r"; exit 137; };; *merged_c.gds) [ -n "$KILL_C" ] && exit 137;; esac
echo done > "$r"
""")
    (tmp_path / "bin" / "klayout").chmod(0o755)
    for g in ("merged_a", "merged_b", "merged_c", "parent_only_a", "macros_only_a"):
        (tmp_path / "win" / (g + ".gds")).write_text("x")
    (tmp_path / "win" / "merged_c.lyrdb").write_text("stale")
    script = "set -e\n" + "\n".join(M.window_lines(str(tmp_path), "/t", "/d", jobs=2))
    env = dict(PATH="%s:/usr/bin:/bin" % (tmp_path / "bin"), KILL_C="1")
    r = subprocess.run(["bash", "-c", script], env=env, capture_output=True, text=True)
    assert r.returncode == 123 and "OT_MGD_WIN_FAILED" in r.stdout and not (tmp_path / "win" / "merged_c.lyrdb").exists()
    (tmp_path / "win" / "merged_b.gds.tried").unlink()
    r = subprocess.run(["bash", "-c", script], env=dict(env, KILL_C=""), capture_output=True, text=True)
    assert r.returncode == 0 and "OT_MGD_WIN_DONE" in r.stdout
    assert (tmp_path / "win" / "merged_b.lyrdb").read_text().strip() == "done"


class _R:
    """an odb box / path shape stand-in: layer name + rect"""

    def __init__(self, layer, r):
        self.layer, self.r = layer, r

    def getTechLayer(self):
        import types
        return types.SimpleNamespace(getName=lambda: self.layer)

    def isVia(self):
        return False

    def xMin(self):
        return self.r[0]

    def yMin(self):
        return self.r[1]

    def xMax(self):
        return self.r[2]

    def yMax(self):
        return self.r[3]


def _core_with_patch(patch=True):
    """qbank_N d_r1[11] (S81-COLMERGE-R2 12-15, f17e6104): the M5 pin and its M4 wire come back from the path iterator, the
    `NEW M4 ( 34860 8508 ) RECT ( 0 -12 61 12 )` patch only from the wire decoder.

    The iterator's behaviour here is MEASURED, not assumed (LANDING-ITER 12-16, coord lanes/evidence/LANDING-ITER/iterator-result-1216.md):
    on OpenROAD 26Q3-1510-g6cb3f2b704 -- the binary and image the checker itself runs in -- walking this very port of the routed
    `dsfd_qbank_N__7aed6bb4/6_final.odb` gave 9 paths but only 7 shapes, and the two shapeless paths were exactly the two
    patches.  getNextPath() steps onto a patch's own PATH POINT RECT triple; getNextShape() serves SEGMENT, TECH_VIA and VIA
    only, so it yields nothing there.  Across 7 core databases the iterator returned 0 of 6298 patches.  So the fake keeps the
    patch's path and leaves it shapeless, rather than hiding the path: a reader that trusts the iterator must come up empty.
    patch=False is the same port with no patch in the wire at all."""
    import types

    segments = [_R("M5", (34860, 8496, 34884, 8604)), _R("M4", (29988, 8496, 34872, 8520))]
    paths = [[segments[0]], [segments[1]]] + ([[]] if patch else [])      # the patch's path is walked and yields no shape

    class Itr:
        def begin(self, w):
            self.todo = [list(q) for q in paths]

        def getNextPath(self, path):
            if not self.todo:
                return False
            self.cur = self.todo.pop(0)
            return True

        def getNextShape(self, ps):
            if not self.cur:
                return False
            ps.shape = self.cur.pop(0)
            return True

    class Dec:
        END_DECODE, POINT, POINT_EXT, RECT, PATH, TECH_VIA = range(6)

        def begin(self, w):
            # the opcode stream MEASURED on this port: three wire paths and four via paths, then the patch as its own
            # PATH POINT RECT.  A pass that fires on anything but RECT therefore has ops here to fire on wrongly.
            ext = [(Dec.PATH, 0), (Dec.POINT, (34860, 8508)), (Dec.POINT_EXT, (34860, 8592, 0))]
            seg = [(Dec.PATH, 0), (Dec.POINT, (34857, 7515)), (Dec.POINT, (34857, 8508))]
            via = [(Dec.PATH, 0), (Dec.POINT, (34857, 8508)), (Dec.TECH_VIA, 0)]
            rect = [(Dec.PATH, 0), (Dec.POINT, (34860, 8508)), (Dec.RECT, 0)]
            self.ops = ext + seg * 2 + via * 4 + (rect if patch else [])

        def next(self):
            if not self.ops:
                return Dec.END_DECODE
            self.op = self.ops.pop(0)
            return self.op[0]

        def getPoint(self):
            return list(self.op[1])

        def getPoint_ext(self):
            return list(self.op[1])

        def getJunctionId(self):
            return self.op[1]

        def getLayer(self):
            return _R("M4", None).getTechLayer()

    data = [0, -12, 61, 12]
    wire = types.SimpleNamespace(getData=lambda i: data[i])
    net = types.SimpleNamespace(getWire=lambda: wire)
    bpin = types.SimpleNamespace(getBoxes=lambda: [_R("M5", (34860, 8508, 34884, 8592))])
    bt = types.SimpleNamespace(getNet=lambda: net, getSigType=lambda: "SIGNAL", getBPins=lambda: [bpin], getName=lambda: "d_r1[11]")
    die = types.SimpleNamespace(xMin=lambda: 0, yMin=lambda: 0)
    blk = types.SimpleNamespace(getDieArea=lambda: die, getBTerms=lambda: [bt])
    odb = types.SimpleNamespace(dbWirePathItr=Itr, dbWirePath=types.SimpleNamespace, dbWirePathShape=types.SimpleNamespace,
                                dbWireDecoder=Dec)
    return odb, blk


def _real_pins(patch=True):
    """the core-side `real` list the landing check is given, built through port_metal as the flow builds it"""
    odb, blk = _core_with_patch(patch)
    return [(layer, (a, b, c, d), "u_bn5", "d_r1[11]", "n") for layer, a, b, c, d in L.port_metal(odb, blk)["d_r1[11]"]]


def test_port_metal_carries_the_wire_rect_patches():
    odb, blk = _core_with_patch()
    assert ["M4", 34860, 8496, 34921, 8520] in L.port_metal(odb, blk)["d_r1[11]"]


def test_parent_landing_only_on_a_core_rect_patch_is_not_an_open():
    """the parent M4 of d_r1[11] overlaps only the core's RECT patch (x 34884-34921): connected in metal, so no open"""
    chk = L.Landing([], _real_pins())
    chk.feed("M4", (34900, 8496, 34946, 8520), "n", "SIGNAL")
    assert chk.result()["opens"] == 0


def test_a_parent_beside_the_patch_is_still_an_open():
    """Over-fire control.  The patch is 61 x 24 nm (x 34860-34921, y 8496-8520), not a blanket over the pin.  Parent metal one
    nanometre past either edge touches no core metal at all and must still be reported open: the one thing worse than the 27
    false opens this fix clears is 27 false passes.  On e6e451f1 the true gap was 2 nm, so a patch widened by even a track's
    worth would hide a real break (LANDING-ITER 12-16)."""
    real = _real_pins()
    for shape in (("M4", (34922, 8496, 35000, 8520)),        # 1 nm past the patch's right edge
                  ("M4", (34890, 8521, 34950, 8545))):       # one track above the patch, overlapping it in x only
        chk = L.Landing([], real)
        chk.feed(shape[0], shape[1], "n", "SIGNAL")
        r = chk.result()
        assert r["opens"] == 1 and r["open_examples"][0]["pin"] == "d_r1[11]", shape


def test_port_metal_invents_no_metal_for_a_wire_without_patches():
    """a wire with no RECT op must yield the iterator's shapes and nothing else: `patches: 0` has to mean the wire held none,
    not that the decoder pass fired on every point it walked past"""
    plain = L.port_metal(*_core_with_patch(patch=False))["d_r1[11]"]
    assert [s[0] for s in plain] == ["M5", "M5", "M4"]                    # the bterm box and the two walked segments
    assert ["M4", 34860, 8496, 34921, 8520] not in plain
    assert len(L.port_metal(*_core_with_patch())["d_r1[11]"]) == len(plain) + 1


def test_head_full_deck_splits_large_clips_without_dropping_reports(tmp_path):
    """Sizes from hd_lep0N_w. The 96 GiB container killed two of three concurrent workers."""
    import subprocess
    import merged_gds_drc as M
    win = tmp_path / "win"
    win.mkdir()
    for family, sizes in {"macros_only": (60506104, 58855069), "merged": (62064618, 60496898),
                          "parent_only": (1299215, 1339455)}.items():
        for i, size in enumerate(sizes):
            with (win / f"{family}_{i}.gds").open("wb") as f:
                f.truncate(size)
    # Observe actual dispatch, then use real xargs with a fake deck.
    for name, body in {
        "xargs": 'tee "$TRACE.$2" | /usr/bin/xargs "$@"',
        "klayout": 'for a in "$@"; do case "$a" in report_file=*) echo ok > "${a#report_file=}";; esac; done',
    }.items():
        tool = tmp_path / name
        tool.write_text("#!/bin/bash\n" + body + "\n")
        tool.chmod(0o755)
    script = "set -e\n" + "\n".join(M.window_lines(str(tmp_path), "/t", M.DECK, jobs=3))
    subprocess.run(["bash", "-c", script], env=dict(PATH=f"{tmp_path}:/usr/bin:/bin", TRACE=str(tmp_path / "jobs")), check=True)
    assert sorted((tmp_path / "jobs.3").read_text().splitlines()) == sorted(map(str, win.glob("parent_only*.gds")))
    assert sorted((tmp_path / "jobs.1").read_text().splitlines()) == sorted(map(str, [*win.glob("macros*.gds"), *win.glob("merged*.gds")]))
    assert len(list(win.glob("*.lyrdb"))) == 6


def test_large_window_dispatch_obeys_memory_and_job_caps():
    import merged_gds_drc as M
    def dispatch(deck, jobs, mem):
        return [line.split()[2] for line in M.window_lines("/out", "/t", deck, jobs=jobs, mem_gb=mem)
                if line.startswith("xargs ")]
    assert dispatch(M.DECK, 3, 48) == ["3", "1"]
    assert dispatch(M.DECK, 6, 191) == ["6", "1"]
    assert dispatch(M.DECK, 6, 192) == ["6", "2"]
    assert dispatch(M.DECK, 2, 384) == ["2"]
    assert dispatch(M.DECK, 1, 48) == ["1"]
    assert dispatch("/out/beol.lydrc", 4, 64) == ["4"]


# ---------------------------------------------------------------- 12-25: contacts with other nets of the core, supply (Foreign)
# ot_s81_cfg7_seq u_u_s5 q3[42] in column 1388603f59c8: the parent's via sat on q3[41], 72 nm beside its own pin
CORE = dict(nets=[["a", "SIGNAL", ["a"]], ["inner", "SIGNAL", []], ["VDD", "POWER", ["VDD"]], ["b", "SIGNAL", ["b"]]],
            metal=[["M4", 0, 100, 500, 124, 0], ["M4", 100, 172, 500, 196, 1], ["M5", 600, 0, 720, 2000, 2], ["M4", 0, 400, 500, 424, 3]])


def foreign(shapes, orient="R0", wired=("na",), core=CORE, w=1000, h=2000):
    f = L.Foreign({"core": core}, [("u", "core", orient, 10000, 20000, w, h, {"a": "na", "b": "pad", "VDD": "VDD"}), ("v", "other", "R0", 0, 0, 10, 10, {})])
    for layer, r, net, use in shapes:
        f.feed(layer, L.place(r, orient, 10000, 20000, w, h), net, use)
    return f.result(set(wired))


def test_a_wire_on_the_metal_of_another_core_net_is_a_contact_in_every_orientation():
    for o in ("R0", "R180", "MX", "MY", "R90", "R270", "MXR90", "MYR90"):
        r = foreign([("M4", (300, 172, 340, 196), "na", "SIGNAL"), ("M4", (300, 100, 340, 124), "na", "SIGNAL")], o)
        assert [(e["inst"], e["parent_net"], e["core_net"], e["pin_net_wired"]) for e in r["foreign_examples"]] == [("u", "na", "inner", True)], o
        assert (r["foreign"], r["foreign_pending"]) == (1, 0)


def test_own_pin_other_layer_and_metal_beside_the_core_are_no_contact():
    assert foreign([("M4", (300, 100, 340, 124), "na", "SIGNAL"), ("M6", (300, 172, 340, 196), "na", "SIGNAL"), ("M4", (300, 130, 340, 160), "na", "SIGNAL")])["foreign"] == 0


def test_planted_shifts_of_a_good_landing_are_found():
    # the landing covers 100..124; the next net begins at 172: 10 nm keeps its pin, 50 and 500 nm lose it or reach another net
    real = [("M4", (0, 100, 500, 124), "u", "a", "na")]
    for d, opens, contact in ((0, 0, 0), (10, 0, 0), (50, 1, 1), (300, 1, 1), (500, 1, 0)):
        c = L.Landing([], real)
        c.feed("M4", (300, 100 + d, 340, 124 + d), "na", "SIGNAL")
        assert (len(c.opens()), foreign([("M4", (300, 100 + d, 340, 124 + d), "na", "SIGNAL")])["foreign"]) == (opens, contact), d


def test_a_contact_with_a_pin_whose_net_has_no_wire_yet_is_pending():
    w = [("M4", (300, 400, 340, 424), "na", "SIGNAL")]
    assert foreign(w)["foreign_pending"] == 1 and foreign(w, wired=("na", "pad"))["foreign_pending"] == 0


def test_supply_on_its_own_strap_counts_and_a_shifted_strap_is_a_contact_without_supply():
    # sle_ctl e27a4a4b9636: the core's straps 1.07 um beside the parent's vias
    ok = foreign([("M5", (600, 0, 720, 100), "VDD", "POWER")])
    assert ok["foreign"] == 0 and ok["supply_landings"]["u POWER"] == 1 and ["u", "POWER"] not in ok["no_supply"]
    bad = foreign([("M4", (100, 172, 220, 196), "VDD", "POWER")])
    assert bad["foreign"] == 1 and ["u", "POWER"] in bad["no_supply"]
    assert foreign([("M5", (600, 0, 720, 100), "VSS", "GROUND")])["foreign"] == 1        # the other supply is a short, not a supply


def test_a_core_without_its_metal_is_named_not_passed():
    assert foreign([])["cores_not_compared"] == {"other": 1}


def test_core_files_are_read_plain_or_packed_and_a_missing_one_is_none(tmp_path):
    import gzip
    import json
    (tmp_path / "a.metal.json").write_text(json.dumps({"x": 1}))
    with gzip.open(tmp_path / "b.ports.json.gz", "wt") as f:
        json.dump({"y": 2}, f)
    assert L.read_core(tmp_path, "a", "metal") == {"x": 1} and L.read_core(tmp_path, "b", "ports") == {"y": 2} and L.read_core(tmp_path, "a", "ports") is None


def test_a_core_with_a_missing_file_is_named(tmp_path):
    """S81-STREET 12-25: metal without the pin file gave real_pins_checked 0 and opens 0, which reads like a pass"""
    import json
    insts = [("u", "core", "R0", 0, 0, 1000, 2000, {}), ("v", "bare", "R0", 5000, 0, 10, 10, {})]
    (tmp_path / "core.metal.json").write_text(json.dumps(CORE))
    named = lambda ports: L.foreign_check(tmp_path, insts, ports).result()["cores_not_compared"]
    assert named({}) == {"core": 1, "bare": 1}
    assert named({"core": {}, "bare": {}}) == {"bare": 1}                # pins alone aren't enough either
    (tmp_path / "bare.metal.json").write_text(json.dumps(CORE))
    assert named({"core": {}, "bare": {}}) == {}


def test_a_block_terminal_without_wire_on_a_foreign_core_net_is_a_contact():
    import types
    net = types.SimpleNamespace(getName=lambda: "na", getBTerms=lambda: [types.SimpleNamespace(getBPins=lambda: [types.SimpleNamespace(
        getBoxes=lambda: [_R("M4", (10300, 20172, 10340, 20196))])])])
    f = L.Foreign({"core": CORE}, [("u", "core", "R0", 10000, 20000, 1000, 2000, {"a": "na"})])
    chk = L.Landing([])
    L.feed_terminals(net, "SIGNAL", lambda layer: layer.getName(), chk, f)
    r = f.result()
    assert [(e["parent_net"], e["core_net"]) for e in r["foreign_examples"]] == [("na", "inner")] and not chk.wired


def test_a_contact_far_inside_a_large_core_is_found_in_every_orientation():
    """cores are looked up on a 40 um grid: a contact in a later cell of the grid than the core's corner"""
    w, h, big = 130000, 90000, L.CELL * 20
    core = dict(nets=[["inner", "SIGNAL", []]], metal=[["M4", 121000, 81000, 121500, 81024, 0]])
    assert w > 3 * big and h > 2 * big
    for o in ("R0", "R180", "MX", "MY", "R90", "R270", "MXR90", "MYR90"):
        assert foreign([("M4", (121100, 81000, 121140, 81024), "na", "SIGNAL")], o, core=core, w=w, h=h)["foreign"] == 1, o
