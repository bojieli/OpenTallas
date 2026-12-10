"""epyc11 / epyc12 were terminated by the provider (hub ruling ce7430c98577): no live host list, default or probe list may name them.
epyc9 / epyc10 are back and must stay where they were.  Per-host capability tables (host_caps, die_disk_peaks) and history text are not live lists."""
import re
from pathlib import Path

T = Path(__file__).resolve().parents[1]
GONE = re.compile(r"epyc1[12](?![0-9])")

# (file under tools/, regex naming the line that holds the live list, hosts that must still be in it)
LISTS = [
    ("auto_owner/stall_watch.py", r"^LIVE_HOSTS = ", ("epyc9", "epyc10")),
    ("autopilot/apply_reviewed_tree_marker.py", r"^FLEET_POOL = ", ("epyc9", "epyc10")),
    ("autopilot/auto_export.py", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("autopilot/bind_doom.py", r"OT_FLEET_HOSTS", ("epyc9", "epyc10")),
    ("autopilot/derive_gen_hosts.py", r"^HOSTS = ", ("epyc7",)),
    ("autopilot/failfast_scan.py", r"^DEFAULT_HOSTS = ", ("epyc9", "epyc10")),
    ("autopilot/flow_health.py", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("autopilot/flow_health.py", r"^NOPROG_HOSTS = ", ("epyc9", "epyc10")),
    ("autopilot/host_health.py", r"^HEALTH_PROBE_HOSTS = ", ("epyc9", "epyc10")),
    ("autopilot/live_tree.py", r"^FLEET = ", ("epyc9", "epyc10")),
    ("autopilot/noprog_watchdog.py", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("autopilot/noprog_watchdog.py", r"^ECO_KIT_HOSTS = ", ("epyc10",)),
    ("autopilot/orphan_scan.py", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("autopilot/wave_jobs.py", r"^FLEET = ", ("epyc9", "epyc10")),
    ("class_track/cut_pipeline.sh", r"^HOSTS=", ("epyc10",)),
    ("vis_reown/agg.py", r"^LIVE_HOSTS = ", ("epyc9", "epyc10", "epyc13")),
    ("die_plan/bind_fast.py", r"^DEFAULT_HOSTS = ", ("epyc9", "epyc10")),
    ("die_plan/long_leg_census.py", r"^GEN_HOSTS = ", ("epyc9", "epyc10")),
    ("explorer/server.py", r"^PROBE_HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/auto_clean_hub.py", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/counted_view_canary.py", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/disk_rate.py", r"^HOSTS = HUBID\.build_hosts\(\)", ()),
    ("fleet/ot_hub.py", r"^DEFAULT_BUILD_HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/host_caps.py", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/install_git_history_shim.sh", r"^HOSTS=", ("epyc9", "epyc10")),
    ("fleet/orphan_watch.py", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/ot-autoclean.py", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/ot-copy-reaper-hub", r"HOSTS=\$\{REAP_HOSTS", ("epyc9", "epyc10")),
    ("fleet/ot-lifecycle.py", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/ot-lifecycle.py", r"^\s+hosts = \{", ("epyc9", "epyc10")),
    ("fleet/ot-reserve", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/ot-run", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/ot-run", r"^HOST_ROLE = ", ("epyc9", "epyc10")),
    ("fleet/ot-run", r"^_RSH = ", ("epyc9", "epyc10")),
    ("fleet/ot-run", r"\"OT_RUN_ROOT_SCRATCH_FLOOR_GB_HOSTS\", ", ("epyc9", "epyc10")),
    ("fleet/ot-run", r"\"OT_RUN_ROOTFS_MIN_FREE_GB_HOSTS\", ", ("epyc9", "epyc10")),
    ("fleet/ot-run", r"^DIE_PREFER = ", ("epyc9", "epyc10")),
    ("fleet/ot-run", r"^SPILL_DST_ROOT_FLOOR = ", ("epyc9", "epyc10")),
    ("fleet/ot-sizes-sync", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/ot-tools-sync", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/ot-tools-sync", r"^GEN_SMOKE_HOSTS = ", ("epyc7", "epyc8")),
    ("fleet/ot-tree-fork", r"^HOLDER_HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/ot_autoclean.py", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/protect_sync.py", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/release_tree_plan.py", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/signed_store_ingest.py", r"^LIVE = ", ("epyc9", "epyc10")),
    ("fleet/tool_copies.py", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("flow_canary/placement_review.py", r"^ADMISSION_HOSTS = ", ("epyc10",)),
    ("precheck/adv_cache_refresh.sh", r"^HOSTS=", ("epyc9", "epyc10")),
    ("route_results.py", r"^DEFAULT_HOSTS = ", ("epyc9", "epyc10")),
]


def code(line):
    return re.split(r"\s+#\s", line, maxsplit=1)[0]


def test_no_live_host_list_names_a_terminated_host():
    seen = 0
    for rel, pat, must in LISTS:
        lines = [code(l) for l in (T / rel).read_text().splitlines() if re.search(pat, l)]
        assert lines, f"{rel}: no line matches {pat}"
        for l in lines:
            seen += 1
            assert not GONE.search(l), f"{rel}: terminated host in live list: {l.strip()}"
            for h in must:
                assert re.search(rf"\b{h}\b", l), f"{rel}: {h} missing from {l.strip()}"
    assert seen >= len(LISTS)


def test_no_host_list_assignment_anywhere_names_a_terminated_host():
    """FLEET-OPS-R5 11-29: the LISTS table above covers the known lists; this scan catches the next one (a module-level *HOSTS / *FLEET / *POOL / LIVE* assignment naming epyc11 / epyc12).
    Guard definitions (TERMINATED / RETIRED / NO_SSH / NO_AVX512 / name maps) are not live lists."""
    guard = re.compile(r"TERMINATED|RETIRED|NO_SSH|NO_AVX|EXCLUDE|BANNED|viable-ram|open-snipe|^\s*#")
    name = re.compile(r"^[A-Z_]*(HOSTS|FLEET|POOL|LIVE|PEERS)[A-Z_]*\s*[:=]")
    bad = []
    for p in sorted(T.rglob("*.py")):
        if p.name.startswith("test_") or "fixtures" in p.parts or "__pycache__" in p.parts:
            continue
        try:
            text = p.read_text(errors="replace")
        except OSError:
            continue
        if "epyc1" not in text:
            continue
        for n, l in enumerate(text.splitlines(), 1):
            c = code(l)
            if name.match(c) and GONE.search(c) and not guard.search(c):
                bad.append(f"{p.relative_to(T)}:{n}: {c.strip()[:120]}")
    assert not bad, "terminated host in a live host list: " + "; ".join(bad)


def test_terminated_constant():
    import importlib.util
    spec = importlib.util.spec_from_file_location("host_caps_t", T / "fleet" / "host_caps.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    assert m.TERMINATED_HOSTS == ("epyc1", "epyc2", "epyc3", "epyc4", "epyc5", "epyc6", "epyc11", "epyc12", "intel1")
    assert not set(m.TERMINATED_HOSTS) & set(m.HOSTS)


def test_runtime_follower_and_qualifier_suite_drop_epyc2_intel1():
    """HOST-RETIRE 12-05 (OWNER): epyc2 and intel1 are terminated; every rt candidate copy to them failed and every qualification went INFRA."""
    sync = (T / "fleet/ot-tools-sync").read_text()
    live = [ln for ln in sync.splitlines() if re.match(r"(GEN_SMOKE_)?HOSTS = ", ln)]
    assert len(live) == 2 and not any(re.search(r"epyc2|intel1", ln) for ln in live), live
    assert not re.search(r"epyc2|intel1", (T / "release/flow_suite.json").read_text())
