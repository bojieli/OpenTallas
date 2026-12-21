"""Refresh geometry in a copied DSDV partition budget for an explicit tap plan.

Leave timing values alone. A sender-min budget is rebound only when the kit
contains the exact plan and the generated hold constraints match byte for byte.
No parent timing result is copied or issued by this helper.
"""
import hashlib
import json
import re
from pathlib import Path

import gen_phys as G
import io_hold_qualification as IO
import kit_contract as KC
import schema as S
import sdc_lint


def stale_receipt(name):
    """Only top-level results belong to the rebuilt partition."""
    return re.fullmatch(
        r"(?:io_hold_parent.*|signoff.*|kit_signoff_bind.*|pg_macro_reach.*|pg_rail_check.*|"
        r"pg_pin_check.*|face_guard.*|pin_audit.*|preflight.*|kit_preflight.*|stage1.*)"
        r"\.(?:json|tsv|rpt|log)(?:\..*)?|s2close|so_out|so_run|stage2|route_done|stage1\.early|"
        r"(?:signoff|stage1)(?:_[0-9]{8}_[0-9]{6}_[0-9]+)?", name
    ) is not None


def timing_inputs(kit, p, tn, pins):
    lint = kit / "sdc_lint.json"
    require(lint.is_file(), "missing hold context")
    ctx = json.loads(lint.read_text())
    expected = sdc_lint._io_hold_ctx(p, tn).get("hold_in_min_ports_ps")
    require(ctx.get("hold_in_min_ports_ps") == expected, "hold port context changed")
    require(ctx.get("ring_clock_ports", []) == sorted(G.ring_writer_clocks(p, tn)), "ring clocks changed")
    require((kit / "constraint.sdc").read_bytes() == G.sdc(p, tn, pins).encode(), "TT or ring constraints changed")
    ff = G.core_tap_ff_sdc(p, tn) + G.edge_clock_latency_tcl(p, tn, "ff")
    overlay = kit / "core_taps_ff.sdc"
    require((overlay.read_bytes() if overlay.exists() else b"") == ff.encode(), "FF constraints changed")
    return expected


def clock_placements(kit, c, b, t, p, tn):
    mk = (kit / "config.mk").read_text().splitlines()
    settings = [r for r in mk if "IO_CONSTRAINTS" in r and not r.lstrip().startswith("#")]
    require(settings == ["export IO_CONSTRAINTS = /work/io.tcl"], "ambiguous IO_CONSTRAINTS")
    physical, error = KC._physical_clock_layer(b)
    require(not error and physical == p.layer_budget["partition_signal_max"], "physical clock layer differs")
    landing = kit / "landing_contract.json"
    expected = G.landing_contract_metadata(p, tn) if c.get("landing_contract") else None
    require((json.loads(landing.read_text()) if landing.exists() else None) == expected,
            "landing contract differs")
    for tap in b["clock"]["core_taps"]:
        core = next((v for v in t.get("hard_cores", []) if G._core_is(v, tap["inst"])), {})
        access = core.get("clock_entry_access")
        require(access == tap.get("clock_entry_access") and (not access or access["pin"] == tap["pin"]),
                "core clock access changed")
    errors, report = KC._partition_clock_pin_geometry(kit, b)
    require(not errors, str(errors[:3]))
    ports = {r["name"] for r in b["clock"]["taps_snapped"] + b["clock"].get("edge_clocks", [])}
    active = [n.strip("{}") for n in re.findall(r"^\s*place_pin\s+-pin_name\s+(\S+)", (kit / "io.tcl").read_text(), re.M)]
    require(all(active.count(n) == report["placements"].get(n) == 1 for n in ports), "missing or duplicate physical clock")
    return ports


def require(ok, message):
    if not ok:
        raise ValueError("partition budget refresh refused: " + message)


def index(rows, key):
    by_name = {r[key]: r for r in rows}
    require(len(by_name) == len(rows), "duplicate " + key)
    return by_name


