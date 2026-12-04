"""physio.py -- request / response JSON of the physical (congestion + DRC) loop (lane PHYSLOOP, INTERFACE.md v1).

Stdlib only.  Adapters under tools/physloop/actions/ import it:

    import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
    import physio as P
    req = P.load_request(path)                      # validated physloop.request.v1
    resp = P.new_response(req)
    P.add_result(resp, "p001", "APPLIED", tool={"path": ..., "args": [...]}, abs={"cell_pad": 2})
    P.add_result(resp, "p002", "REFUSED", reason="TAKES-SPACE", violations=[...])
    P.add_output(resp, path, sha_before, sha_after)
    P.set_verify(resp, "grt_probe", "<ONE shell command that prints AUTOLOOP_KIT <host> <dir>>")
    P.write_response(resp, outdir)                  # outdir/phys_response.json
    sys.exit(P.exit_code(resp))                     # 0 all applied/already, 3 some refused
"""
import hashlib
import json
import os
import socket

REQUEST_SCHEMA = "physloop.request.v1"
RESPONSE_SCHEMA = "physloop.response.v1"
CONG_CLASSES = ("CONG-CHANNEL", "CONG-PINFACE", "CONG-MACROEDGE", "CONG-DIEWIDE")
DRC_CLASSES = ("DRC-VIEW-PIN", "DRC-SEAM", "DRC-PG", "DRC-RESIDUAL", "DRC-ROUTER-ABORT", "DRC-MASS")
UNCLASSIFIED = "UNCLASSIFIED"
CLASSES = CONG_CLASSES + DRC_CLASSES + (UNCLASSIFIED,)
STATUSES = ("APPLIED", "ALREADY", "REFUSED")
REFUSALS = ("TAKES-SPACE", "NO-TOOL", "NOT-MY-CLASS", "NEEDS-PLAN-ROW", "HELD-FAMILY")
VERIFY_KINDS = ("grt_probe", "eco_drc", "rebuild")
REQUEST_FILE, RESPONSE_FILE = "phys_request.json", "phys_response.json"


class PhysError(ValueError):
    pass


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def sha_obj(obj):
    return hashlib.sha256(canonical(obj).encode()).hexdigest()[:12]


def sha_file(path):
    h = hashlib.sha256()
    try:
        with open(path, "rb") as f:
            for blk in iter(lambda: f.read(1 << 20), b""):
                h.update(blk)
    except OSError:
        return ""
    return h.hexdigest()[:12]


def write_json(obj, path):
    tmp = "%s.tmp%d" % (path, os.getpid())
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=1)
        f.write("\n")
    os.replace(tmp, path)


def new_kit(kit_dir, host="", stage="", db="", db_sha="", rt=""):
    return {"host": host or socket.gethostname(), "dir": kit_dir, "stage": stage, "db": db, "db_sha": db_sha, "rt": rt}


def new_sensor(kind):
    return {"kind": kind, "reports": [], "overflow_total": 0, "overflow_h": 0, "overflow_v": 0, "by_layer": {},
            "markers_total": 0, "by_rule": {}}


def new_request(die, type_id, kit, sensor, plan="", iter_=0):
    return {"schema": REQUEST_SCHEMA, "die": die, "type": type_id, "plan": plan, "iter": iter_, "kit": kit,
            "sensor": sensor, "requests": []}


def add_request(req, cls, region, evidence, action="", ask=None, alternatives=None):
    if cls not in CLASSES:
        raise PhysError("unknown class %r" % cls)
    q = {"id": "p%03d" % (len(req["requests"]) + 1), "class": cls, "region": region, "evidence": evidence,
         "action": action, "ask": ask or {}, "alternatives": alternatives or []}
    req["requests"].append(q)
    return q


def check_request(req):
    if not isinstance(req, dict) or req.get("schema") != REQUEST_SCHEMA:
        raise PhysError("not a %s" % REQUEST_SCHEMA)
    for k in ("die", "type", "kit", "sensor", "requests"):
        if k not in req:
            raise PhysError("request without %r" % k)
    seen = set()
    for q in req["requests"]:
        for k in ("id", "class", "region", "evidence", "action"):
            if k not in q:
                raise PhysError("request entry without %r" % k)
        if q["class"] not in CLASSES:
            raise PhysError("unknown class %r" % q["class"])
        if q["id"] in seen:
            raise PhysError("duplicate id %s" % q["id"])
        seen.add(q["id"])
    return req


def load_request(path):
    try:
        with open(path) as f:
            return check_request(json.load(f))
    except (OSError, ValueError) as e:
        raise PhysError("%s: %s" % (path, e))


def new_response(req):
    return {"schema": RESPONSE_SCHEMA, "request_sha": sha_obj(req), "die": req["die"], "type": req["type"],
            "iter": req.get("iter", 0), "results": [], "outputs": [], "verify": {"kind": "", "spec": ""}}


def add_result(resp, rid, status, reason="", tool=None, abs=None, violations=None, checked=None):
    if status not in STATUSES:
        raise PhysError("unknown status %r" % status)
    if status == "REFUSED" and not reason:
        raise PhysError("REFUSED needs a reason")
    r = {"id": rid, "status": status, "reason": reason, "tool": tool or {}, "abs": abs or {},
         "monotone": {"checked": violations is not None if checked is None else checked, "violations": violations or []}}
    resp["results"].append(r)
    return r


def add_output(resp, path, sha_before="", sha_after=""):
    resp["outputs"].append({"path": path, "sha_before": sha_before, "sha_after": sha_after or sha_file(path)})


def set_verify(resp, kind, spec):
    if kind not in VERIFY_KINDS:
        raise PhysError("unknown verify kind %r" % kind)
    resp["verify"] = {"kind": kind, "spec": spec}


def check_response(resp, req=None):
    if not isinstance(resp, dict) or resp.get("schema") != RESPONSE_SCHEMA:
        raise PhysError("not a %s" % RESPONSE_SCHEMA)
    for r in resp.get("results", []):
        if r.get("status") not in STATUSES:
            raise PhysError("bad status %r" % r.get("status"))
        if r["status"] == "REFUSED" and not r.get("reason"):
            raise PhysError("%s REFUSED without a reason" % r.get("id"))
        if r["status"] != "REFUSED" and (r.get("monotone") or {}).get("violations"):
            raise PhysError("%s %s with monotone violations" % (r.get("id"), r["status"]))
    if req is not None:
        if resp.get("request_sha") != sha_obj(req):
            raise PhysError("response is for another request")
        want = {q["id"] for q in req["requests"]}
        got = [r.get("id") for r in resp.get("results", [])]
        if set(got) != want or len(got) != len(want):
            raise PhysError("results %s do not cover requests %s" % (sorted(got), sorted(want)))
    return resp


def load_response(path, req=None):
    try:
        with open(path) as f:
            return check_response(json.load(f), req)
    except OSError as e:
        raise PhysError("%s: %s" % (path, e))


def write_response(resp, outdir):
    check_response(resp)
    os.makedirs(outdir, exist_ok=True)
    p = os.path.join(outdir, RESPONSE_FILE)
    write_json(resp, p)
    return p


def exit_code(resp):
    return 3 if any(r["status"] == "REFUSED" for r in resp["results"]) else 0
