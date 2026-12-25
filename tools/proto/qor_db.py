#!/usr/bin/env python3
"""qor_db.py: the QoR metrics table (TOOL-PROTO 2026-11-29; FABLE-INFRA-GAPS G12).

One sqlite file holds per-stage metrics of every kit and prototype run it is shown: WNS / TNS / hold / overflow / DRC / cells /
runtime / peak memory per type per stage, with the DB and RC basis the numbers came from.  Verdict thresholds (ot_proto.py) and
the pre-route to post-route correlation (rc_calib.py corr, TOOL-STAGEBAL) read it; nobody re-reads stage reports by hand.

  qor_db.py ingest-kit   --db D KIT [KIT ...]        ORFS stage metrics (run/logs/.../*.json + log tails), postcts gates, signoff.json
  qor_db.py ingest-proto --db D PROTO_JSON [...]     ot_proto.py records
  qor_db.py corr         --db D [--die X] [--tsv F]  proto vs sign-off per type (setup, hold, verdict agreement)
  qor_db.py calibrate    --db D --base F --out F2    per-die setup bias / band and hold / overflow thresholds from the pairs
  qor_db.py stages       --db D [--die X] [--stage S] [--tsv F]   stage table
  qor_db.py merge        --db D SRC.sqlite ...         fold per-host tables into one (INSERT OR REPLACE)
  qor_db.py sql          --db D "SELECT ..."

Tables: runs(run PK, kind kit|proto, kit, die, type, host, plan, src_mtime, ingested)
        metrics(run, stage, key, num, txt; PK run,stage,key)       view qor = one row per run x stage with the common keys.
Stage names: ORFS step stems (3_3_place_gp, 4_1_cts, 5_1_grt, 5_2_route, ...), postcts_tt / postcts_ff (kit gates),
signoff, proto (ot_proto overall), proto_grt / proto_tt / proto_ff (its sessions).
"""
import argparse
import glob
import json
import os
import re
import sqlite3
import statistics
import sys
import time

COMMON = ("setup_wns", "setup_tns", "setup_nviol", "hold_wns", "hold_tns", "hold_internal_wns", "overflow", "drc",
          "stdcells", "runtime_s", "peak_mem_mb")
SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS runs(run TEXT PRIMARY KEY, kind TEXT, kit TEXT, die TEXT, type TEXT, host TEXT, plan TEXT,
  src_mtime INTEGER, ingested TEXT);
