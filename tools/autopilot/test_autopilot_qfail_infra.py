"""QFAIL 12-05: host-level earlyoom kill surfacing as make exit 1, and a failed payload tool fetch (exit 99), are infra, not design failures."""
import autopilot as A

EOOM = "ot-heavy: EARLYOOM on dear-crayfish at 2026-12-04T00:18:15-08:00: earlyoom SIGTERM pid 1 docker.real VmRSS 0.0 GiB; unit u, job exit 1.  Host-level kill, not this job's cap"


def test_host_earlyoom_make_exit_1_is_infra_oom():
    log = "FAIL_route make exit 1 (see run_route.log)\n" + EOOM + "\not-run: RAN on epyc2 (unit u): exit 1\nAP_RC=1\n"
    client = A.parse_client_log(log)
    assert client.get("oom_report")
    cls, kind, _ = A.classify({"FAIL_route": "FAIL_route make exit 1 (see run_route.log)"}, client)
    assert (cls, kind) == ("CRASH", "infra-oom")


def test_route_make_fail_without_oom_line_stays_route_failure():
    client = A.parse_client_log("ot-run: RAN on epyc2 (unit u): exit 1\nAP_RC=1\n")
    cls, kind, _ = A.classify({"FAIL_route": "FAIL_route make exit 1 (see run_route.log)"}, client)
    assert (cls, kind) == ("CRASH", "route-make-fail")


def test_payload_tool_fetch_failure_is_notrun():
    log = ("ot-job: NOT RUN: fetch hub:/srv/x/admission_tools/3a08 failed: remote tar rc 255, local tar rc 2\n"
           "ot-run: RAN on epyc10 (unit u): exit 99\nAP_RC=99\n")
    client = A.parse_client_log(log)
    assert client.get("not_run")
    cls, kind, _ = A.classify({}, client)
    assert (cls, kind) == ("CRASH", "infra-notrun")
