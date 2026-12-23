"""ARCHIVED-BYTES 12-16 (COORD ruling): a counted database is released by the delete guard only when an archive copy of its BYTES was verified (a file of
the INDEX size whose sha256 is the INDEX sha256).  12-16: 674 of 905 counted shas rested on RTX-FULL-AGI-META rows whose rtx-pro 6_final.odb no longer
existed, and the guard released them because exported_records.txt listed every INDEX ODB sha.  Fixture: the real INDEX columns and statuses, both AGIdock
layouts (<die>/<unit>__ax_<sha10>/ and the plain <die>/<unit>/), archive roots, hub state and guard lists all under tmp (no live state is read or written)."""
import hashlib, os, stat, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "autopilot"))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import ot_delete_guard as G  # noqa: E402
import auto_export as AE  # noqa: E402

HDR = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc"
BIG = 1e6       # budget that never runs out in a test


def body(tag):
    return (b"routed-database-%s-" % tag.encode()) * 60000      # > 1 MiB; equal-length tags give equal sizes


def sha(b):
    return hashlib.sha256(b).hexdigest()


class World:
    """an AGIdock root, an rtx-pro root, a build-host tree and the INDEX that ties them (rows as auto_export writes them)"""

    def __init__(self, tmp, monkeypatch):
        self.tmp, self.mp = tmp, monkeypatch
        self.agi, self.rtx = tmp / "archive" / "opentallas-signed-1114", tmp / "home" / "signed-export-1114"
        monkeypatch.setattr(AE, "AGI_ROOT", str(self.agi))
        monkeypatch.setattr(AE, "RTX_ROOT", str(self.rtx))
        monkeypatch.setattr(AE, "STATE", str(tmp / "hub-state"))
        monkeypatch.setattr(AE, "post", lambda text: None)
        os.makedirs(AE.STATE, exist_ok=True)
        self.kit = tmp / "srv" / "opentallas-scratch2" / "claude" / "LANE" / "attempt"
        self.rows, self.counted, self.b = [], {}, {}
        self.budget = BIG

    def ax(self, name):
        return self.agi / "s81" / ("%s__ax_%s" % (name, sha(self.b[name])[:10])) / "6_final.odb"

    def plain(self, name):
        return self.agi / "s81" / name / "6_final.odb"

    def unit(self, name, status, counted=True, db_col="plain", agi_at=None, agi_bytes=None, rtx_bytes=None, on_host=True):
        """db_col: the INDEX db column ('plain', 'ax' or '' as on split RTX-FULL-AGI-META rows); agi_at: where AGIdock really holds agi_bytes ('plain', 'ax',
        any other path relative to the archive root, or None); rtx_bytes: what sits at the rtx_db path (None: absent, as for the 674)"""
        b = body(name)
        s = sha(b)
        self.b[name] = b
        db = {"plain": str(self.plain(name)), "ax": str(self.ax(name)), "": ""}[db_col]
        if agi_bytes is not None:
            p = self.plain(name) if agi_at == "plain" else self.ax(name) if agi_at == "ax" else self.agi / agi_at
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(agi_bytes)
        rdir = self.rtx / "s81" / ("%s__ax_%s" % (name, s[:10]))
        rdir.mkdir(parents=True, exist_ok=True)
        (rdir / "signoff.json").write_text("{}")                # what is left in the real dirs: signoff/face_guard/land_slots json
        rtx_db = str(rdir / "6_final.odb")
        if rtx_bytes is not None:
            Path(rtx_db).write_bytes(rtx_bytes)
        self.rows.append(["s81", name, "t", "0" * 64, db, rtx_db, str(len(b)), s, "", str(self.agi / "s81" / name / "signoff.json"), status,
                          "AUTO-EXPORT-1118 epyc8:/srv/x R-MINIMAL SIGNED TT 1 FF 1"])
        if counted:
            self.counted[s] = name
        if on_host:
            d = self.kit / name / "results"
            d.mkdir(parents=True, exist_ok=True)
            (d / "6_final.odb").write_bytes(b)
        return s

    def write_index(self, root):
        root.mkdir(parents=True, exist_ok=True)
        (root / "INDEX.tsv").write_text(HDR + "\n" + "".join("\t".join(r) + "\n" for r in self.rows))

    def lookup(self, searches):
        return AE.archive_lookup(searches, str(self.agi), str(self.tmp / "agi-cache.json"), self.budget, AE.ARCHIVE_REVERIFY_S)

    def rtx_report(self, now=None):
        self.write_index(self.rtx)
        rep = AE.rtx_verified_report(root=str(self.rtx), cache_path=str(self.tmp / "rtx-cache.json"), budget_s=self.budget, now=now)
        Path(AE.STATE, "rtx_verified_dbs.txt").write_text(rep)
        return rep

    def build(self, now=None, lookup=None):
        return AE.build_guard_archived(AE.parse_index(HDR + "\n" + "".join("\t".join(r) + "\n" for r in self.rows)),
                                       lookup=lookup or self.lookup, counted=set(self.counted), now=now)

    def install(self, text):
        lst = self.tmp / "guard" / "archived_dbs.txt"
        lst.parent.mkdir(parents=True, exist_ok=True)
        lst.write_text(text)
        cl = self.tmp / "guard" / "counted_dbs.txt"
        cl.write_text("# built %d enabled 1\n" % time.time() + "".join("%s\t%s\ts81\n" % kv for kv in self.counted.items()))
        self.mp.setattr(G, "ARCHIVED_LIST", str(lst))
        self.mp.setattr(G, "COUNTED_LIST", str(cl))
        self.mp.setattr(G, "ODB_SHA_CACHE", str(self.tmp / "odb-cache.json"))
        self.mp.setattr(G, "GUARD_ALERTS", str(self.tmp / "alerts.log"))

    def publish(self, rtx_report=True, lookup=None, now=None):
        """rtx-pro report (unless rtx_report is False), hub build, guard lists installed; -> the list text"""
        if rtx_report:
            self.rtx_report(now=now)
        text = self.build(now=now, lookup=lookup)
        self.install(text)
        return text

    def refusal(self, name):
        return G.counted_db_refusal(str(self.kit / name), cache_path=str(self.tmp / "odb-cache.json"), alert_path=str(self.tmp / "alerts.log"))