CREATE TABLE IF NOT EXISTS metrics(run TEXT, stage TEXT, key TEXT, num REAL, txt TEXT, PRIMARY KEY(run, stage, key));
CREATE INDEX IF NOT EXISTS metrics_key ON metrics(stage, key);
"""
ORFS_MAP = {  # ORFS metrics suffix -> our key (prefix orfs_: the ORFS stage session's own corner, often FF in our kits)
    "timing__setup__ws": "orfs_setup_wns", "timing__setup__tns": "orfs_setup_tns",
    "timing__hold__ws": "orfs_hold_wns", "timing__hold__tns": "orfs_hold_tns",
    "design__instance__count__stdcell": "stdcells", "design__instance__area__stdcell": "std_area",
    "design__instance__utilization": "util", "route__drc_errors": "drc", "route__wirelength": "wirelength",
    "route__wirelength__estimated": "wirelength_est", "timing__drv__max_slew": "drv_slew", "timing__drv__max_cap": "drv_cap",
    "timing__drv__hold_violation_count": "orfs_hold_nviol", "timing__drv__setup_violation_count": "orfs_setup_nviol",
    "clock__skew__setup": "skew_setup", "clock__skew__hold": "skew_hold", "route__overflow": "overflow",
    "antenna__violating__nets": "antenna_nets",
}


def connect(path):
    db = sqlite3.connect(path, timeout=60)
    db.executescript(SCHEMA_SQL)
    cols = ", ".join("MAX(CASE WHEN key='%s' THEN num END) AS %s" % (k, k) for k in COMMON)
    db.execute("DROP VIEW IF EXISTS qor")
    db.execute("CREATE VIEW qor AS SELECT r.run, r.kind, r.die, r.type, r.kit, m.stage, %s, "
               "MAX(CASE WHEN key='verdict' THEN txt END) AS verdict FROM metrics m JOIN runs r ON r.run=m.run "
               "GROUP BY r.run, m.stage" % cols)
    return db


def put(db, run, stage, kv):
    db.execute("DELETE FROM metrics WHERE run=? AND stage=?", (run, stage))    # a re-ingest leaves no stale key
    for k, v in kv.items():
        if v is None:
            continue
        if isinstance(v, bool):
            v = int(v)
        if isinstance(v, (int, float)):
            db.execute("INSERT OR REPLACE INTO metrics VALUES(?,?,?,?,NULL)", (run, stage, k, float(v)))
        else:
            db.execute("INSERT OR REPLACE INTO metrics VALUES(?,?,?,NULL,?)", (run, stage, k, str(v)[:4000]))


def put_run(db, run, kind, kit, die, typ, host=None, plan=None, mtime=None):
    db.execute("INSERT OR REPLACE INTO runs VALUES(?,?,?,?,?,?,?,?,?)",
               (run, kind, kit, die, typ, host, plan, mtime, time.strftime("%Y-%m-%dT%H:%M:%S%z")))


# ---------------------------------------------------------------- parsers (pure)
def parse_log_tail(text):
    """ORFS / OpenROAD log end: 'Elapsed time: 1:02:03.45[h:]min:sec. ... Peak memory: 123456KB.'"""
    out = {}
    m = None
    for m in re.finditer(r"Elapsed time:\s*([\d:.]+)\[h:\]min:sec.*?Peak memory:\s*(\d+)KB", text):
        pass
    if m:
        parts = [float(x) for x in m.group(1).split(":")]
        s = 0.0
        for p in parts:
            s = s * 60 + p
        out["runtime_s"] = round(s, 1)
        out["peak_mem_mb"] = round(int(m.group(2)) / 1024.0, 1)
    return out


def orfs_metrics(d):
    """flat ORFS metrics json -> our keys (first match of each suffix, stage prefix dropped; sub-stage keys skipped)"""
    out = {}
    for k, v in d.items():
        parts = k.split("__", 1)
        if len(parts) != 2 or not isinstance(v, (int, float)):
            continue
        suf = parts[1]
        if suf in ORFS_MAP and ORFS_MAP[suf] not in out:
            out[ORFS_MAP[suf]] = v
    return out


def _gate(v, ok):
    """a gate derived from the number when the record has no profile_gates (older sign-off schema)"""
    return None if not isinstance(v, (int, float)) else ("PASS" if ok(v) else "FAIL")


def signoff_metrics(s):
    ch = s.get("checks") or {}
    st = ch.get("setup_tt") or {}
    hf = ch.get("hold_ff") or {}
    ih = s.get("internal_hold") or {}
    pg = s.get("profile_gates") or {}
    tt = (s.get("corners") or {}).get("tt") or {}
    return {"verdict": s.get("verdict"), "setup_wns": st.get("wns_ps"), "setup_tns": st.get("tns_ps"), "setup_nviol": st.get("violators"),
            "hold_wns": hf.get("wns_ps"), "hold_tns": hf.get("tns_ps"), "hold_internal_wns": ih.get("wns_ps"),
            "hold_internal_nviol": ih.get("violators"), "drc": (s.get("route") or {}).get("drc"), "stdcells": tt.get("cells"),
            "gate_drc": pg.get("drc") or _gate((s.get("route") or {}).get("drc"), lambda x: x == 0),
            "gate_setup": pg.get("setup_tt") or _gate(st.get("wns_ps"), lambda x: x >= -42.0),
            "gate_hold": pg.get("hold_ff") or _gate(hf.get("wns_ps"), lambda x: x >= 0.0), "gate_fwd": pg.get("fwd_pads"),
            "generated": s.get("generated"), "flow_tag": s.get("flow_tag"), "reasons": "; ".join(s.get("reasons") or [])}


def kit_identity(kit):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ot_proto
    kb = ot_proto.kit_base(kit)
    nick = kb[0] if kb else None
    return ot_proto.kit_die(kit), ot_proto.kit_type(kit, nick), kb


def plan_of(kit):
    m = re.search(r"/kit-wave/[a-z0-9_]+/([^/]+)/", kit)
    return m.group(1) if m else None


# ---------------------------------------------------------------- ingest
def ingest_kit(dbpath, kit, die=None, typ=None, host=None):
    kit = os.path.realpath(kit)
    d0, t0, kb = kit_identity(kit)
    db = connect(dbpath)
    run = "kit:%s:%s" % (host or os.uname().nodename, kit)
    so = os.path.join(kit, "signoff", "signoff.json")
    mt = int(os.path.getmtime(so)) if os.path.exists(so) else None
    put_run(db, run, "kit", kit, die or d0, typ or t0, host or os.uname().nodename, plan_of(kit), mt)
    n = 0
    if kb:
        logs = os.path.join(kit, "run", "logs", "asap7", kb[0], "base")
        for jf in sorted(glob.glob(os.path.join(logs, "*.json"))):
            stage = os.path.basename(jf)[:-5]
            try:
                with open(jf) as fh:
                    m = orfs_metrics(json.load(fh))
            except (OSError, ValueError):
                continue
            lf = jf[:-5] + ".log"
            if os.path.exists(lf):
                with open(lf, "rb") as fh:
                    fh.seek(max(0, os.path.getsize(lf) - 8192))
                    m.update(parse_log_tail(fh.read().decode("utf-8", "replace")))
            m["db"] = stage
            put(db, run, stage, m)
            n += 1
    for c in ("tt", "ff"):
        g = os.path.join(kit, "postcts_gate_%s.json" % c)
        try:
            with open(g) as fh:
                d = json.load(fh)
            put(db, run, "postcts_" + c, {"setup_wns" if c == "tt" else "setup_wns_ff": d.get("setup_wns_est_ps"),
                                          "hold_wns": d.get("hold_wns_est_ps"), "parasitics": d.get("parasitics"),
                                          "ck_mean": d.get("pinreg_mean_ps"), "verdict": d.get("verdict")})
            n += 1
        except (OSError, ValueError):
            pass
    if os.path.exists(so):
        try:
            with open(so) as fh:
                put(db, run, "signoff", signoff_metrics(json.load(fh)))
            n += 1
        except (OSError, ValueError):
            pass
    db.commit()
    db.close()
    return n


def ingest_proto(dbpath, pj, die=None, typ=None):
    with open(pj) as fh:
        rec = json.load(fh)
    m = dict(rec.get("meta") or {})
    m["die"] = die or m.get("die")
    m["type"] = typ or m.get("type")
    db = connect(dbpath)
    run = "proto:%s:%s" % (m.get("host"), os.path.realpath(os.path.dirname(pj)))
    put_run(db, run, "proto", m.get("kit"), m.get("die"), m.get("type"), m.get("host"), plan_of(m.get("kit") or ""), m.get("src_odb_mtime"))
    ch = rec.get("checks") or {}
    ms = rec.get("measured") or {}
    tt = ms.get("tt") or {}
    ff = ms.get("ff") or {}
    grt = ms.get("grt") or {}
    put(db, run, "proto", {"verdict": rec.get("overall"), "setup_wns": tt.get("setup_wns"), "setup_tns": tt.get("setup_tns"),
                           "setup_nviol": tt.get("setup_nviol"), "setup_r2r_wns": tt.get("setup_r2r_wns"),
                           "hold_wns": ff.get("hold_wns"), "hold_tns": ff.get("hold_tns"), "hold_internal_wns": ff.get("hold_internal_wns"),
                           "hold_internal_nviol": ff.get("hold_internal_nviol"),
                           "hold_rep_wns": (ms.get("ffh") or {}).get("hold_std_wns", (ms.get("ffh") or {}).get("hold_internal_wns")),
                           "hold_std_wns": ff.get("hold_std_wns"), "hold_rep_internal_wns": (ms.get("ffh") or {}).get("hold_internal_wns"), "hold_rep_cells": (ms.get("ffh") or {}).get("hold_repair_cells"), "overflow": (grt.get("overflow") or {}).get("total"),
                           "stdcells": tt.get("stdcells"), "runtime_s": rec.get("wall_s"), "from": m.get("from"), "started": m.get("started"),
                           "rc_extra": m.get("rc_extra"), "v_setup": (ch.get("setup") or {}).get("verdict"),
                           "v_hold": (ch.get("hold") or {}).get("verdict"), "v_overflow": (ch.get("overflow") or {}).get("verdict"),
                           "tap_max_sinks": (ch.get("tap_load") or {}).get("max_sinks"), "reasons": "; ".join(rec.get("reasons") or [])})
    put(db, run, "proto_grt", {"setup_wns": grt.get("setup_wns"), "setup_tns": grt.get("setup_tns"), "hold_wns": grt.get("hold_wns"),
                               "overflow": (grt.get("overflow") or {}).get("total"), "runtime_s": (rec.get("steps") or {}).get("grt", {}).get("s"),
                               "stdcells": grt.get("stdcells"), "grt_s": grt.get("grt_s")})
    for k in ("cts", "tapbal", "repair", "tt", "ff"):
        s = (rec.get("steps") or {}).get(k)
        if s:
            put(db, run, "proto_step_" + k, {"runtime_s": s.get("s"), "rc": s.get("rc")})
    db.commit()
    db.close()
    return run


# ---------------------------------------------------------------- correlation
def pairs(db, die=None, same_kit_only=True):
    """the latest proto run per kit joined to the newest sign-off of the SAME kit path (a die/type fallback would pair a proto with
    another plan's sign-off; it is used only when same_kit_only is False and is flagged 'fallback')"""
    q = ("SELECT r.run, r.kit, r.die, r.type, r.ingested FROM runs r WHERE r.kind='proto'" + (" AND r.die=?" if die else ""))
    latest = {}
    for run, kit, d, t, ing in db.execute(q, (die,) if die else ()):
        st = db.execute("SELECT txt FROM metrics WHERE run=? AND stage='proto' AND key='started'", (run,)).fetchone()
        k = ((st[0] if st and st[0] else ""), ing or "")
        if kit not in latest or k > latest[kit][0]:
            latest[kit] = (k, run, d, t)
    out = []
    for kit, (_, run, d, t) in sorted(latest.items()):
        p = dict((k, n if n is not None else x) for k, n, x in db.execute("SELECT key,num,txt FROM metrics WHERE run=? AND stage='proto'", (run,)))
        srow = db.execute("SELECT r.run FROM runs r JOIN metrics m ON m.run=r.run AND m.stage='signoff' AND m.key='verdict' "
                          "WHERE r.kind='kit' AND r.kit=? ORDER BY r.src_mtime DESC LIMIT 1", (kit,)).fetchone()
        fb = False
        if not srow and not same_kit_only:
            srow = db.execute("SELECT r.run FROM runs r JOIN metrics m ON m.run=r.run AND m.stage='signoff' AND m.key='verdict' "
                              "WHERE r.kind='kit' AND r.die=? AND r.type=? ORDER BY r.src_mtime DESC LIMIT 1", (d, t)).fetchone()
            fb = True
        if not srow:
            continue
        s = dict((k, n if n is not None else x) for k, n, x in db.execute("SELECT key,num,txt FROM metrics WHERE run=? AND stage='signoff'", (srow[0],)))
        out.append({"die": d, "type": t, "kit": kit, "proto": p, "signoff": s, "fallback": fb})
    return out


def gate_label(gates):
    """'SIGNED' when the three predicted gates (DRC, TT setup, FF hold) pass, else 'NOT SIGNED' (None when unknown)"""
    g = (gates or "").split("/")
    if len(g) < 3 or any(x not in ("PASS", "FAIL") for x in g[:3]):
        return None
    return "SIGNED" if all(x == "PASS" for x in g[:3]) else "NOT SIGNED"


def agree(pv, sv):
    """proto overall vs sign-off verdict: GOOD~SIGNED, BAD~NOT SIGNED; UNSURE is never agreement"""
    signed = sv == "SIGNED"
    if pv == "GOOD":
        return signed
    if pv == "BAD":
        return not signed
    return False


def family(t):
    """near-clone family of a type name for leave-one-family-out (kv_cland_w257_.. -> kv_cland, slice_station__t17 -> slice_station)"""
    m = re.match(r"[a-z0-9]+(?:_[a-z]+)?", t or "")
    return m.group(0) if m else (t or "")


def corr_rows(prs):
    rows = []
    for x in prs:
        p, s = x["proto"], x["signoff"]
        r = {"die": x["die"], "type": x["type"], "proto": p.get("verdict"), "signoff": s.get("verdict"),
             "agree": agree(p.get("verdict"), s.get("verdict")), "family": family(x["type"]),
             "p_setup": p.get("setup_wns"), "s_setup": s.get("setup_wns"),
             "d_setup": (s["setup_wns"] - p["setup_wns"]) if isinstance(s.get("setup_wns"), float) and isinstance(p.get("setup_wns"), float) else None,
             "p_hold_int": p.get("hold_internal_wns"), "p_hold_rep": p.get("hold_rep_wns"), "s_hold_int": s.get("hold_internal_wns"),
             "p_overflow": p.get("overflow"), "s_drc": s.get("drc"), "gates": "%s/%s/%s" % (s.get("gate_drc"), s.get("gate_setup"), s.get("gate_hold")),
             "v": "%s/%s/%s" % (p.get("v_setup"), p.get("v_hold"), p.get("v_overflow")), "kit": x["kit"]}
        r["gate_signoff"] = gate_label(r["gates"])
        r["gate_agree"] = agree(r["proto"], r["gate_signoff"]) if r["gate_signoff"] else None
        rows.append(r)
    return rows


def summary(rows):
    n = len(rows)
    a = sum(1 for r in rows if r["agree"])
    signed_bad = [r["type"] for r in rows if r["signoff"] == "SIGNED" and r["proto"] == "BAD"]
    decided = [r for r in rows if r["proto"] in ("GOOD", "BAD")]
    d = [r["d_setup"] for r in rows if r["d_setup"] is not None]
    ga = [r for r in rows if r.get("gate_agree") is not None]
    out = {"n": n, "agree": a, "agree_pct": round(100.0 * a / n, 1) if n else None, "signed_called_bad": signed_bad,
           "gate_agree_pct": round(100.0 * sum(1 for r in ga if r["gate_agree"]) / len(ga), 1) if ga else None,
           "decided": len(decided), "decided_agree_pct": round(100.0 * sum(1 for r in decided if r["agree"]) / len(decided), 1) if decided else None,
           "unsure": sum(1 for r in rows if r["proto"] == "UNSURE")}
    if d:
        ds = sorted(d)
        out["setup_delta_ps"] = {"n": len(d), "median": round(statistics.median(d), 1), "mean": round(sum(d) / len(d), 1),
                                 "p10": round(ds[int(0.1 * (len(ds) - 1))], 1), "p90": round(ds[int(0.9 * (len(ds) - 1))], 1),
                                 "abs_p90_about_median": round(sorted(abs(x - statistics.median(d)) for x in d)[int(0.9 * (len(d) - 1))], 1)}
    return out


SETUP_MARGIN_PS = 10.0     # GOOD starts this far below the lowest proto setup of a setup-passing type
SETUP_BAD_MARGIN_PS = 25.0
HOLD_GOOD_MARGIN_PS = 5.0
HOLD_BAD_MARGIN_PS = 25.0


def _f(x):
    return x if isinstance(x, (int, float)) and not isinstance(x, bool) else None


def calibrate(rows, base):
    """threshold calibration on the labelled pairs, PASS and FAIL rows both (one global block: too few pairs per die):
      setup  GOOD at proto >= max(min PASS - 10, max FAIL + 10, gate - p10(sign-off - proto)): above every observed failure and
             above the gate by the optimistic tail of the measured error; BAD below min(gate, min PASS) - 25 (never above a signed
             type, a margin of at least 25 ps)
      hold   (ffh residual, STD overlay) GOOD at >= max(min PASS - 5, max FAIL + 5) capped at 0; BAD below min(0, min PASS) - 25
      overflow GOOD at <= max over DRC-PASS pairs, BAD above twice that
    The base 'default' block is always the uncalibrated r0 one (base['r0_default'] when the base was calibrated before)."""
    th = json.loads(json.dumps(base))
    d = th["default"] = dict(base.get("r0_default") or base["default"])
    th["r0_default"] = dict(d)
    th["rev"] = "cal-" + time.strftime("%Y%m%d-%H%M") + "-n%d" % len(rows)
    th["die"] = {}
    gate = th["setup_gate_ps"]
    g = lambda r, i: (r.get("gates") or "//").split("/")[i]
    sp = [_f(r["p_setup"]) for r in rows if _f(r["p_setup"]) is not None and g(r, 1) == "PASS"]
    sf = [_f(r["p_setup"]) for r in rows if _f(r["p_setup"]) is not None and g(r, 1) == "FAIL"]
    dl = sorted(_f(r.get("d_setup")) for r in rows if _f(r.get("d_setup")) is not None)
    if sp:
        p10 = dl[int(0.1 * (len(dl) - 1))] if dl else 0.0
        good_at = max([min(sp) - SETUP_MARGIN_PS, gate - min(p10, 0.0)] + ([max(sf) + SETUP_MARGIN_PS] if sf else []))
        bad_at = min(gate, min(sp)) - SETUP_BAD_MARGIN_PS
        d.update(setup_bias_ps=0.0, setup_good_ps=round(good_at - gate, 1), setup_bad_ps=round(gate - bad_at, 1))
    hp = [_f(r.get("p_hold_rep")) for r in rows if _f(r.get("p_hold_rep")) is not None and g(r, 2) == "PASS"]
    hf = [_f(r.get("p_hold_rep")) for r in rows if _f(r.get("p_hold_rep")) is not None and g(r, 2) == "FAIL"]
    if hp:
        d["hold_rep_good_above"] = round(min(0.0, max([min(hp) - HOLD_GOOD_MARGIN_PS] + ([max(hf) + HOLD_GOOD_MARGIN_PS] if hf else []))), 1)
        d["hold_rep_bad_below"] = round(min(0.0, min(hp)) - HOLD_BAD_MARGIN_PS, 1)
    op = [_f(r["p_overflow"]) for r in rows if _f(r["p_overflow"]) is not None and g(r, 0) == "PASS"]
    if op:
        d["overflow_good"] = int(max(op))
        d["overflow_bad"] = int(max(d["overflow_good"] * 2, th["r0_default"].get("overflow_bad", 0)))
    return th


def row_verdict(r, th):
    """the ot_proto blocking verdict (setup, hold, overflow) recomputed from a corr row under thresholds th"""
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)   # python3 -I leaves the script dir off sys.path
    import ot_proto
    p = ot_proto.die_params(th, r.get("die"))
    vs = ot_proto.band_verdict(_f(r["p_setup"]), th["setup_gate_ps"], p["setup_bias_ps"], p["setup_good_ps"], p["setup_bad_ps"])[0]
    h, hg, hb = _f(r.get("p_hold_rep")), p.get("hold_rep_good_above", -5.0), p.get("hold_rep_bad_below", -25.0)
    vh = "UNSURE" if h is None else "GOOD" if h >= hg else "BAD" if h < hb else "UNSURE"
    o = _f(r["p_overflow"])
    vo = "UNSURE" if o is None else "GOOD" if o <= p["overflow_good"] else "BAD" if o > p["overflow_bad"] else "UNSURE"
    v = (vs, vh, vo)
    return ("BAD" if "BAD" in v else "GOOD" if all(x == "GOOD" for x in v) else "UNSURE"), "/".join(v)


