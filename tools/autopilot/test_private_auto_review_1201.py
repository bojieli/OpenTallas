import json
import auto_visual_review as AVR
from test_auto_visual_review import info


def mk(tmp, name, verdict=None, reviewer=None):
    d = tmp / "autopilot" / "private_visual_requests" / name
    d.mkdir(parents=True)
    q = dict(schema="placement-visual-request.v1", die="s81", item=name, attempt="spec", kit="h:/k/" + name, stage_fingerprint="f",
             odb_sha256="o", request_id=name, request_dir="/r", spec_path="/r/spec.json", spec_sha256="s", controller="c", ready_at=1000.0,
             auto_geom="h:/k/geom/place-1/auto_geom.png")
    (d / "visual_request.json").write_text(json.dumps(q))
    if verdict:
        r = {k: q[k] for k in AVR.IDENTITY}
        r.update(verdict=verdict, **({"reviewer": reviewer} if reviewer else {}))
        (d / "visual_review.json").write_text(json.dumps(r))
    return d


def run(tmp, infos, st=None):
    (tmp / "lanes").mkdir(exist_ok=True)
    calls = []
    cnt = AVR.private_review_pass({}, {} if st is None else st, info_fn=lambda k, g: dict(infos[k], images={"layout.png": "a" * 64}),
                                  resume_fn=lambda q, a: calls.append(q["item"]) or "QUEUED unit-" + q["item"], alias_fn=lambda n: "h",
                                  coord=tmp, now=2000.0, commit=False)
    return cnt, calls


def test_accept_resumes_once_and_measured_blocker_waits(tmp_path):
    a, b = mk(tmp_path, "a"), mk(tmp_path, "b")
    st = {}
    cnt, calls = run(tmp_path, {"h:/k/a": info(-80), "h:/k/b": info(-900, 100)}, st)
    assert (cnt["GOOD"], cnt["HELD"], calls) == (1, 1, ["a"])
    assert json.loads((a / "visual_review.json").read_text())["verdict"] == "GOOD" and not (b / "visual_review.json").exists()
    assert run(tmp_path, {}, st)[1] == []


def test_retired_model_rejection_superseded_lane_bad_kept(tmp_path):
    a, b, c = mk(tmp_path, "a", "ISSUES"), mk(tmp_path, "b", "BAD", "SOME-LANE"), mk(tmp_path, "c")
    (tmp_path / "lanes").mkdir()
    (tmp_path / "lanes" / "GEOM-REVIEW.md").write_text(
        "- 2030-01-01 00:00 PST GEOM VERDICT [LANE-X] s81/c attempt_0: BAD kit=h:/k/c . measured\\n")
    cnt, calls = run(tmp_path, {"h:/k/" + n: info(-80) for n in "abc"})
    assert calls == ["a"] and (a / "visual_review.superseded.json").exists()
    assert json.loads((b / "visual_review.json").read_text())["verdict"] == "BAD"
    assert json.loads((c / "visual_review.json").read_text())["verdict"] == "BAD"


def test_old_request_ignored(tmp_path):
    mk(tmp_path, "a")
    assert AVR.private_review_pass({}, {}, coord=tmp_path, now=1000.0 + 25 * 3600, commit=False)["GOOD"] == 0


def test_takeover_waits_for_actual_view_of_private_placement(tmp_path, monkeypatch):
    monkeypatch.setenv(AVR.PPV.VIEWED_ROUTE_ENV, "1")
    new = mk(tmp_path, "new")
    measured = mk(tmp_path, "measured", "GOOD", "AUTO-VISUAL-REVIEW measured placement")
    fake = mk(tmp_path, "fake", "GOOD", "CODEX-PLACEMENT-AGENT exact images viewed")
    admitted = mk(tmp_path, "admitted", "GOOD", "AUTO-VISUAL-REVIEW measured placement")
    (admitted / "resume-scheduled.json").write_text("{}")
    cnt, calls = run(tmp_path, {f"h:/k/{name}": info(-80) for name in ("new", "measured", "fake")})
    assert cnt["GOOD"] == 0 and cnt["HELD"] == 3 and calls == []
    assert not (new / "visual_review.json").exists()
    assert not (fake / "resume-scheduled.json").exists()
    (tmp_path / "lanes" / "GEOM-REVIEW.md").write_text(
        "- 2030-01-01 00:00 PST GEOM VERDICT [LANE-X viewed layout] s81/measured attempt_spec: GOOD kit=h:/k/measured\n")
    cnt, calls = run(tmp_path, {"h:/k/new": info(-80), "h:/k/measured": info(-80)})
    assert cnt["GOOD"] == 1 and calls == ["measured"]
    assert json.loads((measured / "visual_review.json").read_text())["reviewer"] == "LANE-X viewed layout"
    assert json.loads((measured / "visual_review.superseded.json").read_text())["reviewer"].startswith("AUTO-VISUAL-REVIEW")


def test_wrapped_port_into_cland_start_line():
    wrapped = ["Startpoint: i_slg_E_N_rsp_d1[970]", "            (input port clocked by fclk_in_x)",
               "Endpoint: u_bound.u_cland_i_slg_E_N_rsp_d1", "          (falling edge-triggered flip-flop)", "Path Group: fclk_in_x"]
    assert AVR.port_into_cland(wrapped)
    assert not AVR.port_into_cland(["Startpoint: u_a/q", "          (rising edge-triggered flip-flop)", "Endpoint: u_cland_b",
                                    "          (input port clocked by x)", "Path Group: clk"])
