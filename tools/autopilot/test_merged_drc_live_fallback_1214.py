"""BUG-2 12-14: MDRC_EXPORT (signed-export-1114) had its ODB/DEF swept to reclaim disk -- only 3 real 6_final.odb files
remained across the whole 2554-row INDEX.tsv, so a unit whose export copy is gone was silently never queued / pushed.
Its own routed database still lives on its original build host at <kit>/run/results/asap7/dp_<element>/base/
(<kit> = the directory one level above its "signoff*" dir); `where` already names that host and kit."""
import merged_drc_queue as Q
import view_sources as VS  # noqa: E402 - tools/die_plan is on sys.path once merged_drc_queue is imported

# a local shell in place of ssh: runs the command for real against the local filesystem (the test's "live host" paths
# are real tmp_path directories, so ls/cat/zstd/mv all do real work, same trick as test_merged_drc_push.py's FAKE_SSH)
FAKE_SSH = ["bash", "-c", 'eval "$2"', "x"]


def test_live_base_from_signoff_where():
    u = dict(where="epyc8:/srv/x/lane1/gen/col_h9_r2/signoff", element="col_h9_r2")
    assert Q.live_base(u) == ("epyc8", "/srv/x/lane1/gen/col_h9_r2/run/results/asap7/dp_col_h9_r2/base")
    # a retry directory keeps the fallback (COORD posts: "epyc9:...signoff_rt1")
    assert Q.live_base(dict(where="epyc9:/srv/x/lane1/gen/e/signoff_rt1", element="e")) == \
        ("epyc9", "/srv/x/lane1/gen/e/run/results/asap7/dp_e/base")
    assert Q.live_base(dict(where="-", element="e")) is None
    assert Q.live_base(dict(where="", element="e")) is None
    assert Q.live_base(dict(where="epyc8:/srv/x/not_a_signoff_dir", element="e")) is None


def test_live_base_refuses_a_terminated_host(monkeypatch):
    """TERMINATED-HOST-GUARD 12-14 (code review follow-up): never ssh to a host the provider removed, whatever a
    stale `where` names -- live_base() (and therefore live_rel(), which resolves through it) must refuse before any
    ssh is attempted, not merely report absence after trying one."""
    def no_ssh(*a, **k):
        raise AssertionError("must never ssh to a terminated host")
    monkeypatch.setattr(Q, "sh", no_ssh)
    monkeypatch.setattr(Q, "_LIVE", {})
    assert Q.TERMINATED_HOSTS                                     # sanity: the guard has something to check against
    for host in Q.TERMINATED_HOSTS:
        u = dict(where="%s:/srv/x/lane1/gen/e/signoff" % host, element="e")
        assert Q.live_base(u) is None
        assert Q.live_rel(u, "6_final.odb") is None                # must resolve to "no fallback", not raise
    # a live (non-terminated) host still resolves a base dir -- the guard targets only the named terminated set
    assert Q.live_base(dict(where="epyc7:/srv/x/lane1/gen/e/signoff", element="e")) is not None


def test_live_prefetch_batches_one_ssh_call_per_host(monkeypatch):
    """SCALE 12-14 (code review follow-up): pending()/core_exports()/exact_offer() between them call live_rel() for
    nearly every indexed unit (2551 of 2554 12-14) -- many units sharing a build host must cost ONE ssh round trip
    for that host, not one `ls` per unit."""
    monkeypatch.setattr(Q, "_LIVE", {})
    calls = []

    def fake_sh(host, cmd, *a, **k):
        calls.append(host)
        if host == "epyc8":
            # one combined reply answering for every directory epyc8 was asked about in this single call
            return ("MDRC-DIR\t/k/a/run/results/asap7/dp_u1/base\n6_final.odb\nMDRC-END\n"
                     "MDRC-DIR\t/k/b/run/results/asap7/dp_u2/base\nMDRC-END\n")
        return ""
    monkeypatch.setattr(Q, "sh", fake_sh)

    units = [dict(where="epyc8:/k/a/signoff", element="u1"), dict(where="epyc8:/k/b/signoff", element="u2"),
             dict(where="epyc9:/k/c/signoff", element="u3")]
    Q.live_prefetch(units)
    assert calls.count("epyc8") == 1                  # one ssh for epyc8, however many of its units/dirs
    assert calls.count("epyc9") == 1                  # a different host still gets its own one call
    assert Q.live_rel(units[0], "6_final.odb") == ("epyc8", "/k/a/run/results/asap7/dp_u1/base/6_final.odb")
    assert Q.live_rel(units[1], "6_final.odb") is None           # listed by the same call, just empty
    calls.clear()
    assert Q.live_rel(units[0], "6_final.odb") == ("epyc8", "/k/a/run/results/asap7/dp_u1/base/6_final.odb")
    assert calls == []                                 # already cached by the prefetch: no further ssh at all