def rejudge(rows, th):
    out = []
    for r in rows:
        r = dict(r)
        r["proto"], r["v"] = row_verdict(r, th)
        r["agree"] = agree(r["proto"], r["signoff"])
        r["gate_agree"] = agree(r["proto"], r["gate_signoff"]) if r.get("gate_signoff") else None
        out.append(r)
    return out


def loo(rows, base, by="family"):
    """leave-one-out by near-clone family (by='family', default) or by row: each pair judged by thresholds calibrated on the pairs
    of the OTHER families only (the honest agreement number; clones of a held-out type never train its thresholds)"""
    out = []
    for i, r in enumerate(rows):
        train = [x for j, x in enumerate(rows) if (x.get("family") != r.get("family") if by == "family" else j != i)]
        out.append(rejudge([r], calibrate(train, base))[0])
    return out


def merge(dbpath, srcs):
    db = connect(dbpath)
    n = 0
    for i, src in enumerate(srcs):
        db.execute("ATTACH DATABASE ? AS s%d" % i, (src,))
        db.execute("INSERT OR REPLACE INTO runs SELECT * FROM s%d.runs" % i)
        n += db.execute("INSERT OR REPLACE INTO metrics SELECT * FROM s%d.metrics" % i).rowcount
        db.commit()
        db.execute("DETACH DATABASE s%d" % i)
    db.close()
    return n


