"""SPEED 12-26: the once-over-the-text retention scan and the forked readers name exactly what the line-by-line scan named."""
import importlib.util
import os
import random
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ot_autoclean_speed", HERE / "ot_autoclean.py")
A = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = A
spec.loader.exec_module(A)
RETAIN_STRONG, RETAIN_WEAK, PATH_RE, REL_RE, BARE_RE = A.RETAIN_STRONG, A.RETAIN_WEAK, A.PATH_RE, A.REL_RE, A.BARE_RE
RETAIN_NEAR, RETAIN_NEAR_BARE, RETAIN_NEAR_WEAK, RETAIN_NOTE_LEN = A.RETAIN_NEAR, A.RETAIN_NEAR_BARE, A.RETAIN_NEAR_WEAK, A.RETAIN_NOTE_LEN
RETAIN_WEAK_DAYS, RETAIN_GENERIC = A.RETAIN_WEAK_DAYS, A.RETAIN_GENERIC


# the line-by-line scan this replaced, verbatim (the reference)
def ref_retention_lines(text, mtime, now, out, dated=False):
    """collect references next to a retention word into out.  Next to = within RETAIN_NEAR chars on the line, or a short line (a note of its own) above or below."""
    lines = text.split("\n")
    stamp = mtime
    n = len(lines)
    strong = [[m.start() for m in RETAIN_STRONG.finditer(x)] for x in lines]
    weak = [[m.start() for m in RETAIN_WEAK.finditer(x)] for x in lines]
    for i, ln in enumerate(lines):
        if dated:
            m = re.match(r"- (20\d\d-\d\d-\d\d \d\d:\d\d)", ln)
            if m:
                try:
                    stamp = time.mktime(time.strptime(m.group(1), "%Y-%m-%d %H:%M"))
                except ValueError:
                    pass
        wk_ok = now - stamp < RETAIN_WEAK_DAYS * 86400
        nb_s = any(strong[j] and len(lines[j]) < RETAIN_NOTE_LEN for j in (i - 1, i + 1) if 0 <= j < n)
        nb_w = wk_ok and any(weak[j] and len(lines[j]) < RETAIN_NOTE_LEN for j in (i - 1, i + 1) if 0 <= j < n)
        if not (strong[i] or weak[i] or nb_s or nb_w):
            continue
        def kind(m, near_s, near_w):
            a, b = m.start(), m.end()
            if nb_s or any(a - near_s <= p <= b + near_s for p in strong[i]):
                return "s"
            if nb_w or (wk_ok and any(a - near_w <= p <= b + near_w for p in weak[i])):
                return "w"
            return ""
        hit = False
        for m in PATH_RE.finditer(ln):
            k = kind(m, RETAIN_NEAR, RETAIN_NEAR_WEAK)
            if k:
                out[k + "_abs"].add(os.path.normpath(m.group(0).rstrip(".:")))
                hit = True
        for m in REL_RE.finditer(ln):
            if ln[max(0, m.start() - 1)] == "/" or m.group(0).startswith("/"):
                continue
            k = kind(m, RETAIN_NEAR, RETAIN_NEAR_WEAK)
            if k:
                t = m.group(0).strip(".:").rstrip("/")
                out[k + "_rel"].add(t)
                if t.count("/") >= 2:      # a host glued to the path, "E4scratch2/lane/kit": the name without its first part counts too
                    out[k + "_rel"].add(t.split("/", 1)[1])
                hit = True
        for m in BARE_RE.finditer(ln):
            b = m.group(0).strip(".:")
            if len(b) >= 8 and re.search(r"[-_0-9]", b) and b not in RETAIN_GENERIC:
                k = kind(m, RETAIN_NEAR_BARE, RETAIN_NEAR_WEAK)
                if k:
                    out[k + "_bare"].add(b)
                    hit = True
        out["lines"] += hit


WORDS = ["keep", "KEPT", "evidence", "do not delete", "don't prune", "debugging", "still need", "base", "live", "pending", "keeper",
         "database", "see", "the", "x" * 120, "y" * 320, "z " * 400, "/srv/opentallas-scratch2/claude/LANE/kit_a1:", "lane-x/kit_v3_w7r",
         "scratch2/lane/kit_q9", "kit_w32_n8", "claude", "results", "- 2026-12-01 10:00", "- 2026-99-01 10:00", "- 2026-12-25 23:59", ""]


def text(rng):
    lines = []
    for _ in range(rng.randrange(0, 30)):
        ln = " ".join(rng.choice(WORDS) for _ in range(rng.choice([0, 1, 1, 2, 3, 6])))
        lines.append(ln)
    return "\n".join(lines) + rng.choice(["", "\n"])


def empty():
    return A._retention_empty()


def test_same_names_as_the_line_by_line_scan():
    rng = random.Random(1226)
    now = time.mktime((2026, 12, 26, 12, 0, 0, 0, 0, -1))
    named = 0
    for _ in range(6000):
        t, dated = text(rng), rng.random() < 0.5
        mtime = now - rng.choice([0, 3, 6.99, 7.01, 30]) * 86400
        want, got = empty(), empty()
        ref_retention_lines(t, mtime, now, want, dated)
        A.retention_lines(t, mtime, now, got, dated)
        assert got == want, (dated, mtime, t)
        named += bool(want["s_bare"] or want["w_rel"] or want["s_abs"])
    assert named > 1000      # the corpus does name things


def test_forked_readers_name_what_one_process_names(tmp_path, monkeypatch):
    rng = random.Random(7)
    for i in range(1300):
        p = tmp_path / "lanes" / f"d{i % 7}" / f"n{i}.{rng.choice(['md', 'json', 'log', 'bin'])}"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text(rng))
    (tmp_path / "handoff").mkdir()
    (tmp_path / "handoff" / "h.md").write_text("keep lane-x/kit_v3_w7r_control_name\n")
    now = time.time()
    rows = ["/srv/opentallas-scratch2/claude/lane-long-name/kit"]
    monkeypatch.setattr(A, "RETAIN_MIN_LINES", 1)
    monkeypatch.setattr(A, "RETAIN_CONTROL", "/srv/x/lane-x/kit_v3_w7r_control_name")
    monkeypatch.setenv("OT_AUTOCLEAN_JOBS", "1")
    one = A.read_retention(str(tmp_path), now), A.read_named(str(tmp_path), rows)
    monkeypatch.setenv("OT_AUTOCLEAN_JOBS", "4")
    assert len(list(A._chunks(str(tmp_path), A._note_files(str(tmp_path))))) > 1
    assert (A.read_retention(str(tmp_path), now), A.read_named(str(tmp_path), rows)) == one
    assert one[0]["files"] > 500 and one[1]
