"""registry.py -- actions.json: which rung of which ladder a request gets next (stdlib only)."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ACTIONS = os.path.join(HERE, "actions.json")
# owner 12-03: families under redesign are classified, not rebuilt (same set as tools/autoloop/autoloop.py HELD_TYPES)
HELD = {"KV": re.compile(r".*"), "S81": re.compile(r"(col_|ot_s81sl_|svc_|dsdv_|serdes).*")}


def held(die, type_id):
    r = HELD.get(die)
    return bool(r and r.fullmatch(type_id))


def load(path=ACTIONS):
    with open(path) as f:
        return json.load(f)


def ladder(req_entry, type_id="", reg=None):
    """the rungs that apply to this request, in order.  A CONG-ARCH INHERENT verdict skips the space rungs."""
    reg = reg or load()
    if ((req_entry.get("evidence") or {}).get("congarch") or {}).get("verdict") == "INHERENT":
        return list(reg["inherent_ladder"])
    ev = req_entry.get("evidence") or {}
    n = ev.get("total", ev.get("count"))
    out = []
    for r in reg["ladders"].get(req_entry["class"], []):
        if r.get("types") and not re.fullmatch(r["types"], type_id or ""):
            continue
        if r.get("max_markers") and n is not None and n > r["max_markers"]:
            continue
        out.append(r)
    return out


def first_rung(req_entry, type_id="", reg=None):
    rungs = ladder(req_entry, type_id, reg)
    return rungs[0]["rung"] if rungs else ""


def fill_actions(req, reg=None):
    """set action / ask / alternatives of every request from its ladder"""
    reg = reg or load()
    for q in req["requests"]:
        rungs = ladder(q, req["type"], reg)
        q["action"] = rungs[0]["rung"] if rungs else ""
        q["alternatives"] = [{"action": r["rung"], "ask": {}} for r in rungs[1:]]
    return req