def refresh(kit, plan, tn):
    kit, plan = Path(kit), Path(plan)
    require(not any(stale_receipt(f.name) for f in kit.iterdir()), "stale signoff receipt")
    path = kit / "budget.json"
    require(not path.is_symlink(), "symlinked budget")
    before = path.read_bytes()
    b = json.loads(before)
    staged = kit / "kit_plan.json"
    require(staged.is_file() and staged.read_bytes() == plan.read_bytes(), "staged plan differs")
    p = S.Plan(S.load(plan), plan)
    t = p.types[tn]
    c = t["clock"]
    old = b["clock"]
    require(b["schema"] == "opentallas.die_plan.partition_budget.v1" and
            (b["die"], b["type"], b["module"]) == (p.name, tn, t["module"]), "kit identity differs")
    require(b["period_ps"] == p.die["period_ps"] and b["pins"] == len(json.loads((kit / "pins.json").read_text())),
            "period or pin count changed")
    require(c["tap_mode"] == "explicit",
            "only explicit layouts are supported")
    require(not any(k in b for k in ("master_plan", "bump_ports", "hold_demand_die_sta")), "unsupported obligations")
    binding = G.insertion_binding(p, tn)
    for k, field in (("tt", "insertion_ps"), ("ff", "insertion_ff_ps"), ("early_tap_ps", "parent_early_tap_ps")):
        require(binding[k] == old[field], "clock timing changed")
    require(p.clock["insertion_tol_ps"] == old["insertion_tol_ps"] and
            p.clock["insertion_ps"] == old["common_latency_ps"], "clock budget changed")
    for corner, keys in [("TT", ("early_ps", "insertion_ps")), ("FF", ("early_ff_ps", "insertion_ff_ps"))]:
        prior = [(r["port"], r["inst"], r["pin"], r[keys[0]], r[keys[1]]) for r in old["core_taps"]]
        require(sorted(prior) == sorted(G.core_tap_rows(p, tn, corner)), "early core timing or identity changed")
    area = [r for r in (kit / "config.mk").read_text().splitlines() if re.search(r"\bDIE_AREA\b", r)]
    require(len(area) == 1 and re.fullmatch(r"export DIE_AREA = [0-9. ]+", area[0]) and
            [float(x) for x in area[0].split()[3:]] == [0, 0, *t["outline_um"]], "physical outline differs")
    previous = b["outline_um"]
    b["outline_um"] = t["outline_um"]
    grid, rows = G.budget_tap_rows(p, tn)
    snap = G.clock_tap_pin_metadata(p, tn)
    edges = [dict(name=n, xy=[x, y], period_mult=m) for n, x, y, m in G.edge_clock_pins(p, tn)]
    for key, data in (("taps", rows), ("taps_snapped", snap), ("edge_clocks", edges)):
        a, z = index(old.get(key, []), "name"), index(data, "name")
        require(a.keys() == z.keys(), key + " ports changed")
        if key == "edge_clocks":
            require(all(a[n]["period_mult"] == z[n]["period_mult"] for n in a), "clock multiplier changed")
        if data:
            old[key] = data
    old["sink_taps"] = G.T.report(p, tn)["taps"]
    require(index(old["sink_taps"], "name").keys() == index(rows, "name").keys(), "sink taps differ")
    old.update(tap_um=c["tap_um"], tap_mode=c["tap_mode"], tap_pitch_um=S.tap_pitch(p, tn), grid_taps=grid)
    hold_ports = timing_inputs(kit, p, tn, json.loads((kit / "pins.json").read_text()))
    parent = None
    if "io_hold" in b:
        h = b["io_hold"]
        require(set(h) == {"mode", "requires_parent", "plan_sha256"} and h["mode"] == "sender_min"
                and h["requires_parent"] is True and G.io_hold_mode(p, tn) == "sender_min", "unsupported hold mode")
        require(hold_ports and isinstance(h["plan_sha256"], str) and re.fullmatch("[a-f0-9]{64}", h["plan_sha256"]), "missing hold proof inputs")
        constraints = G.io_hold_tcl(p, tn)
        require(constraints and (kit / "io_hold.tcl").read_bytes() == constraints.encode(), "hold constraints changed")
        parent = {"previous": h["plan_sha256"], "required": IO.plan_digest(p.raw)}
        h["plan_sha256"] = parent["required"]
    else:
        require(not hold_ports and not G.io_hold_tcl(p, tn) and not G.ring_hold_obligation(p, tn) and not (kit / "io_hold.tcl").exists(),
                "hold obligations missing")
    ports = clock_placements(kit, c, b, t, p, tn)
    after = (json.dumps(b, indent=1) + "\n").encode()
    path.write_bytes(after)
    return dict(before=hashlib.sha256(before).hexdigest(), after=hashlib.sha256(after).hexdigest(),
                old_outline_um=previous, outline_um=b["outline_um"], clocks=len(ports), parent_hold=parent)
