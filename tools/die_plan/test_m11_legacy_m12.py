"""Exercise the writer with the real legacy KV row and disposable synthetic M9/M11 kit evidence."""
import shutil
import pytest

from test_m11_exception import env, H, X, BUILD, refused
from test_m11_exception_provisional import prov, grants, addp, last, strike

PIN = "ffb770b4c9835a66c2dfda58f69c2655d157cd8769cdf5a4f2c5c780a527f97e"
ARM, TYPE = "v8m11", "kv3_hgi_v8"
FLAGS = ("--legacy-m12-sha256", PIN, "--die", "KV")


@pytest.fixture
def pair(prov):
    root, m11, m9, exc = prov
    arm = root / ARM / "gen" / TYPE
    arm.parent.mkdir(parents=True)
    m11.rename(arm)
    other = m9.rename(m9.with_name(TYPE))
    exc.with_name("OLD-STACK.tsv").write_text(f"{PIN}\tKV\t{TYPE}\tM12\n")
    return arm, other, exc


def run(pair, *extra, flags=FLAGS, unit=ARM, write=False, **kw):
    return addp(*pair, *flags, *extra, unit=unit, write=write, **kw)


def preview(pair, capsys):
    assert run(pair) == 0, capsys.readouterr().err
    f = pair[2].with_name("preview")
    f.write_text(capsys.readouterr().out)
    return f


def test_exact_dry_row_and_one_arm_lease(pair, capsys, monkeypatch):
    arm, other, exc = pair
    before = exc.read_bytes()
    assert grants(arm, exc) is None
    refused(capsys, "DUP", run(pair, flags=()))
    t = int(X._now())
    monkeypatch.setattr(X, "_now", lambda: t)
    f = preview(pair, capsys)
    assert exc.read_bytes() == before
    monkeypatch.setattr(X, "_now", lambda: t + 500)
    assert run(pair, "--reviewed-row", str(f), write=True) == 0
    assert exc.read_bytes() == before + f.read_bytes().removeprefix(b"DRY-RUN ")
    row = last(exc)
    assert row[0:2] == [ARM, "M11"] and row[4:] == [X.PROVISIONAL_COUNTED, "KV", "-"]
    assert PIN in row[2] and grants(arm, exc, t + 500)
    assert grants(arm, exc, t + 48 * 3600 + 1) is None
    assert not H.refusal(str(arm), BUILD, env={})
    sibling = arm.parents[2] / "different" / "gen" / TYPE
    shutil.copytree(arm, sibling)
    assert grants(sibling, exc) is None and H.refusal(str(sibling), BUILD, env={}).startswith("HELD")
    refused(capsys, "DUP", run(pair))
    assert strike(exc, ARM, "abandoned", "--write") == 0
    assert grants(arm, exc) is None
    refused(capsys, "DUP", run(pair))


@pytest.mark.parametrize("what", ["prefix", "wrongsha", "wrongdie", "wronglayer", "wrongdb", "notcounted",
                                  "duplicate", "bound", "otherarm", "othertype", "arm", "oldstack", "ambiguous", "missing"])
