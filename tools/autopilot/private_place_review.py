"""Exact placement review requests for the private kit controller."""

import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import socket
import subprocess
from tempfile import NamedTemporaryFile
import time

import flow_health

ACTIVE_DIES = {"s81", "s81_head", "qwen_compute", "qwen_kvsys"}
VIEWED_ROUTE_ENV = "AP_REQUIRE_VIEWED_WAVE_ROUTE"
ROUTING_GOALS = {"auto", "grt", "route", "finish"}
# P-PRIVATE-CONT-VISUAL-REGATE (COORD 11-29; QC 9abeb76 / 61b49f4, HEAD): a private spec with probe_only=true and a goal at or below grt is a
# measurement, not P&R toward sign-off: it skips the exact placement review and records an automatic probe-only receipt bound to the attempt.
# route / finish / auto (sign-off goals) keep the gate, also on a probe_only spec.
PROBE_GOALS = {"place", "geom", "cts", "grt"}
PROBE_RECEIPT = "visual_probe_receipt.json"
PROBE_SCHEMA = "placement-visual-probe-receipt.v1"
REQUEST_SCHEMA = "placement-visual-request.v1"
REVIEW_SCHEMA = "placement-visual-review.v1"
IDENTITY = ("die", "item", "attempt", "kit", "stage_fingerprint", "odb_sha256")
REQUEST = "visual_request.json"
REVIEW = "visual_review.json"
PLACE_GEOMETRY = "place_auto_geom.json"
# A host that cannot open a connection to the review hub (epyc14: no route, no key) reads the copy the reviewer side delivered to it
# (auto_visual_review.deliver).  The hub stays authoritative: the copy is read only when the hub cannot be reached at all.
DELIVERED = "visual_review.delivered.json"
DELIVERY_SCHEMA = "placement-visual-delivery.v1"
DELIVERY_TTL_S = 7200            # the reviewer refreshes a copy; an unrefreshed one stops counting (a withdrawn GOOD cannot live on)

# Read on the placement host. Require one actual detailed placement, not GP or a stale alternate base.
CHECKPOINT = """
import hashlib,json,sys
from pathlib import Path
kit=Path(sys.argv[1])
paths=list(kit.glob('run/results/asap7/*/base/3_place.odb'))
odb=Path(sys.argv[2])
if paths != [odb] or not odb.is_file() or not odb.stat().st_size:
    raise ValueError('expected the single nonempty 3_place.odb of the exact kit')
before=odb.stat()
with odb.open('rb') as f:
    digest=hashlib.file_digest(f,'sha256').hexdigest()
after=odb.stat()
if (before.st_ino,before.st_size,before.st_mtime_ns) != (after.st_ino,after.st_size,after.st_mtime_ns):
    raise ValueError('placement changed while recording review request')
print('KW_VISUAL_CHECKPOINT '+json.dumps({'odb':str(odb.relative_to(kit)),'odb_sha256':digest,
      'size':after.st_size,'mtime_ns':after.st_mtime_ns,'inode':after.st_ino}))
"""

# Run on the placement host. Serialize the actual geometry check even if the
# controller disconnected after admission and is recovering the same checkpoint.
GEOMETRY_ONCE = r"""
import fcntl,json,os,subprocess,sys,tempfile
from pathlib import Path
directory,checker,checkpoint=map(Path,sys.argv[1:4])
identity=json.loads(sys.argv[4])
def unchanged():
    st=checkpoint.stat()
    return [st.st_ino,st.st_size,st.st_mtime_ns]==identity
with (directory/'.place-geometry.lock').open('a') as lock:
    fcntl.flock(lock,fcntl.LOCK_EX)
    if not unchanged():
        sys.exit('AP_AUTO_GEOM_ERROR exact placement changed before check')
    completed=directory/'place-geometry.log'
    report=directory/'auto_geom.json'
    if completed.is_file() and report.is_file():
        print(completed.read_text(errors='replace'),end='')
        sys.exit(0)
    with tempfile.TemporaryFile() as output:
        run=subprocess.run(['bash',str(checker),str(directory)],stdout=output,stderr=subprocess.STDOUT,
                           env=dict(os.environ,OT_KIT_GOAL='place'))
        output.seek(0)
        text=output.read().decode(errors='replace')
    if not unchanged():
        sys.exit('AP_AUTO_GEOM_ERROR exact placement changed during check')
    print(text,end='')
    try:
        record=json.loads(report.read_text())
        line=record['line']
        verdict=record['verdict']
    except (OSError,KeyError,TypeError,ValueError):
        sys.exit('AP_AUTO_GEOM_ERROR no readable placement geometry report')
    if (verdict not in ('PASS','FAIL') or not isinstance(line,str) or not line.startswith('AUTO-GEOM '+verdict+' ') or
            'AP_AUTO_GEOM '+line not in text.splitlines() or run.returncode not in (0,1)):
        sys.exit('AP_AUTO_GEOM_ERROR placement report and checker disagree')
    receipt='KW_EXACT_PLACE_GEOM '+line+'\n'
    temp=completed.with_suffix('.new')
    temp.write_text(receipt)
    os.replace(temp,completed)
    print(receipt,end='')
"""