def test_present_and_has_def_fall_back_to_live_build_host(tmp_path, monkeypatch):
    monkeypatch.setattr(Q, "_LIVE", {})
    d = tmp_path / "export_unit"
    d.mkdir()                              # the export dir exists but was swept: no ODB/DEF left in it
    u = dict(where="epyc8:/k/gen/col_h9_r2/signoff", element="col_h9_r2")
    monkeypatch.setattr(Q, "sh", lambda host, cmd, *a, **k: "6_final.odb\n6_final.def.zst\n" if host == "epyc8" else "")
    assert not Q.present(str(d), "6_final.odb")              # no u given: no fallback, matches the pre-fix behavior
    assert Q.present(str(d), "6_final.odb", u)                # with u: resolves on the live build host
    assert Q.present(str(d), "6_final.def.zst", u)
    assert not Q.present(str(d), "signoff.json", u)           # the live dir does not list this file: still absent
    assert not Q.has_def(str(d))
    assert Q.has_def(str(d), u)


def test_pending_does_not_skip_a_swept_export_when_the_live_host_has_the_def(tmp_path, monkeypatch):
    monkeypatch.setattr(Q, "_LIVE", {})
    monkeypatch.setattr(Q.G, "mgd_needed", lambda s, since: True)
    monkeypatch.setattr(Q, "retry_ready", lambda u, rows, units: True)
    d = tmp_path / "export_unit"
    d.mkdir()
    monkeypatch.setattr(Q, "sh", lambda host, cmd, *a, **k: "6_final.def.zst\n" if host == "livehost" else "")
    u = dict(die="s81", element="col_h9_r2", odb_sha="a" * 64, record="", dir=str(d), signoff={},
              where="livehost:/k/gen/col_h9_r2/signoff")
    assert Q.pending([u], []) == [u]


def test_push_falls_back_to_live_build_host_when_export_is_swept(tmp_path, monkeypatch):
    kit = tmp_path / "lane1" / "gen" / "u1"
    live_src = kit / "run" / "results" / "asap7" / "dp_u1" / "base"
    live_src.mkdir(parents=True)
    (live_src / "6_final.odb").write_bytes(b"live-odb-bytes")
    src = tmp_path / "export_unit"
    src.mkdir()                             # the export copy: exists, but swept empty
    dst = tmp_path / "work" / "rec" / "u1"
    u = dict(where="livehost:%s/signoff" % kit, element="u1")

    monkeypatch.setattr(Q, "SSH", FAKE_SSH)
    monkeypatch.setattr(Q, "_LIVE", {})
    Q.push(str(src), str(dst), u)
    assert (dst / "6_final.odb").read_bytes() == b"live-odb-bytes"
    assert sorted(p.name for p in dst.iterdir()) == ["6_final.odb"]   # def/signoff: not on the live host either


def test_push_prefers_local_over_live(tmp_path, monkeypatch):
    """the live build host is a last resort for a given file: a local copy of THAT file is used first, never fetched
    from the unit's build host when the export already has the bytes"""
    kit = tmp_path / "lane1" / "gen" / "u1"
    live_src = kit / "run" / "results" / "asap7" / "dp_u1" / "base"
    live_src.mkdir(parents=True)
    (live_src / "6_final.odb").write_bytes(b"WRONG: must not be fetched")
    src = tmp_path / "export_unit"
    src.mkdir()
    (src / "6_final.odb").write_bytes(b"local-odb-bytes")
    dst = tmp_path / "work" / "rec" / "u1"
    u = dict(where="livehost:%s/signoff" % kit, element="u1")

    calls = []
    real_live_rel = Q.live_rel

    def spy_live_rel(u, f):
        calls.append(f)
        return real_live_rel(u, f)

    monkeypatch.setattr(Q, "SSH", FAKE_SSH)
    monkeypatch.setattr(Q, "_LIVE", {})
    monkeypatch.setattr(Q, "live_rel", spy_live_rel)
    Q.push(str(src), str(dst), u)
    assert (dst / "6_final.odb").read_bytes() == b"local-odb-bytes"
    assert "6_final.odb" not in calls                  # local already had it: the live host is never asked for it