def test_history_collision(pair, capsys, what):
    _, _, exc = pair
    stack = exc.with_name("OLD-STACK.tsv")
    old = next(x for x in exc.read_text().splitlines() if x.startswith(TYPE+"\t"))
    cols = old.split("\t")
    flags = FLAGS
    if what == "prefix":
        flags = ("--legacy-m12-sha256", PIN[:12], "--die", "KV")
    if what == "wrongsha":
        flags = ("--legacy-m12-sha256", PIN[:-1]+"0", "--die", "KV")
    if what == "wrongdie":
        flags = ("--legacy-m12-sha256", PIN)
    if what == "wronglayer":
        cols[1] = "M11"
    if what == "wrongdb":
        cols[6] = "a"*12
    if what == "notcounted":
        cols[4] = "arm (not counted)"
    if what == "bound":
        cols[2] += " [bind kit=/a/gen/k sha=" + "f"*64 + "]"
    exc.write_text(exc.read_text().replace(old, "\t".join(cols)))
    if what in ("arm", "duplicate", "otherarm", "othertype"):
        r = old if what == "duplicate" else old.replace(TYPE, ARM)
        if what == "otherarm":
            r = f"otherarm\tM11\t[bind kit=/otherarm/gen/{TYPE} sha={'f'*64}]\to\t{X.STRUCK_COUNTED}\tKV\t-"
        if what == "othertype":
            r = f"othertype\tM11\t[bind kit=/{ARM}/gen/othertype sha={'f'*64}]\to\t{X.STRUCK_COUNTED}\tKV\t-"
        exc.write_text(exc.read_text() + "\n" + r + "\n")
    if what == "oldstack":
        stack.write_text(stack.read_text().replace("M12", "M11"))
    if what == "ambiguous":
        stack.write_text(stack.read_text()*2)
    if what == "missing":
        stack.unlink()
    before = exc.read_bytes()
    assert run(pair, flags=flags) == 2 and exc.read_bytes() == before


@pytest.mark.parametrize("what", ["expired", "extended", "row", "source", "no_preview", "no_db", "type", "owner", "different_type"])
def test_no_unreviewed_or_invalid_write(pair, capsys, what, monkeypatch):
    arm, m9, exc = pair
    before = exc.read_bytes()
    f = preview(pair, capsys)
    args = ["--reviewed-row", str(f)]
    kw = {}
    if what in ("expired", "extended"):
        t = X._now() + (200000 if what == "expired" else -200000)
        monkeypatch.setattr(X, "_now", lambda: t)
    if what == "row":
        f.write_text(f.read_text().replace("COORD-12-17", "COORD-12-19"))
    if what == "source":
        (m9 / "macro_place.tcl").write_text("changed")
    if what == "no_preview":
        args = []
    if what == "no_db":
        args += ["--db", PIN[:12]]
    if what == "type":
        kw["unit"] = TYPE
    if what == "owner":
        kw["ref"] = "OWNER 12-19"
    if what == "different_type":
        pair = arm, m9.rename(m9.with_name("different")), exc
        refused(capsys, "LEGACY", run(pair))
    assert run(pair, *args, write=True, **kw) == 2
    assert exc.read_bytes() == before

def test_diagnostic_markers_survive_staging(pair, capsys):
    # The exception is needed before stack13_postgen checks PDN reservations.
    arm, _, exc = pair
    markers = [arm / name for name in ("LAYER_PROBE", "DO_NOT_COUNT")]
    for f in markers:
        f.write_text("probe")
    assert grants(arm, exc) is None
    f = preview(pair, capsys)
    assert run(pair, "--reviewed-row", str(f), write=True) == 0
    assert grants(arm, exc)["counted"] == X.PROVISIONAL_COUNTED
    assert all(m.read_text() == "probe" for m in markers)


def test_history_change_invalidates_review(pair, capsys):
    _, _, exc = pair
    f = preview(pair, capsys)
    exc.write_text(exc.read_text().replace("KV-DISPATCH", "new-owner"))
    before = exc.read_bytes()
    refused(capsys, "LEGACY", run(pair, "--reviewed-row", str(f), write=True))
    assert exc.read_bytes() == before


def test_cross_type_spent_placement_stays_blocked(pair, capsys):
    arm, _, exc = pair
    import hashlib
    sha = hashlib.sha256((arm / "macro_place.tcl").read_bytes()).hexdigest()
    with exc.open("a") as out:
        out.write(f"otherarm\tM11\t[bind kit=/a/gen/other sha={sha}]\to\t{X.STRUCK_COUNTED}\tKV\t-\n")
    assert "same macro_place" in refused(capsys, "DUP", run(pair))
