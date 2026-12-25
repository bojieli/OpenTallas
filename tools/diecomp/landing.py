"""Landing network pass: the die's forwarded-clock / status / start infrastructure edges and the count-aligned lane cycles.

Inputs
  die file   clock.landing = {monitor, observer:{part,module,instance_suffix,fault_port,ready_port},
                              regions:{tag:[instances]}}   only regions with more than one instance; every other
                                                            instance is its own region (tag = its name)
  lock       diecomp.lock.count_align.v0: the MEASURED count-align solve (sched_lat per crossing, root, pad,
             settle, relay partitions).  This pass does NOT solve it; count_align_plan.py / count_align_bind.py do,
             from die-clock arrivals.
Derived here: the crossing list (data ports whose two ends lie in different regions), then clock_landing_plan.compose
(existing generator, reused unchanged) on the compiled plan.  Only clock.landing_network keys listed in OWNED are taken."""
import contextlib
import copy
import io

LOCK_SCHEMA = "diecomp.lock.count_align.v0"
OWNED = ("edges", "root_observer", "data_cycles_per_crossing", "physical_qualified", "count_aligned_cycles",
         "count_aligned_bind")


def regions(plan, groups):
    """-> ({instance: tag}, [{tag, box_um, parts}]) in the form clock_landing_plan takes"""
    of = {n: tag for tag, members in groups.items() for n in members}
    members = {}
    for p in plan["partitions"]:
        members.setdefault(of.get(p["name"], p["name"]), []).append(p)
        of.setdefault(p["name"], p["name"])
    rows = []
    for tag, ps in members.items():
        rects = [(p["origin_um"][0], p["origin_um"][1], p["origin_um"][0] + plan["partition_types"][p["type"]]["outline_um"][0],
                  p["origin_um"][1] + plan["partition_types"][p["type"]]["outline_um"][1]) for p in ps]
        rows.append(dict(tag=tag, parts=len(ps), box_um=[round(min(r[0] for r in rects), 4), round(min(r[1] for r in rects), 4),
                                                          round(max(r[2] for r in rects), 4), round(max(r[3] for r in rects), 4)]))
    return of, rows


def crossings(plan, of, lane_of):
    out = []
    for pr in plan["ports"]:
        s, d = pr["src"]["part"], pr["dst"]["part"]
        if s in of and d in of and of[s] != of[d]:
            out.append(dict(port=pr["id"], lane=lane_of[pr["id"]], src=s, dst=d, src_region=of[s], dst_region=of[d],
                            width=pr["width"], kind=pr.get("kind", "data"), added_cycles=0))
    return out


def table(plan, landing, lock):
    if lock.get("schema") != LOCK_SCHEMA:
        raise ValueError(f"count-align lock schema {lock.get('schema')!r}")
    of, rows = regions(plan, landing["regions"])
    lane_of = {pid: ln["id"] for ln in plan["lanes"] for pid in ln["ports"]}
    cross = crossings(plan, of, lane_of)
    have, want = {r["port"] for r in cross}, set(lock["sched_lat"])
    if have != want:
        raise ValueError(f"count-align lock is stale: {len(have - want)} crossings without a solve, "
                         f"{len(want - have)} solved ports that no longer cross")
    ca = dict(schema=lock["bind_schema"], root=lock["root"], pad=lock["pad"], root_settle_cycles=lock["root_settle_cycles"],
              period_ps=lock["period_ps"], ports={k: dict(sched_lat=v) for k, v in lock["sched_lat"].items()},
              parts=lock["parts"], regions=lock["regions"])
    return dict(regions=rows, ports=cross, count_aligned=ca)


def network(plan, landing, lock, plan_path=None):
    """-> {key: value} for the OWNED keys of clock.landing_network"""
    import clock_landing_plan as LP
    side = table(plan, landing, lock)
    work = copy.deepcopy(plan)
    work.pop("latency", None)
    LP.clear_generated_landing_infra(work)
    obs = dict(landing["observer"])
    part = obs.pop("part")
    with contextlib.redirect_stdout(io.StringIO()):
        res = LP.compose(work, side, plan_path=str(plan_path) if plan_path else None, observer_part=part,
                         observer=obs, monitor=landing["monitor"])
    got = (res[0] if isinstance(res, tuple) else res)["clock"]["landing_network"]
    out = {k: got[k] for k in OWNED if k in got}
    # the settle in force is part of the measured solve (compose proposes its own boot-budget floor; report it)
    proposed = out["count_aligned_bind"]["root_settle_cycles"]
    out["count_aligned_bind"] = dict(out["count_aligned_bind"], root_settle_cycles=lock["root_settle_cycles"])
    return out, dict(crossings=len(side["ports"]), regions=len(side["regions"]), edges=len(out["edges"]),
                     settle_locked=lock["root_settle_cycles"], settle_compose_floor=proposed)


def migrate(plan, sidecar, sidecar_sha):
    """ONE-TIME: sidecar of the plan of record -> (die-file landing intent, count-align lock)"""
    of = {}
    for p in plan["partitions"]:
        t = plan["partition_types"][p["type"]]
        cx, cy = p["origin_um"][0] + t["outline_um"][0] / 2, p["origin_um"][1] + t["outline_um"][1] / 2
        tags = [r["tag"] for r in sidecar["regions"]
                if r["box_um"][0] <= cx < r["box_um"][2] and r["box_um"][1] <= cy < r["box_um"][3]]
        if len(tags) != 1:
            raise ValueError(f"{p['name']}: no unique clock region in the sidecar")
        of[p["name"]] = tags[0]
    groups = {}
    for n, tag in of.items():
        groups.setdefault(tag, []).append(n)
    renamed = {tag: m[0] for tag, m in groups.items() if len(m) == 1 and tag != m[0]}
    if renamed:
        raise ValueError(f"single-instance regions not named after their instance: {list(renamed.items())[:4]}")
    ca = sidecar["count_aligned"]
    landed = {r["src"] for r in sidecar["ports"]} | {r["dst"] for r in sidecar["ports"]}
    parts = {k: v for k, v in ca["parts"].items() if v["role"] != "origin" or k in landed}
    parts = {k: v for k, v in parts.items() if v["role"] != "origin"} | {
        v["src"]: ca["parts"][v["src"]] for v in parts.values() if v["role"] == "relay" and v["src"] in ca["parts"]}
    collector = sidecar["collector"]
    intent = dict(monitor=collector["monitor"], observer=collector["observer"],
                  regions={t: m for t, m in sorted(groups.items()) if len(m) > 1})
    lock = dict(schema=LOCK_SCHEMA, migrated_from_sidecar_sha256=sidecar_sha, bind_schema=ca["schema"],
                period_ps=ca["period_ps"], root=ca["root"], pad=ca["pad"], root_settle_cycles=ca["root_settle_cycles"],
                parts=parts, regions={v["region"]: ca["regions"].get(v["region"], {}) for v in parts.values()},
                sched_lat={k: int(v["sched_lat"]) for k, v in sorted(ca["ports"].items())})
    return intent, lock