def test_core_exports_finds_a_swept_export_via_live_fallback(tmp_path, monkeypatch):
    """code-review follow-up 12-14: core_exports() must not silently drop a core-macro candidate whose own export
    copy was swept -- the loop already holds the unit `u`, with the `where` the live fallback needs, in hand."""
    kit = tmp_path / "lane1" / "gen" / "core_a"
    live_src = kit / "run" / "results" / "asap7" / "dp_core_a" / "base"
    live_src.mkdir(parents=True)
    (live_src / "6_final.odb").write_bytes(b"live-odb-bytes")
    export_dir = tmp_path / "export_unit"
    export_dir.mkdir()                        # the export copy: exists, but swept empty
    u = dict(element="core_a__ax_0123", odb_sha="c" * 64, dir=str(export_dir), where="livehost:%s/signoff" % kit)

    monkeypatch.setattr(Q, "_LIVE", {})
    monkeypatch.setattr(Q, "sh", lambda host, cmd, *a, **k: "6_final.odb\n" if host == "livehost" else "")
    got = Q.core_exports([u], {"core_a"}, store=tmp_path / "none")
    assert got == {"core_a__cccccccc": str(export_dir)}


def test_exact_offer_finds_a_swept_export_via_live_fallback(tmp_path, monkeypatch):
    """code-review follow-up 12-14: exact_offer()'s held_at scan must consult the live build host for a unit whose
    export copy was swept, instead of reporting it as not-held/unknown even though live_rel() can recover it -- the
    loop already holds the unit `x`, with the `where` the live fallback needs, in hand."""
    kit = tmp_path / "lane1" / "gen" / "u1"
    live_src = kit / "run" / "results" / "asap7" / "dp_u1" / "base"
    live_src.mkdir(parents=True)
    (live_src / "6_final.odb").write_bytes(b"live-odb-bytes")
    export_dir = tmp_path / "export_unit"
    export_dir.mkdir()                        # the export copy: exists, but swept empty
    x = dict(odb_sha="b" * 64, dir=str(export_dir), where="livehost:%s/signoff" % kit, element="u1")
    u = dict(signoff={}, element="e")

    monkeypatch.setattr(Q, "_LIVE", {})
    monkeypatch.setattr(Q, "sh", lambda host, cmd, *a, **k: "6_final.odb\n" if host == "livehost" else "")
    monkeypatch.setattr(Q, "view_registry", lambda m, units: [])
    monkeypatch.setattr(Q.G, "mgd_hard_macros", lambda r: ["ot_core"])
    monkeypatch.setattr(VS, "possible", lambda m, reg, libsha=None: ["b" * 64])
    reg, offer = Q.exact_offer(u, [x])
    assert offer == {"ot_core__" + "b" * 64: str(export_dir)}


def test_push_prefers_archive_over_live(tmp_path, monkeypatch):
    """an ARCHIVE mirror copy (MDRC-CORES 12-07, this script's designed bulk-safe copy path) is still preferred over
    the live build host, which is only a last resort when neither the export nor the archive has the bytes"""
    kit = tmp_path / "lane1" / "gen" / "u1"
    live_src = kit / "run" / "results" / "asap7" / "dp_u1" / "base"
    live_src.mkdir(parents=True)
    (live_src / "6_final.odb").write_bytes(b"WRONG: must not be fetched from the live host")
    archive_root = tmp_path / "archive"
    (archive_root / "s81" / "u1").mkdir(parents=True)
    (archive_root / "s81" / "u1" / "6_final.odb").write_bytes(b"archive-odb-bytes")
    src = tmp_path / "export" / "s81" / "u1"
    src.mkdir(parents=True)                  # export dir exists, swept empty
    dst = tmp_path / "work" / "rec" / "u1"
    u = dict(where="livehost:%s/signoff" % kit, element="u1")

    monkeypatch.setattr(Q, "SSH", FAKE_SSH)
    monkeypatch.setattr(Q, "_LIVE", {})
    monkeypatch.setattr(Q, "EXPORT", tmp_path / "export")
    monkeypatch.setattr(Q, "ARCHIVE", "u@h:%s" % archive_root)
    monkeypatch.setattr(Q, "_ARCHIVED", [{"s81/u1/6_final.odb"}])
    Q.push(str(src), str(dst), u)
    assert (dst / "6_final.odb").read_bytes() == b"archive-odb-bytes"
