"""COORD 12-23: ot-run cut the route_bind request to the class value (44 GB, earlier 38) while route_bind demanded 54 GB for a larger database and refused;
every lane worked around it with OT_MEM_FORCE.  One formula (tools/die_plan/route_bind_need.py) now feeds both: a request that ot-run cuts must still
satisfy route_bind's own check (Session.fits) for every size."""
import os, pathlib, sys, tempfile

H = pathlib.Path(__file__).parent
sys.path.insert(0, str(H))
sys.path.insert(0, str(H.parent / "die_plan"))
import ot_mem_guard as G
import route_bind as RB
import route_bind_need as RBN

T = {"route_bind.py:check": dict(peak_gb=43.5, n=66, suggest_gb=55)}
SIZES_MB = (20, 130, 300, 524, 1000, 1094, 1500, 1900, 2000, 3600)


def odb(mb):
    f = tempfile.NamedTemporaryFile(suffix=".odb", delete=False)
    f.truncate(int(mb * 1e6)); f.close()
    return f.name


def words(path):
    return ["python3", "-I", "/rt/tools/die_plan/route_bind.py", "check", "--odb", path, "--image", "x"]


def test_route_bind_uses_the_shared_table():
    assert RB.NEED is RBN.NEED and RB.need_gb is RBN.need_gb


def test_a_cut_request_still_satisfies_route_bind_fits_small_524mb_and_1_5gb():
    for mb in SIZES_MB:
        path = odb(mb)
        size = os.path.getsize(path)
        mem, msg = G.check(words(path), 136 if mb < 3000 else 400, env={}, table=T)
        # Session.fits refuses when need_gb(kind, size) > session mem, for each session kind
        for kind in ("digest", "check_drc", "iter0"):
            assert RB.need_gb(kind, size) <= mem, (mb, kind, mem, msg)
        assert mem >= RBN.demand_gb(size), (mb, mem)
        os.unlink(path)


def test_the_three_named_sizes_are_lowered_not_left_alone():
    for mb, want in ((20, 13), (524, 38), (1500, 44)):
        path = odb(mb)
        mem, msg = G.check(words(path), 136, env={}, table=T)
        assert mem == want and msg.startswith("MEM-GUARD"), (mb, mem, msg)
        os.unlink(path)


def test_the_1094mb_database_is_not_cut_below_its_demand(tmp_path=None):
    path = odb(1094)                  # cl18eece69: route_bind demands 42 (12-24: 1.15 x the measured peak), the class value was 44
    mem, msg = G.check(words(path), 136, env={}, table=T)
    assert mem == 44 and mem >= RBN.demand_gb(os.path.getsize(path))          # class value 44 over the demand of 42: never below the demand
    os.unlink(path)


def test_request_below_the_demand_warns_and_is_kept():
    path = odb(1094)
    mem, msg = G.check(words(path), 38, env={}, table=T)
    assert mem == 38 and msg.startswith("MEM-WARN") and "route_bind's own demand of 42" in msg
    os.unlink(path)


def test_demand_module_missing_means_no_lowering(monkeypatch):
    monkeypatch.setattr(G, "route_bind_demand", lambda mb: None)
    path = odb(1094)
    mem, msg = G.check(words(path), 136, env={}, table=T)
    assert mem == 136 and "NOT lowered" in msg
    os.unlink(path)
