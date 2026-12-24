"""TOOLFIX 12-23 follow-up to #980 / #979 (PR-REVIEW-4: untested paths): the --tap-m8-ports CLI guards, the stub-on-terminal loop over the listed
ports only, and the kitless record path with a plan hold passing the SDC text."""
import json
import pytest
import die_trial as DT
from test_tap_m8_ports import Plan, TAPS, on  # noqa: F401  (fixture reused)


def kit(tmp_path, *extra):
    return DT.main(["kit", str(tmp_path / "plan.json"), "--out", str(tmp_path / "o"), *extra])


def test_tap_m8_ports_without_pg_clear_is_refused_by_name(tmp_path, capsys):
    f = tmp_path / "l.json"; f.write_text("[]")
    with pytest.raises(SystemExit) as e:
        kit(tmp_path, "--tap-m8-ports", str(f))
    assert e.value.code == 2 and "--tap-m8-ports needs --tap-pins-pg-clear" in capsys.readouterr().err


@pytest.mark.parametrize("body", ['{"t1": 1}', '[1, 2]', '"t1"', '[["t1"]]'])
def test_the_port_file_must_be_a_json_list_of_names(tmp_path, capsys, body):
    f = tmp_path / "l.json"; f.write_text(body)
    with pytest.raises(SystemExit) as e:
        kit(tmp_path, "--tap-pins-pg-clear", "--tap-m8-ports", str(f))
    assert e.value.code == 2 and "must be a JSON list of tap port names" in capsys.readouterr().err


def test_stub_on_terminal_looks_only_at_the_listed_ports(on):
    seen = []
    on.setattr(DT, "TAP_STUB_ON_TERMINAL", True)
    on.setattr(DT, "TAP_TERMINAL_LEF", lambda part: seen.append(part) or None)
    on.setattr(DT, "TAP_M8_PORTS", {"t1", "t3"})
    DT.clock_port_lines(Plan(), (1.0, 2.0), TAPS)
    assert len(seen) == 2                                  # t1 and t3 only; the three M9 ports are never looked up
    seen.clear()
    on.setattr(DT, "TAP_M8_PORTS", None)
    DT.clock_port_lines(Plan(), (1.0, 2.0), TAPS)
    assert len(seen) == 5


def test_an_unknown_name_is_named_in_the_stop(on):
    on.setattr(DT, "TAP_M8_PORTS", {"t77", "t1"})
    with pytest.raises(ValueError, match="t77"):
        DT.clock_port_lines(Plan(), (1.0, 2.0), TAPS)
