"""KIT-OPS-6 11-14 (COORD item 10, TYPE-HDEPC): a hard core's lef / lib a kit takes must be the SIGNED view, by sha.
hd_host_e kits since 11-13 16:32 timed against results/head_he_epc_h2_1110/ot_s81hd_he_epc_tt.lib (sha 8aad87, the 11-10 build): the plan binds a
core's lib / lef by PATH under the die src, nothing compared the bytes with the signed record's view (f663e3, setup arcs ~220 ps apart).
check(core, resolve, expected): expected = {module: {"_tt.lib": sha256, "_ff.lib": ..., ".lef": ...}} (the signed views;
tools/autopilot/core_view_audit.py writes it from the signed export index) plus the plan core's own optional lib_sha256 / lef_sha256.
A declared sha that the resolved file does not have raises STALE-CORE-VIEW (fail closed, naming module, path, both shas).
No expected table and no plan sha = unchanged.  Table from env OT_SIGNED_VIEW_SHA (JSON file)."""
import hashlib
import json
import os


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def load_expected(path=None):
    path = path or os.environ.get("OT_SIGNED_VIEW_SHA")
    if not path:
        return {}
    return json.loads(open(path).read())


def check(core, resolve, expected=None):
    """-> list of (kind, path, kit_sha, signed_sha) mismatches (empty = ok); raises nothing.
    VIEWSHA 12-30 (signed_view_gate.py): a sha under "revoked_views" is refused whatever the plan says; a module with no signed entry but a
    "stage1_views" entry takes only that view, and only in a declared stage-1 run ($OT_STAGE1_VIEWS=1)."""
    import signed_view_gate as SVG
    table = expected or {}
    m = core.get("module")
    got_sha = {}
    for kind, ext in (("lef", ".lef"), ("lib", "_tt.lib")):
        if core.get(kind) and m in table:
            try:
                got_sha[ext] = sha256_file(resolve(core[kind]))
            except OSError:
                pass
    exp = SVG.view_set(table.get(m), got_sha)
    revoked = SVG.revocations(os.environ.get("OT_REPO_ROOT"), SVG.TOOL_ROOT, tables=[table]).get(m, {})
    s1 = (table.get("stage1_views") or {}).get(m)
    bad = []
    for kind, ext in (("lef", ".lef"), ("lib", "_tt.lib")):
        want = core.get(f"{kind}_sha256") or exp.get(ext)
        if not core.get(kind) or not (want or revoked or s1):
            continue
        p = resolve(core[kind])
        got = sha256_file(p)
        if got in revoked:
            bad.append((kind, str(p), got, f"REVOKED: {revoked[got]}"))
            continue
        if ext not in exp and s1:
            ok = SVG.pinned(s1, ext, ("class", "provenance", "owed"))
            if not SVG.stage1_declared():
                bad.append((kind, str(p), got, "no signed view (stage-1 views need a declared stage-1 run)"))
                continue
            if got not in ok:
                bad.append((kind, str(p), got, ok[0] if ok else "no usable stage-1 entry"))
                continue
        if want and got != want:
            bad.append((kind, str(p), got, want))
    return bad


def gate(core, resolve, expected=None):
    bad = check(core, resolve, expected)
    if bad:
        raise ValueError("STALE-CORE-VIEW " + core.get("module", "?") + ": " + "; ".join(
            f"{k} {p} sha {g[:12]} " + (f"!= signed {w[:12]}" if " " not in w else w) for k, p, g, w in bad))