def incident_world(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    w.unit("meta_only", "RTX-FULL-AGI-META", db_col="")                                                    # (a) the 674: no bytes anywhere
    w.unit("both_ok", "ARCHIVED-BOTH", agi_at="plain", agi_bytes=body("both_ok"))                          # (b) AGIdock bytes at the db path
    w.unit("rtx_ok", "RTX-FULL-AGI-META", db_col="", rtx_bytes=body("rtx_ok"))                             # (b) rtx-pro bytes verified
    w.unit("sha_bad", "ARCHIVED-BOTH-NO-VIEWPACK", agi_at="plain", agi_bytes=body("sha_bax"))             # (c) same size, other content
    w.unit("rtx_sha_bad", "RTX-FULL-AGI-META", db_col="", rtx_bytes=body("rtx_sha_bax"))                  # (c) on rtx-pro
    w.unit("size_bad", "ARCHIVED-AGIDOCK-1106-RTX-PENDING", agi_at="plain", agi_bytes=body("size_bad")[:-7])   # size differs
    w.unit("agi_gone", "ARCHIVED-BOTH")                                                                     # (a) db path in the row, bytes gone
    w.unit("not_counted", "RTX-FULL-AGI-META", db_col="", counted=False)                                   # (f)
    return w


# ---- (a)-(f) --------------------------------------------------------------------------------------------------------------------------------------------
def test_a_meta_only_row_with_missing_rtx_db_is_not_released(tmp_path, monkeypatch):
    w = incident_world(tmp_path, monkeypatch)
    text = w.publish()
    assert text.startswith("# archived-bytes-verified ")
    assert sha(w.b["meta_only"]) not in text and sha(w.b["agi_gone"]) not in text
    for n in ("meta_only", "agi_gone"):
        why = w.refusal(n)
        assert why and n in why and "not archived" in why and "untrusted" not in why
    # the incident: exported_records.txt (still built for the signed-record rules) lists it; the guard no longer reads it for counted databases
    monkeypatch.setattr(AE, "HOME", str(tmp_path / "hubhome"))
    AE.write_guard_exported(dict(units={}), w.rows, (), push=False, git_dir=str(tmp_path / "no.git"))
    exl = tmp_path / "hubhome" / ".local/state/ot-delete-guard/exported_records.txt"
    assert sha(w.b["meta_only"]) in exl.read_text()
    monkeypatch.setattr(G, "EXPORTED_LIST", str(exl))
    assert "meta_only" in w.refusal("meta_only")


def test_b_verified_bytes_release_on_agidock_and_rtx(tmp_path, monkeypatch):
    w = incident_world(tmp_path, monkeypatch)
    text = w.publish()
    assert "%s\tagidock\t%s\t" % (sha(w.b["both_ok"]), w.plain("both_ok")) in text
    assert "%s\trtx-pro\t" % sha(w.b["rtx_ok"]) in text
    assert w.refusal("both_ok") is None
    assert w.refusal("rtx_ok") is None


def test_c_size_match_but_sha_mismatch_is_not_released(tmp_path, monkeypatch):
    w = incident_world(tmp_path, monkeypatch)
    text = w.publish()
    assert len(body("sha_bax")) == len(w.b["sha_bad"])
    for n in ("sha_bad", "rtx_sha_bad", "size_bad"):
        assert sha(w.b[n]) not in text, n
        why = w.refusal(n)
        assert why and n in why and "not archived" in why, n


def test_d_legacy_or_unverified_header_fails_closed(tmp_path, monkeypatch):
    w = incident_world(tmp_path, monkeypatch)
    text = w.publish()
    rows = text.split("\n", 1)[1]
    lst = Path(G.ARCHIVED_LIST)
    for head in ("# built %d (auto_export drain: INDEX record + ODB shas, ledger done, main records)" % time.time(),
                 "# archived-bytes-UNVERIFIED %d AGIdock archive lookup failed" % time.time(),
                 "# archived-bytes-verified %d" % (time.time() - (G.ARCHIVED_MAX_AGE_H + 1) * 3600),
                 "# archived-bytes-verified %d" % (time.time() + 7200),
                 "garbage"):
        lst.write_text(head + "\n" + rows)                               # the very rows of a verified list, under an untrusted header
        why = w.refusal("both_ok")
        assert why and "untrusted" in why, head
        assert w.refusal("not_counted") is None, head                   # (f) holds under a failed list too
    assert "FAIL-CLOSED" in (tmp_path / "alerts.log").read_text()
    lst.unlink()
    assert "untrusted" in w.refusal("both_ok")


def test_e_unreachable_source_is_not_marked_verified(tmp_path, monkeypatch):
    w = incident_world(tmp_path, monkeypatch)

    def down(searches):
        raise RuntimeError("ssh: connect to host 155.103.253.53 port 22: Connection timed out")
    text = w.publish(lookup=down)
    assert text.startswith("# archived-bytes-UNVERIFIED ") and len(text.splitlines()) == 1
    assert "untrusted" in w.refusal("both_ok")
    Path(AE.STATE, "rtx_verified_dbs.txt").unlink()                     # rtx-pro report missing (rtx-pull not reporting)
    text = w.publish(rtx_report=False)
    assert text.startswith("# archived-bytes-UNVERIFIED ") and "rtx-pro" in text
    assert "untrusted" in w.refusal("both_ok")
    w.rtx_report(now=time.time() - (AE.RTX_REPORT_MAX_AGE_H + 1) * 3600)  # rtx-pro report older than its bound
    text = w.build()
    assert text.startswith("# archived-bytes-UNVERIFIED ") and "h old" in text


def test_f_non_counted_odb_unaffected(tmp_path, monkeypatch):
    w = incident_world(tmp_path, monkeypatch)
    w.publish()
    assert w.refusal("not_counted") is None


# ---- B1: budget cut --------------------------------------------------------------------------------------------------------------------------------------
def test_b1_file_not_hashed_within_budget_is_not_released(tmp_path, monkeypatch):
    """uncached copies and a spent budget: nothing is 'pending'-listed; the guard refuses them.  The same copies release once hashed."""
    w = incident_world(tmp_path, monkeypatch)
    w.budget = -1
    text = w.publish()
    assert text.startswith("# archived-bytes-verified ")
    assert "pending=" in text and sha(w.b["both_ok"]) not in text and sha(w.b["rtx_ok"]) not in text
    assert "pending=" in Path(AE.STATE, "rtx_verified_dbs.txt").read_text()
    for n in ("both_ok", "rtx_ok"):
        why = w.refusal(n)
        assert why and n in why and "not archived" in why, n
    w.budget = BIG
    w.publish()
    assert w.refusal("both_ok") is None and w.refusal("rtx_ok") is None


# ---- F1: cache identity ----------------------------------------------------------------------------------------------------------------------------------
def _replace_keep_size_mtime(p, new, rename):
    st = os.stat(p)
    if rename:
        tmp = str(p) + ".tmp"
        Path(tmp).write_bytes(new)
        os.utime(tmp, ns=(st.st_atime_ns, st.st_mtime_ns))
        os.replace(tmp, p)
    else:
        with open(p, "r+b") as f:
            f.write(new)
        os.utime(p, ns=(st.st_atime_ns, st.st_mtime_ns))
    st2 = os.stat(p)
    assert (st2.st_size, st2.st_mtime_ns) == (st.st_size, st.st_mtime_ns)


def test_f1_replaced_file_with_same_size_and_mtime_is_hashed_again(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    w.unit("u", "ARCHIVED-BOTH", agi_at="plain", agi_bytes=body("u"))
    p = w.plain("u")
    item = [[str(p), len(w.b["u"]), sha(w.b["u"])]]
    cp = str(tmp_path / "c.json")
    for rename in (False, True):                                         # in place (cp -p onto it) and by rename (rsync -a)
        p.write_bytes(w.b["u"])
        assert AE.verify_bytes(item, cp, BIG, 3600)[0][0] == "ok"
        _replace_keep_size_mtime(p, body("x"), rename)
        assert AE.verify_bytes(item, cp, BIG, 3600)[0][0] == "sha", rename


# ---- F2: every row carries its own seen epoch -----------------------------------------------------------------------------------------------------------
def test_f2_old_row_inside_a_fresh_list_is_not_released(tmp_path, monkeypatch):
    w = incident_world(tmp_path, monkeypatch)
    rep = w.rtx_report()
    s = sha(w.b["rtx_ok"])
    old = int(time.time() - 13 * 3600)
    rep = "".join(l if not l.startswith(s) else "\t".join(l.split("\t")[:3] + ["%d\n" % old]) for l in rep.splitlines(True))
    Path(AE.STATE, "rtx_verified_dbs.txt").write_text(rep)               # fresh report header, one row seen 13 h ago
    text = w.build()
    assert text.startswith("# archived-bytes-verified ") and s not in text     # builder drops it
    w.publish()
    good = Path(G.ARCHIVED_LIST).read_text()
    assert s in good and w.refusal("rtx_ok") is None
    stale = "".join(l if not l.startswith(s) else "\t".join(l.split("\t")[:4] + ["%d\n" % old]) for l in good.splitlines(True))
    Path(G.ARCHIVED_LIST).write_text(stale)                             # guard: fresh header, old row
    why = w.refusal("rtx_ok")
    assert why and "not archived" in why
    assert w.refusal("both_ok") is None                                  # the fresh rows still release


# ---- F3: future dates ----------------------------------------------------------------------------------------------------------------------------------
def test_f3_future_dated_rtx_report_is_untrusted(tmp_path, monkeypatch):
    w = incident_world(tmp_path, monkeypatch)
    w.rtx_report(now=time.time() + 7200)
    text = w.build()
    assert text.startswith("# archived-bytes-UNVERIFIED ") and "future" in text


def test_f3_future_dated_cache_entry_is_not_reused(tmp_path, monkeypatch):
    import json
    w = World(tmp_path, monkeypatch)
    w.unit("u", "ARCHIVED-BOTH", agi_at="plain", agi_bytes=body("u"))
    item = [[str(w.plain("u")), len(w.b["u"]), sha(w.b["u"])]]
    cp = tmp_path / "c.json"
    assert AE.verify_bytes(item, str(cp), BIG, 3600)[0][0] == "ok"
    c = json.loads(cp.read_text())
    (k, v), = c.items()
    cp.write_text(json.dumps({k: ["0" * 64, time.time() + 3000]}))       # an entry 'hashed' in the future, with a wrong sha
    assert AE.verify_bytes(item, str(cp), BIG, 3600)[0][0] == "ok"       # not reused: hashed again


# ---- F4: push never installs a stale .new ---------------------------------------------------------------------------------------------------------------
def _fake_tools(tmp_path, monkeypatch, scp_mode):
    home = tmp_path / "hosthome"
    (home / ".local/state/ot-delete-guard").mkdir(parents=True)
    ssh = tmp_path / "fakessh"
    ssh.write_text('#!/bin/bash\nshift\necho "$1" >> "$HOME/ssh.calls"\ncd "$HOME"\nexec bash -c "$1"\n')
    scp = tmp_path / "fakescp"
    scp.write_text('#!/bin/bash\ncase "%s" in fail) exit 1;; noop) exit 0;; esac\ncp "$1" "$HOME/${2#*:}"\n' % scp_mode)
    for f in (ssh, scp):
        f.chmod(f.stat().st_mode | stat.S_IEXEC)
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setattr(AE, "SSH", [str(ssh)])
    monkeypatch.setattr(AE, "SCP", [str(scp)])
    alerts = []
    monkeypatch.setattr(AE, "alert", lambda msg, key=None: alerts.append(msg))
    return home / ".local/state/ot-delete-guard", alerts


def test_f4_push_installs_only_this_runs_list(tmp_path, monkeypatch):
    now = int(time.time())
    out = tmp_path / "archived_dbs.txt"
    out.write_text("# archived-bytes-verified %d x\n" % now)
    for mode in ("fail", "noop"):                                        # copy failed / copy 'succeeded' but left the old .new
        d, alerts = _fake_tools(tmp_path / mode, monkeypatch, mode)
        (d / "archived_dbs.txt").write_text("# archived-bytes-verified %d current\n" % (now - 300))
        (d / "archived_dbs.txt.new").write_text("# archived-bytes-verified %d stale\n" % (now - 86400))
        bad = AE.push_guard_file(str(out), "archived_dbs.txt", ["h1"], now)
        assert bad and alerts, mode
        assert "current" in (d / "archived_dbs.txt").read_text(), mode      # the stale .new was not installed
        calls = d.parent.parent.parent / "ssh.calls"
        if mode == "fail":                                               # a failed copy never reaches the install step
            assert "copy failed" in bad[0][1] and not calls.exists()
        else:
            assert "not this run" in bad[0][1] and calls.exists()
    d, alerts = _fake_tools(tmp_path / "ok", monkeypatch, "copy")
    assert AE.push_guard_file(str(out), "archived_dbs.txt", ["h1"], now) == [] and not alerts
    assert (d / "archived_dbs.txt").read_text() == out.read_text()


# ---- F5: legacy mode keeps the counted-db rule ----------------------------------------------------------------------------------------------------------
def test_f5_legacy_mode_still_refuses_counted_db_without_verified_bytes(tmp_path, monkeypatch, capsys):
    w = incident_world(tmp_path, monkeypatch)
    w.publish()
    monkeypatch.setenv("OT_GUARD_LEGACY", "1")
    monkeypatch.setattr(G, "refuse_legacy", lambda *a, **k: None)       # the legacy rule set itself would allow it
    why = G.refuse(str(w.kit / "meta_only"))
    assert why and "meta_only" in why and "not archived" in why
    assert "OT_GUARD_LEGACY=1" in capsys.readouterr().err
    assert "OT_GUARD_LEGACY=1" in (tmp_path / "alerts.log").read_text()
    assert G.refuse(str(w.kit / "both_ok")) is None
    assert G.refuse(str(w.kit / "not_counted")) is None


# ---- F6: one content lookup, any layout ----------------------------------------------------------------------------------------------------------------
def test_f6_content_lookup_finds_bytes_at_any_path(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    w.unit("plain_u", "ARCHIVED-BOTH", db_col="ax", agi_at="plain", agi_bytes=body("plain_u"))           # row names __ax_, bytes at the plain path
    w.unit("meta_agi", "RTX-FULL-AGI-META", db_col="", agi_at="plain", agi_bytes=body("meta_agi"))       # split row, bytes found elsewhere on AGIdock
    w.unit("odd_u1", "RTX-FULL-AGI-META", db_col="", agi_at="qwen_compute/moved/odd.bin", agi_bytes=body("odd_u1"))   # any other path and name
    w.unit("mism_u", "ARCHIVED-BOTH", db_col="ax", agi_at="plain", agi_bytes=body("mism_x"))            # size match, sha mismatch
    w.unit("nobyte", "RTX-FULL-AGI-META", db_col="")
    text = w.publish()
    assert "%s\tagidock\t%s\t" % (sha(w.b["plain_u"]), w.plain("plain_u")) in text
    assert "%s\tagidock\t%s\t" % (sha(w.b["meta_agi"]), w.plain("meta_agi")) in text
    assert "%s\tagidock\t%s\t" % (sha(w.b["odd_u1"]), w.agi / "qwen_compute/moved/odd.bin") in text
    assert sha(w.b["mism_u"]) not in text and sha(w.b["nobyte"]) not in text
    for n in ("plain_u", "meta_agi", "odd_u1"):
        assert w.refusal(n) is None, n
    for n in ("mism_u", "nobyte"):
        assert "not archived" in w.refusal(n), n


def test_f6_archive_lookup_cli_uses_the_same_lookup(tmp_path, monkeypatch, capsys):
    import io
    w = World(tmp_path, monkeypatch)
    w.unit("plain_u", "ARCHIVED-BOTH", db_col="ax", agi_at="plain", agi_bytes=body("plain_u"))
    w.unit("mism_u", "ARCHIVED-BOTH", db_col="ax", agi_at="plain", agi_bytes=body("mism_x"))
    f = tmp_path / "shas.txt"
    f.write_text("%s\n%s\n%s\n" % (sha(w.b["plain_u"]), sha(w.b["mism_u"]), "e" * 64))
    out = io.StringIO()
    assert AE.archive_lookup_cli(str(f), w.rows, w.lookup, out=out) == 0
    assert out.getvalue() == "%s\t%s\t%d\t%s" % (sha(w.b["plain_u"]), w.plain("plain_u"), len(w.b["plain_u"]), out.getvalue().split("\t")[3])
    err = capsys.readouterr().err
    assert "%s\tsha" % sha(w.b["mism_u"]) in err and "%s\tNOT-IN-INDEX" % ("e" * 64) in err


def test_agidock_lookup_runs_the_shipped_source(tmp_path, monkeypatch):
    """agidock_lookup ships the lookup as source; run it the way agi() would (a shell on the far side), with a cache under the far side's HOME"""
    w = incident_world(tmp_path, monkeypatch)
    home = tmp_path / "agidock-home"
    home.mkdir()

    def runner(cmd, input=None, timeout=None):
        return subprocess.run(["bash", "-c", cmd], input=input, capture_output=True, text=True, timeout=timeout, env=dict(os.environ, HOME=str(home)))
    w.rtx_report()
    text = w.build(lookup=lambda s: AE.agidock_lookup(s, 600, runner=runner))
    assert text.startswith("# archived-bytes-verified ")
    assert "%s\tagidock\t" % sha(w.b["both_ok"]) in text
    assert sha(w.b["sha_bad"]) not in text and sha(w.b["size_bad"]) not in text
    assert (home / ".local/state/ot-archive-verify/sha_cache.json").is_file()

    def failing(cmd, input=None, timeout=None):
        return subprocess.CompletedProcess(cmd, 255, "", "ssh: Could not resolve hostname")
    assert w.build(lookup=lambda s: AE.agidock_lookup(s, 600, runner=failing)).startswith("# archived-bytes-UNVERIFIED")


def test_cache_reverifies_and_notices_vanished_bytes(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    w.unit("u", "ARCHIVED-BOTH", agi_at="plain", agi_bytes=body("u"))
    cp = str(tmp_path / "c.json")
    item = [[str(w.plain("u")), len(w.b["u"]), sha(w.b["u"])]]
    assert AE.verify_bytes(item, cp, BIG, 3600)[0][0] == "ok"
    assert AE.verify_bytes(item, cp, -1, 3600)[0][0] == "ok"               # cached: no hashing needed without budget
    assert AE.verify_bytes(item, cp, -1, 3600, now=time.time() + 7200)[0][0] == "pending"   # past the window, no budget: not listed
    short = [[item[0][0], item[0][1] + 1, item[0][2]]]
    assert AE.verify_bytes(short, cp, -1, 3600)[0][0] == "size"          # a size mismatch is decided without hashing
    os.unlink(item[0][0])
    assert AE.verify_bytes(item, cp, BIG, 3600)[0][0] == "missing"       # a cached sha never outlives the file


def test_cache_expiry_is_staggered(tmp_path, monkeypatch):
    """F8: the reuse window is [0.5, 1] x reverify per key, so a warm-up's entries do not all expire together"""
    w = World(tmp_path, monkeypatch)
    items = []
    for i in range(12):
        n = "s%02d" % i
        w.unit(n, "ARCHIVED-BOTH", agi_at="plain", agi_bytes=body(n), on_host=False)
        items.append([str(w.plain(n)), len(w.b[n]), sha(w.b[n])])
    cp = str(tmp_path / "c.json")
    t0 = time.time()
    assert {r[0] for r in AE.verify_bytes(items, cp, BIG, 1000, now=t0)} == {"ok"}
    at = [r[0] for r in AE.verify_bytes(items, cp, -1, 1000, now=t0 + 750)]
    assert "ok" in at and "pending" in at                                 # some expired, some not
    assert {r[0] for r in AE.verify_bytes(items, cp, -1, 1000, now=t0 + 490)} == {"ok"}


def test_full_refuse_path_refuses_the_meta_only_odb(tmp_path, monkeypatch):
    """ot-delete's refuse() (the guard every delete tool calls) refuses the build-host copy of a counted database whose archive bytes are gone"""
    w = incident_world(tmp_path, monkeypatch)
    w.publish()
    monkeypatch.setenv("OT_GUARD_LEGACY", "0")
    monkeypatch.setattr(G, "live_usage_refusal", lambda t, ptext=None: None)
    monkeypatch.setattr(G, "spool_refusal", lambda t: None)
    monkeypatch.setattr(G, "recent_write_refusal", lambda t: None)
    why = G.refuse(str(w.kit / "meta_only"))
    assert why and "meta_only" in why and "not archived" in why
    assert G.refuse(str(w.kit / "both_ok")) is None                     # verified archive bytes: the same path deletes


def test_rtx_report_line_must_be_an_index_row(tmp_path, monkeypatch):
    """the hub lists an rtx-pro copy only for the very (sha256, rtx_db path, size) of an INDEX row: a report line for another path does not release"""
    w = incident_world(tmp_path, monkeypatch)
    rep = w.rtx_report()
    s = sha(w.b["meta_only"])
    Path(AE.STATE, "rtx_verified_dbs.txt").write_text(rep + "%s\t%s/s81/elsewhere/6_final.odb\t%d\t%d\n" % (s, w.rtx, len(w.b["meta_only"]), time.time()))
    text = w.build()
    assert text.startswith("# archived-bytes-verified ") and s not in text


def test_b1_builder_lists_only_ok_answers(tmp_path, monkeypatch):
    """whatever the lookup answers with a path, only status ok is listed (a pending / sha / none answer never releases)"""
    w = incident_world(tmp_path, monkeypatch)
    w.rtx_report()
    p = str(w.plain("both_ok"))
    for st in ("pending", "sha", "none", "missing"):
        text = w.build(lookup=lambda ss: [[s[0], st, p, int(time.time())] for s in ss])
        assert text.startswith("# archived-bytes-verified ") and "\tagidock\t" not in text, st


# ---- F6 lookup protections (COORD 12-17: each must fail when mutated) -----------------------------------------------------------------------------------
def _outside_world(tmp_path, monkeypatch):
    """a counted unit whose ONLY bytes sit outside the archive root, reachable from inside it only through links / '..'"""
    w = World(tmp_path, monkeypatch)
    w.unit("out_u1", "RTX-FULL-AGI-META", db_col="")
    out = tmp_path / "outside" / "s81" / "out_u1"
    out.mkdir(parents=True)
    (out / "6_final.odb").write_bytes(w.b["out_u1"])
    w.agi.mkdir(parents=True, exist_ok=True)
    return w, out / "6_final.odb"


def _search(w, name, hints=()):
    return [[sha(w.b[name]), len(w.b[name]), list(hints)]]


def test_f6_file_symlink_to_outside_bytes_is_not_a_copy(tmp_path, monkeypatch):
    w, real = _outside_world(tmp_path, monkeypatch)
    link = w.agi / "s81" / "out_u1" / "6_final.odb"
    link.parent.mkdir(parents=True)
    link.symlink_to(real)
    r = w.lookup(_search(w, "out_u1"))[0]
    assert r[1] == "none", r                                  # the walk never offers a symlink as a candidate (lstat + S_ISREG)
    assert w.publish() and sha(w.b["out_u1"]) not in Path(G.ARCHIVED_LIST).read_text()
    assert "not archived" in w.refusal("out_u1")


def test_f6_bytes_check_refuses_a_symlink_itself(tmp_path, monkeypatch):
    """bytes_check alone: a symlink whose own (lstat) size equals the asked size is still not a file, even when its target holds the bytes"""
    w, real = _outside_world(tmp_path, monkeypatch)
    link = tmp_path / "lnk"
    link.symlink_to(real)
    n = os.lstat(link).st_size
    r = AE.bytes_check(str(link), n, sha(w.b["out_u1"]), {}, time.time(), 3600, time.time() + 600)
    assert r[0] == "missing", r
    r = AE.bytes_check(str(link), os.stat(link).st_size, sha(w.b["out_u1"]), {}, time.time(), 3600, time.time() + 600)
    assert r[0] == "missing", r                                 # lstat, not stat: the target's size does not make it a file


def test_f6_dir_symlink_is_not_walked(tmp_path, monkeypatch):
    w, real = _outside_world(tmp_path, monkeypatch)
    (w.agi / "s81").mkdir(parents=True, exist_ok=True)
    (w.agi / "s81" / "linked").symlink_to(real.parent, target_is_directory=True)
    r = w.lookup(_search(w, "out_u1"))[0]
    assert r[1] == "none", r
    w.publish()
    assert sha(w.b["out_u1"]) not in Path(G.ARCHIVED_LIST).read_text() and "not archived" in w.refusal("out_u1")


def test_f6_fifo_is_not_a_candidate(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    (w.agi / "s81" / "u").mkdir(parents=True)
    os.mkfifo(w.agi / "s81" / "u" / "6_final.odb")
    r = w.lookup([[sha(b""), 0, []]])[0]                       # a FIFO's size is 0: only the regular-file test keeps it out
    assert r[1] == "none", r


def test_f6_dotdot_hint_outside_root_is_not_released(tmp_path, monkeypatch):
    w, real = _outside_world(tmp_path, monkeypatch)
    hint = str(w.agi) + "/../../outside/s81/out_u1/6_final.odb"
    assert os.path.isfile(hint)
    r = w.lookup(_search(w, "out_u1", [hint]))[0]
    assert r[1] == "none", r                                    # a hint orders candidates, it never adds one
    w.rtx_report()
    text = w.build(lookup=lambda ss: [[s[0], "ok", hint, int(time.time())] for s in ss])
    assert sha(w.b["out_u1"]) not in text                        # the hub lists only normalised paths under the archive root
    w.install(text)
    assert "not archived" in w.refusal("out_u1")


def test_f6_normalised_outside_paths_are_not_released(tmp_path, monkeypatch):
    w, real = _outside_world(tmp_path, monkeypatch)
    w.rtx_report()
    for path in (str(real), str(w.agi) + "-evil/6_final.odb"):
        text = w.build(lookup=lambda ss: [[s[0], "ok", path, int(time.time())] for s in ss])
        assert sha(w.b["out_u1"]) not in text, path
        w.install(text)
        assert "not archived" in w.refusal("out_u1"), path


def test_f6_real_file_and_hard_link_inside_root_release(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    w.unit("hard_u", "RTX-FULL-AGI-META", db_col="", agi_at="plain", agi_bytes=body("hard_u"))
    w.unit("hard_v", "RTX-FULL-AGI-META", db_col="", agi_at="plain", agi_bytes=body("hard_v"))
    lnk = w.agi / "hbm" / "moved" / "6_final.odb"
    lnk.parent.mkdir(parents=True)
    os.link(w.plain("hard_v"), lnk)
    w.plain("hard_v").unlink()                                   # only the hard link (a regular file) is left
    text = w.publish()
    assert "%s\tagidock\t%s\t" % (sha(w.b["hard_u"]), w.plain("hard_u")) in text
    assert "%s\tagidock\t%s\t" % (sha(w.b["hard_v"]), lnk) in text
    assert w.refusal("hard_u") is None and w.refusal("hard_v") is None


# ---- future-dated rows (row_fresh lower bound, guard row lower bound) -----------------------------------------------------------------------------------
def test_future_dated_rows_are_not_released(tmp_path, monkeypatch):
    w = incident_world(tmp_path, monkeypatch)
    rep = w.rtx_report()
    s = sha(w.b["rtx_ok"])
    fut = int(time.time() + 7200)
    Path(AE.STATE, "rtx_verified_dbs.txt").write_text(
        "".join(l if not l.startswith(s) else "\t".join(l.split("\t")[:3] + ["%d\n" % fut]) for l in rep.splitlines(True)))
    text = w.build()
    assert text.startswith("# archived-bytes-verified ") and s not in text          # builder: rtx row seen in the future
    text = w.build(lookup=lambda ss: [[x[0], "ok", str(w.plain("both_ok")), fut] for x in ss])
    assert sha(w.b["both_ok"]) not in text                                           # builder: agidock answer seen in the future
    w.publish()
    good = Path(G.ARCHIVED_LIST).read_text()
    b = sha(w.b["both_ok"])
    assert b in good and w.refusal("both_ok") is None
    Path(G.ARCHIVED_LIST).write_text("".join(l if not l.startswith(b) else "\t".join(l.split("\t")[:4] + ["%d\n" % fut]) for l in good.splitlines(True)))
    assert "not archived" in w.refusal("both_ok")                                    # guard: row dated in the future


# ---- DB-ZST (PR A): why ot_delete_guard needs no line ---------------------------------------------------------------------------------------------------
# The guard hashes only the PLAIN *.odb files of a build host and compares the sha with archived_dbs.txt.  That list is built by auto_export.archive_lookup, which now
# finds an archive copy stored as NAME.odb.zst by its DECOMPRESSED size and sha256.  So the plain sha lands in the list and the guard's rule is unchanged.
def _zst_world(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    for n in ("z_ok", "z_other", "z_broken", "z_gone"):
        w.unit(n, "ARCHIVED-BOTH")                                                                          # db column: the plain path; nothing written there
    for n, data in (("z_ok", w.b["z_ok"]), ("z_other", body("z_othex"))):                                  # z_other: a valid .zst of other bytes, same plain size
        p = Path(str(w.plain(n)) + ".zst"); p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(subprocess.run(["zstd", "-q", "-c"], input=data, capture_output=True).stdout)
    p = Path(str(w.plain("z_broken")) + ".zst"); p.parent.mkdir(parents=True, exist_ok=True)
    full = subprocess.run(["zstd", "-q", "-c"], input=w.b["z_broken"], capture_output=True).stdout
    p.write_bytes(full[:len(full) // 2])                                                                  # truncated
    return w


def test_a_database_archived_only_as_zst_releases_the_plain_file_with_that_sha(tmp_path, monkeypatch):
    w = _zst_world(tmp_path, monkeypatch)
    assert len(body("z_othex")) == len(w.b["z_other"])
    text = w.publish(rtx_report=True)
    assert "%s\tagidock\t%s.zst\t" % (sha(w.b["z_ok"]), w.plain("z_ok")) in text                    # the list carries the PLAIN sha, the .zst path
    assert w.refusal("z_ok") is None                                                                # the plain host file with that sha is allowed


def test_a_zst_of_other_bytes_a_broken_zst_or_no_copy_keeps_the_host_file_refused(tmp_path, monkeypatch):
    w = _zst_world(tmp_path, monkeypatch)
    text = w.publish(rtx_report=True)
    for n in ("z_other", "z_broken", "z_gone"):
        assert sha(w.b[n]) not in text, n
        why = w.refusal(n)
        assert why and "not archived" in why, n
