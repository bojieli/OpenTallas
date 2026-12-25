import hashlib, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import halo_check as H
import plan_gate_pre as G
T = "kv3_hub_Ei"; SHA = H.EXEMPT[T]["db_sha256"]
def P(t, v): return {"name": "qwen_kvsys", "partition_types": {t: {"clock": {"die_bays_macro_halo_um": v}, "hard_cores": [{}]}}}
def gate(tmp, plan, built=None):
    p = tmp / "plan.json"; p.write_text(json.dumps(plan))
    bp = None
    if built is not None:
        bp = tmp / "built.json"; bp.write_text(json.dumps(built))
    return G.check_kvhalo(str(p), built_path=str(bp) if bp else None)
def test_exempt_sha_passes(tmp_path): assert gate(tmp_path, P(T, 2.0), {T: SHA}) == []
def test_other_sha_same_type_fails(tmp_path):
    f = gate(tmp_path, P(T, 2.0), {T: "0" * 64}); assert f and f[0].startswith("FAIL KVHALO " + T)
def test_absent_file_fails(tmp_path):
    f = gate(tmp_path, P(T, 2.0)); assert f and f[0].startswith("FAIL KVHALO " + T)
def test_unreadable_file_fails(tmp_path):
    p = tmp_path / "plan.json"; p.write_text(json.dumps(P(T, 2.0))); b = tmp_path / "b.json"; b.write_text("not json")
    assert G.check_kvhalo(str(p), built_path=str(b))
def test_missing_type_in_file_fails(tmp_path):
    assert gate(tmp_path, P(T, 2.0), {"kv3_hgi_v8": SHA})
def test_unlisted_type_fails(tmp_path):
    assert gate(tmp_path, P("kv3_other", 2.0), {"kv3_other": SHA})
def test_value_must_equal_measured(tmp_path):
    assert gate(tmp_path, P(T, 3.0), {T: SHA}) and gate(tmp_path, P(T, 4.0), {T: SHA}) == []
def test_new_build_at_4_passes_without_file(tmp_path):
    assert gate(tmp_path, P("kv3_other", 4.0)) == []
def test_write_built_hashes_the_bytes(tmp_path):
    db = tmp_path / "x.odb"; db.write_bytes(b"abc" * 1000)
    rec = H.write_built(tmp_path / "o.json", [(T, db)])
    assert rec[T] == hashlib.sha256(b"abc" * 1000).hexdigest() and H.load_built(tmp_path / "o.json") == rec


# ---- PR-REVIEW-4 (#1152 review): the 8 green mutants of the exemption's own comparisons ----
import os, subprocess
TABLE = {   # independent copy of the measured table (DIE-KV h21/halo/out): a typo in halo_check.EXEMPT must turn this red
    "kv3_hgi_v1__cl141fc26e": "0f4e2d8f26d0a3215c8d70b42c02ba21058738e3a5451c5de4ccb93cfc3bc355",
    "kv3_hgi_v1__cl42bc8b12": "d0e1a09935f7cd02424bb070dc23d0e19c0df913a0a0973d367ed7ef4ff68840",
    "kv3_hgi_v8": "ffb770b4c9835a66c2dfda58f69c2655d157cd8769cdf5a4f2c5c780a527f97e",
    "kv3_hub_Ei": "19bb0b151d7ffaced6a10ee20239e6a8ce2559b0ac6500ce457de97d85c68aac",
}
HERE = Path(__file__).resolve().parent


def test_m1_listed_type_without_key_fails_not_raises(tmp_path):      # `v is not None` removed -> TypeError(float(None))
    p = {"name": "qwen_kvsys", "partition_types": {T: {"clock": {}, "hard_cores": [{}]}}}
    f = gate(tmp_path, p, {T: SHA})
    assert f and f[0].startswith("FAIL KVHALO " + T)
    assert H.exempt_ok(T, None, {T: SHA}, H.EXEMPT) is False


def test_m2_tolerance_is_tight(tmp_path):                            # tolerance 1e-9 -> 1.0 would accept 2.5
    for v in (2.5, 1.5, 2.0001, 1.999):
        assert gate(tmp_path, P(T, v), {T: SHA}), v
    assert gate(tmp_path, P(T, 2.0), {T: SHA}) == []


def test_m3_unlisted_type_is_not_judged_against_first_entry(tmp_path):   # .get(tn) or next(iter(exempt.values()))
    first = next(iter(H.EXEMPT.values()))
    assert H.exempt_ok("kv3_unlisted", first["halo_um"], {"kv3_unlisted": first["db_sha256"]}, H.EXEMPT) is False
    assert gate(tmp_path, P("kv3_unlisted", first["halo_um"]), {"kv3_unlisted": first["db_sha256"]})