ROUTE_FATAL_RE = re.compile(r"\bROUTE-FATAL\((missing-input|inaccessible-pin|unroutable-overlap)\)")


def review_advisory(spec=None, environ=None):
    """OWNER 12-06 stages, rule 9 (COORD 12-07): in the stage-1 profile every review hold is advisory; it blocks only when
    the review cites route-fatal geometry (ROUTE-FATAL(class): ...).  Stage = OT_STAGE of the spec / environment, else 1.
    OT_STAGE=2|3 or OT_STAGE1_STRICT=1 / OT_PRIVATE_VISUAL_STRICT=1 keep the holds."""
    env = os.environ if environ is None else environ
    spec = spec or {}
    got = {}
    for source in (env, spec.get("gen_env"), spec.get("env")):
        if isinstance(source, dict) or source is env:
            got.update({k: str(source.get(k)).strip() for k in ("OT_STAGE", "OT_STAGE1_STRICT", "OT_PRIVATE_VISUAL_STRICT") if source.get(k)})
    return (got.get("OT_STAGE", "1") not in ("2", "3") and got.get("OT_STAGE1_STRICT") != "1"
            and got.get("OT_PRIVATE_VISUAL_STRICT") != "1")


def route_fatal(out, req):
    """True when the recorded review of this request rejects it AND names a route-fatal condition"""
    try:
        review = hub_review(out, req) if req.get("review_hub") else load(out / REVIEW)
    except (OSError, ValueError, KeyError):
        return False
    return review.get("verdict") in ("BAD", "ISSUES") and bool(ROUTE_FATAL_RE.search(json.dumps(review)))


def applies(spec):
    return bool(spec.get("private") and (spec.get("kind") or "type") == "type" and spec.get("die") in ACTIVE_DIES)


def requires_viewed_review(die, environ=None):
    env = os.environ if environ is None else environ
    return die in ACTIVE_DIES and env.get(VIEWED_ROUTE_ENV) == "1"


def viewed_reviewer(reviewer):
    return (isinstance(reviewer, str) and bool(re.search(r"\bviewed\b", reviewer, re.I))
            and not reviewer.startswith(("AUTO-VISUAL-REVIEW", "CODEX-PLACEMENT-AGENT")))


def probe_exempt(spec, goal):
    return spec.get("probe_only") is True and str(goal or "").strip().lower() in PROBE_GOALS


def probe_receipt(out, res, goal):
    """the automatic probe-only receipt (in place of a viewed review), bound to the attempt / kit / place fingerprint / request"""
    req = res.get("visual_request") or {}
    doc = {"schema": PROBE_SCHEMA, "die": res.get("die"), "item": res.get("item"), "attempt": Path(out).name, "kit": res.get("kit"),
           "goal": goal, "stage_fingerprint": (res.get("stage_fp") or {}).get("place") or req.get("stage_fingerprint"),
           "odb_sha256": req.get("odb_sha256"), "request_id": req.get("request_id"), "verdict": "PROBE-ONLY",
           "why": "probe_only spec, goal at or below grt: measurement, not P&R toward sign-off (P-PRIVATE-CONT-VISUAL-REGATE)"}
    old = load(Path(out) / PROBE_RECEIPT)
    if {k: v for k, v in old.items() if k != "at"} != doc:
        doc["at"] = time.time()
        write(Path(out) / PROBE_RECEIPT, doc)
        print(f"KW_PRIVATE_VISUAL PROBE-ONLY {doc['die']}/{doc['item']} goal {goal}: automatic probe receipt, no placement review", flush=True)
    else:
        doc = old
    res["visual_review"] = "PROBE-ONLY (automatic receipt " + PROBE_RECEIPT + ")"
    return doc


