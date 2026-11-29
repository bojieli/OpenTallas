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
    ("die_plan/bind_fast.py", r"^DEFAULT_HOSTS = ", ("epyc9", "epyc10")),
    ("die_plan/long_leg_census.py", r"^GEN_HOSTS = ", ("epyc9", "epyc10")),
    ("explorer/server.py", r"^PROBE_HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/auto_clean_hub.py", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/counted_view_canary.py", r"^HOSTS = ", ("epyc9", "epyc10")),
    ("fleet/disk_rate.py", r"^HOSTS = ", ("epyc9", "epyc10")),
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
    ("fleet/ot-run", r"^DIE_PREFER = ", ("epyc7", "epyc10")),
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


def test_terminated_constant():
    import importlib.util
    spec = importlib.util.spec_from_file_location("host_caps_t", T / "fleet" / "host_caps.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    assert m.TERMINATED_HOSTS == ("epyc11", "epyc12")
    assert not set(m.TERMINATED_HOSTS) & set(m.HOSTS)