def test_m4_write_built_hashes_the_whole_file(tmp_path):             # only the first 16 MiB hashed
    a, b = tmp_path / "a.odb", tmp_path / "b.odb"
    head = b"x" * (1 << 24)
    a.write_bytes(head + b"tail-A" * 10); b.write_bytes(head + b"tail-B" * 10)
    rec = H.write_built(tmp_path / "o.json", [("ta", a), ("tb", b)])
    assert rec["ta"] != rec["tb"]
    assert rec["ta"] == hashlib.sha256(a.read_bytes()).hexdigest()


def test_m5_table_matches_the_measured_values_and_each_entry_exempts():   # sha typo / halo_um 2.0 -> 3.0 in any entry
    assert {k: v["db_sha256"] for k, v in H.EXEMPT.items()} == TABLE
    assert all(v["halo_um"] == 2.0 for v in H.EXEMPT.values())
    for tn, sha in TABLE.items():
        assert H.exempt_ok(tn, 2.0, {tn: sha}, H.EXEMPT) is True
        assert H.exempt_ok(tn, 2.0, {tn: sha[:-1] + ("0" if sha[-1] != "0" else "1")}, H.EXEMPT) is False


def test_m5b_every_table_entry_passes_the_gate(tmp_path):
    for tn, sha in TABLE.items():
        assert gate(tmp_path, P(tn, 2.0), {tn: sha}) == [], tn


def test_m6_non_dict_built_json_is_no_file(tmp_path):                # list returned un-coerced
    for body in ("[1, 2]", '"abc"', "null", "3"):
        b = tmp_path / "b.json"; b.write_text(body)
        assert H.load_built(b) is None, body
        assert gate(tmp_path, P(T, 2.0), None) and G.check_kvhalo(str(tmp_path / "plan.json"), built_path=str(b))


def _cli(tmp_path, built, env_built=True):
    p = tmp_path / "plan.json"; p.write_text(json.dumps(P(T, 2.0)))
    env = {k: v for k, v in os.environ.items() if k != "OT_KVHALO_BUILT"}
    if built is not None and env_built:
        b = tmp_path / "b.json"; b.write_text(json.dumps(built)); env["OT_KVHALO_BUILT"] = str(b)
    return subprocess.run([sys.executable, "-I", str(HERE / "halo_check.py"), str(p)], capture_output=True, text=True, env=env, cwd=str(tmp_path))


def test_m7_cli_reads_env_ot_kvhalo_built(tmp_path):                 # main(): built=load_built(os.environ[...]) dropped
    ok = _cli(tmp_path, {T: SHA}); assert ok.returncode == 0 and "HALO-CHECK PASS" in ok.stdout
    no = _cli(tmp_path, {T: SHA}, env_built=False); assert no.returncode == 1 and "HALO-CHECK FAIL" in no.stdout
    bad = _cli(tmp_path, {T: "0" * 64}); assert bad.returncode == 1


def test_m8_cli_write_built_writes_the_sha(tmp_path):                # the --write-built CLI path the kit's PR wires
    db = tmp_path / "x.odb"; db.write_bytes(b"db-bytes")
    r = subprocess.run([sys.executable, "-I", str(HERE / "halo_check.py"), "--write-built", str(tmp_path / "o.json"), f"{T}={db}"],
                       capture_output=True, text=True, cwd=str(tmp_path))
    assert r.returncode == 0 and json.loads((tmp_path / "o.json").read_text()) == {T: hashlib.sha256(b"db-bytes").hexdigest()}


# ---- KV-DIE-KIT 12-24: a stale halo_check.py (no load_built) earlier on sys.path / already imported must not win over the tool's own ----
STALE = 'HALO_UM = 4.0\nKEY = "die_bays_macro_halo_um"\nSTALE = True\ndef is_kv_plan(plan, path=""): return True\ndef check(plan, halo=4.0, rx=".", built=None): return 0, [("x", 2.0)], []\ndef line(*a, **k): return "stale"\n'


def test_stale_halo_check_first_on_sys_path_does_not_win(tmp_path, monkeypatch):
    stale = tmp_path / "stale"; stale.mkdir(); (stale / "halo_check.py").write_text(STALE)
    monkeypatch.syspath_prepend(str(stale))
    monkeypatch.delitem(sys.modules, "halo_check", raising=False)
    import importlib; sm = importlib.import_module("halo_check"); assert getattr(sm, "STALE", False)       # the stale copy IS the one importable by name
    assert gate(tmp_path, P(T, 2.0), {T: SHA}) == []                                                      # the tool still judges with its own load_built / EXEMPT
    f = gate(tmp_path, P("kv3_other", 2.0), {"kv3_other": SHA})
    assert f and f[0].startswith("FAIL KVHALO kv3_other") and "halo_check.py]" in f[-1] and str(stale) not in f[-1]
    assert str(Path(H.__file__).resolve()) in f[-1]                                                       # the file actually used is printed


def test_own_module_is_the_file_next_to_plan_gate_pre():
    assert G._halo_check_module().FILE_USED == str(Path(G.__file__).resolve().parent / "halo_check.py")