def gated(spec, goal, out=None, res=None):
    """True when this private run must wait for the exact viewed placement review before it continues to GOAL"""
    if not (applies(spec) and goal in ROUTING_GOALS):
        return False
    if requires_viewed_review(spec.get("die")):
        return True
    if probe_exempt(spec, goal):
        if out is not None and res is not None:
            probe_receipt(out, res, goal)
        return False
    if review_advisory(spec):
        req = (res or {}).get("visual_request") or {}
        if out is not None and req and route_fatal(Path(out), req):
            return True
        print(f"KW_PRIVATE_VISUAL advisory {spec.get('die')}/{spec.get('item')} goal {goal}: stage 1, the placement review does not hold the build", flush=True)
        return False
    return True


def load(path):
    try:
        value = json.loads(path.read_text())
        return value if isinstance(value, dict) else {}
    except (OSError, ValueError):
        return {}


def write(path, value):
    with NamedTemporaryFile("w", dir=path.parent, prefix=f".{path.name}.", delete=False) as f:
        tmp = f.name
        json.dump(value, f, indent=1)
        f.write("\n")
    try:
        os.replace(tmp, path)
    finally:
        Path(tmp).unlink(missing_ok=True)


def sha256(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


def place_geometry(out, result, checkpoint, observe):
    """Record one rule observation per placed checkpoint under the private controller lease."""
    fp = (result.get("stage_fp") or {}).get("place")
    odb = checkpoint.get("odb_sha256")
    stamp = [checkpoint.get(k) for k in ("inode", "size", "mtime_ns")]
    if not sha256(fp) or not sha256(odb) or not all(type(k) is int and k > 0 for k in stamp):
        return {"verdict": "ERROR", "reason": "exact placement identity unavailable"}
    key = hashlib.sha256(json.dumps([result["kit"], fp, odb]).encode()).hexdigest()
    destination = out / PLACE_GEOMETRY
    prior = load(destination)
    if prior.get("key") == key:
        return prior
    receipt = dict(observe(key, stamp), key=key, stage_fingerprint=fp, odb_sha256=odb)
    write(destination, receipt)
    return receipt


# Canonical requests are immutable. stdout is a single JSON document on a successful read.
INDEX = """
import json,os,re,sys,tempfile
from pathlib import Path
operation,ident=sys.argv[1:3]
if not re.fullmatch('[0-9a-f]{64}',ident):
    raise ValueError('invalid review request identity')
directory=Path.home()/'coord/autopilot/private_visual_requests'/ident
if operation == 'write':
    doc=json.loads(sys.argv[3])
    directory.mkdir(parents=True,exist_ok=True)
    path=directory/'visual_request.json'
    with tempfile.NamedTemporaryFile('w',dir=directory,delete=False) as fp:
        temp=Path(fp.name)
        json.dump(doc,fp,indent=1)
    try:
        try:
            os.link(temp,path)
        except FileExistsError:
            pass
    finally:
        temp.unlink(missing_ok=True)
    stored=json.loads(path.read_text())
    if {k:v for k,v in stored.items() if k != 'ready_at'} != {k:v for k,v in doc.items() if k != 'ready_at'}:
        raise ValueError('immutable request identity collision')
    print(json.dumps(stored))
elif operation == 'read':
    path=directory/'visual_review.json'
    print(path.read_text() if path.is_file() else '{}')
elif operation == 'carry':
    # RESTART-CTS-1129: a GOOD review of the SOURCE request carries to this request only for the same placement bytes
    # (die, item, place stage fingerprint, odb path + sha256); never overwrites a review; records carried_from
    import time
    src=json.loads(sys.argv[3]).get('source','')
    if not re.fullmatch('[0-9a-f]{64}',src):
        raise ValueError('invalid source request identity')
    ident_f=('die','item','attempt','kit','stage_fingerprint','odb_sha256')
    sd=directory.parent/src
    try:
        nreq=json.loads((directory/'visual_request.json').read_text())
        sreq=json.loads((sd/'visual_request.json').read_text())
        srev=json.loads((sd/'visual_review.json').read_text())
    except (OSError,ValueError):
        print('{}'); sys.exit(0)
    imgs=srev.get('image_sha256')
    ok=(srev.get('schema')=='placement-visual-review.v1' and srev.get('verdict')=='GOOD' and isinstance(imgs,dict) and imgs
        and all(srev.get(k) and srev.get(k)==sreq.get(k) for k in ident_f)
        and all(sreq.get(k) and sreq.get(k)==nreq.get(k) for k in ('die','item','stage_fingerprint','odb','odb_sha256')))
    path=directory/'visual_review.json'
    if not ok or path.exists():
        print(path.read_text() if path.is_file() else '{}'); sys.exit(0)
    doc=dict(srev)
    doc.update({k:nreq[k] for k in ident_f})
    doc['carried_from']={'request_id':src,'attempt':sreq.get('attempt'),'kit':sreq.get('kit'),'reviewed_at':srev.get('reviewed_at')}
    doc['carried_at']=time.time()
    with tempfile.NamedTemporaryFile('w',dir=directory,delete=False) as fp:
        temp=Path(fp.name)
        json.dump(doc,fp,indent=1)
    try:
        try:
            os.link(temp,path)
        except FileExistsError:
            pass
    finally:
        temp.unlink(missing_ok=True)
    print(path.read_text())
else:
    raise ValueError('invalid index operation')
"""


def central(hub, operation, ident, doc=None):
    if not isinstance(hub, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", hub) or not sha256(ident):
        return {}
    argv = ["python3", "-I", "-c", INDEX, operation, ident]
    if doc is not None:
        argv.append(json.dumps(doc, sort_keys=True))
    if not flow_health.is_local_host(hub):
        argv = ["ssh", "-n", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=5",
                hub, shlex.join(argv)]
    try:
        result = subprocess.run(argv, capture_output=True, text=True, check=True, timeout=15)
        value = json.loads(result.stdout)
        return value if isinstance(value, dict) else {}
    except (OSError, ValueError, subprocess.SubprocessError):
        return {}


def review_sha(review):
    return hashlib.sha256(json.dumps(review, sort_keys=True).encode()).hexdigest()


def hub_unreachable(hub):
    """True only when no ssh session to HUB can be opened (status 255 / timeout); an answer of any other kind is the hub's answer"""
    if flow_health.is_local_host(hub):
        return False
    try:
        return subprocess.run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=5", hub, "true"],
                              capture_output=True, timeout=15).returncode == 255
    except (OSError, subprocess.SubprocessError):
        return True


def delivered(path, req, now=None):
    """the review of the delivered copy at PATH when it is this request's, unaltered and fresh; else {}"""
    doc = load(Path(path))
    review, at = doc.get("review"), doc.get("delivered_at")
    now = time.time() if now is None else now
    if (doc.get("schema") != DELIVERY_SCHEMA or not sha256(req.get("request_id")) or doc.get("request_id") != req["request_id"]
            or doc.get("hub") != req.get("review_hub") or not isinstance(review, dict) or doc.get("review_sha256") != review_sha(review)
            or not isinstance(at, (int, float)) or not -300 <= now - at <= DELIVERY_TTL_S):
        return {}
    return review


def hub_review(out, req):
    """the review of a request that names a review hub: the hub's, else (hub unreachable) the delivered copy in OUT"""
    review = central(req["review_hub"], "read", req.get("request_id"))
    if not review and out is not None and (Path(out) / DELIVERED).is_file() and hub_unreachable(req["review_hub"]):
        review = delivered(Path(out) / DELIVERED, req)
    return review


def request(out, res, spec_sha256, checkpoint, hub="", spec_path=None):
    host, _, kit = str(res.get("kit") or "").partition(":")
    fp = (res.get("stage_fp") or {}).get("place")
    if not host or not kit.startswith("/") or not sha256(fp) or not sha256(checkpoint.get("odb_sha256")):
        return {}
    geom = res.get("geom_dir")
    doc = {"schema": REQUEST_SCHEMA, "die": res["die"], "item": res["item"], "attempt": out.name,
           "kit": res["kit"], "stage_fingerprint": fp, "spec_sha256": spec_sha256,
           **{k: v for k, v in checkpoint.items() if k != "inode"},
           "render_dir": f"{res['kit']}/run/layout_review", "auto_geom": f"{geom}/auto_geom.png" if geom else ""}
    doc.update(request_dir=str(out), spec_path=str(Path(spec_path or out / "spec.json").absolute()),
               controller=socket.gethostname(), review_hub=hub)
    # Ignore mtime during identity selection: exact byte copies can retain the review.
    ident = {k: v for k, v in doc.items() if k != "mtime_ns"}
    doc["request_id"] = hashlib.sha256(json.dumps(ident, sort_keys=True).encode()).hexdigest()
    old = load(out / REQUEST)
    if old.get("request_id") == doc["request_id"]:
        doc = old
    else:
        doc["ready_at"] = time.time()
    if hub:
        stored = central(hub, "write", doc["request_id"], doc)
        if not stored:
            print(f"KW_PRIVATE_VISUAL index unavailable for {doc['request_id']}; local request retained", flush=True)
        else:
            doc = stored
    if doc != old:
        write(out / REQUEST, doc)
    return doc


CARRY_MATCH = ("die", "item", "stage_fingerprint", "odb", "odb_sha256")


def source_good(path):
    """RESTART-CTS-1129: (request, review) of a source attempt whose exact placement review is GOOD, else (request, None)"""
    req = load(Path(path) / REQUEST)
    if verdict(Path(path), req) != "GOOD":
        return req, None
    review = hub_review(path, req) if req.get("review_hub") else load(Path(path) / REVIEW)
    return req, review


def carry(out, req, source):
    """RESTART-CTS-1129 (PILOT-TOOLPLACE: A/B arms that differ only after place share one placement): a cts restart reuses
    the source's placement bytes, so its own request names the same die / item / place fingerprint / odb / odb sha256.
    Then the source's GOOD review is recorded for this request (central index when the request has a review hub, else
    out/visual_review.json), with carried_from; an existing review is never replaced.  -> this request's verdict."""
    sreq = (source or {}).get("request") or {}
    if not req or not sreq or any(not req.get(k) or req.get(k) != sreq.get(k) for k in CARRY_MATCH):
        return verdict(out, req)
    if req.get("review_hub"):
        central(req["review_hub"], "carry", req.get("request_id"), {"source": sreq.get("request_id")})
        return verdict(out, req)
    if (out / REVIEW).exists():
        return verdict(out, req)
    src = Path(source.get("dir") or "")
    review = load(src / REVIEW)
    if verdict(src, sreq) != "GOOD" or not review:
        return verdict(out, req)
    doc = dict(review, **{k: req[k] for k in IDENTITY})
    doc["carried_from"] = {"request_id": sreq.get("request_id"), "attempt": sreq.get("attempt"), "kit": sreq.get("kit"),
                           "reviewed_at": review.get("reviewed_at")}
    doc["carried_at"] = time.time()
    write(out / REVIEW, doc)
    return verdict(out, req)


def verdict(out, req):
    if req.get("schema") != REQUEST_SCHEMA or not all(req.get(k) for k in IDENTITY):
        return ""
    review = hub_review(out, req) if req.get("review_hub") else load(out / REVIEW)
    if review.get("schema") != REVIEW_SCHEMA or any(review.get(k) != req[k] for k in IDENTITY):
        return ""
    value = review.get("verdict")
    if value in ("BAD", "ISSUES"):
        return value
    if requires_viewed_review(req.get("die")) and not viewed_reviewer(review.get("reviewer")):
        return ""
    images = review.get("image_sha256")
    if value == "GOOD" and isinstance(images, dict) and images and all(sha256(sha) for sha in images.values()):
        return "GOOD"
    return ""


def wait(out, res, goal, reason="", decision="", blocked=False):
    res.update(stage="visual_review", goal=goal,
               verdict="WAIT-FORM" if blocked or decision in ("BAD", "ISSUES") else "WAIT-VISUAL",
               evidence=res.get("kit", ""), review_hold=reason or "awaiting exact viewed placement")
    write(out / "result.json", res)
    print(f"KW_PRIVATE_VISUAL {res['verdict']} {res['die']}/{res['item']} {res['review_hold']}", flush=True)
    return 0