def write_tsv(rows, path, cols=None):
    cols = cols or list(rows[0].keys()) if rows else []
    with open(path, "w") as fh:
        fh.write("\t".join(cols) + "\n")
        for r in rows:
            fh.write("\t".join("" if r.get(c) is None else (("%.2f" % r[c]) if isinstance(r[c], float) else str(r[c])) for c in cols) + "\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    k = sp.add_parser("ingest-kit"); k.add_argument("--db", required=True); k.add_argument("kits", nargs="+")
    k.add_argument("--die"); k.add_argument("--type"); k.add_argument("--host")
    p = sp.add_parser("ingest-proto"); p.add_argument("--db", required=True); p.add_argument("protos", nargs="+")
    p.add_argument("--die"); p.add_argument("--type")
    c = sp.add_parser("corr"); c.add_argument("--db", required=True); c.add_argument("--die"); c.add_argument("--tsv"); c.add_argument("--json")
    c.add_argument("--base", help="thresholds base: also report in-sample and leave-one-out agreement of the separation calibration")
    cb = sp.add_parser("calibrate"); cb.add_argument("--db", required=True); cb.add_argument("--base", required=True); cb.add_argument("--out", required=True)
    s = sp.add_parser("stages"); s.add_argument("--db", required=True); s.add_argument("--die"); s.add_argument("--stage"); s.add_argument("--tsv")
    mg = sp.add_parser("merge"); mg.add_argument("--db", required=True); mg.add_argument("srcs", nargs="+")
    q = sp.add_parser("sql"); q.add_argument("--db", required=True); q.add_argument("query")
    a = ap.parse_args(argv)
    if a.cmd == "ingest-kit":
        for kit in a.kits:
            print("INGEST", kit, ingest_kit(a.db, kit, a.die, a.type, a.host))
    elif a.cmd == "ingest-proto":
        for pj in a.protos:
            print("INGEST", ingest_proto(a.db, pj, a.die, a.type))
    elif a.cmd in ("corr", "calibrate"):
        db = connect(a.db)
        rows = corr_rows(pairs(db, getattr(a, "die", None)))
        if a.cmd == "corr":
            if a.tsv and rows:
                write_tsv(rows, a.tsv)
            sm = summary(rows)
            bd = {}
            for r in rows:
                bd.setdefault(r["die"], []).append(r)
            sm["by_die"] = {d: summary(rs) for d, rs in sorted(bd.items())}
            lo = None
            if a.base:
                with open(a.base) as fh:
                    base = json.load(fh)
                lo = loo(rows, base)
                sm["in_sample"] = summary(rejudge(rows, calibrate(rows, base)))
                sm["leave_one_out"] = summary(lo)
                sm["leave_one_out"]["disagree"] = ["%s/%s %s vs %s (%s)" % (r["die"], r["type"], r["proto"], r["signoff"], r["v"])
                                                   for r in lo if not r["agree"]]
            if a.json:
                with open(a.json, "w") as fh:
                    json.dump({"summary": sm, "rows": rows, "loo_rows": lo}, fh, indent=1)
            print(json.dumps(sm, indent=1))
        else:
            with open(a.base) as fh:
                base = json.load(fh)
            th = calibrate(rows, base)
            with open(a.out, "w") as fh:
                json.dump(th, fh, indent=1)
            print(json.dumps(th, indent=1))
    elif a.cmd == "stages":
        db = connect(a.db)
        w = []; args = []
        if a.die:
            w.append("die=?"); args.append(a.die)
        if a.stage:
            w.append("stage=?"); args.append(a.stage)
        cur = db.execute("SELECT * FROM qor" + (" WHERE " + " AND ".join(w) if w else "") + " ORDER BY die, type, stage", args)
        cols = [d[0] for d in cur.description]
        rows = [dict(zip(cols, r)) for r in cur]
        if a.tsv:
            write_tsv(rows, a.tsv, cols)
        else:
            for r in rows:
                print("\t".join("" if r[c] is None else str(r[c]) for c in cols))
    elif a.cmd == "merge":
        print("MERGED rows", merge(a.db, a.srcs))
    elif a.cmd == "sql":
        db = connect(a.db)
        for r in db.execute(a.query):
            print("\t".join("" if x is None else str(x) for x in r))
    return 0


if __name__ == "__main__":
    sys.exit(main())
