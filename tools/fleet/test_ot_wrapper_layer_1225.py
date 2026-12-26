"""WRAPPER 12-25: the layer ceiling is also checked when the runner stands in a script that the command only names (S81-SLICE core E, dsdv_eng_rr_e_hw16: `bash engc_grt.sh`, M6, admitted)."""
import os
import subprocess
import sys
from types import SimpleNamespace

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_m12_hold as H  # noqa: E402

ENGC = """#!/bin/bash
# core E, counting kit: global route only, then look at overflow, hold and clock slew
set -u; W={W}; K=$W/dsdv_eng_rr_e_hw16
export OT_ORFS_IMAGE=openroad/orfs:asap7lock-ot6
bash $K/run_kit.sh $K {GOAL} 40 16; echo "ENGC_GRT_END $?"
"""


@pytest.fixture(autouse=True)
def _env(monkeypatch):
    for k in ("OT_ALLOW_LOW_STACK", "OT_ALLOW_LOW_STACK_REASON", "OT_LAYER_PROBE"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setattr(H, "EXCEPTIONS", "/nonexistent")


def lane(tmp, layer="M6", goal="grt", text=None, unit="dsdv_eng_rr_e_hw16"):
    w = tmp / "engc"
    (w / unit).mkdir(parents=True, exist_ok=True)
    (w / unit / "config.mk").write_text(f"export MIN_ROUTING_LAYER = M2\nexport MAX_ROUTING_LAYER = {layer}\n")
    (w / unit / "run_kit.sh").write_text("#!/bin/bash\ntrue\n")
    (w / "go.sh").write_text((text or ENGC).replace("{W}", str(w)).replace("{GOAL}", goal))
    return str(w)


@pytest.mark.parametrize("cmd", [["bash", "{W}/go.sh"], ["bash", "go.sh"], ["bash", "-c", "cd {W} && bash go.sh > go.log 2>&1"], ["nice", "bash", "-x", "{W}/go.sh"], ["{W}/go.sh"]])
def test_the_core_e_script_is_held(tmp_path, cmd):
    w = lane(tmp_path)
    why = H.refusal(w, [c.replace("{W}", w) for c in cmd])
    assert why.startswith("HELD (LAYER-DEFAULT 12-17)") and "M6" in why and "dsdv_eng_rr_e_hw16" in why, why


@pytest.mark.parametrize("layer, goal", [("M9", "grt"), ("M11", "route"), ("M6", "cts"), ("M6", "place")])
def test_a_high_ceiling_or_a_step_that_does_not_route_is_admitted(tmp_path, layer, goal):
    w = lane(tmp_path, layer, goal)
    assert H.low_refusal(w, ["bash", w + "/go.sh"]) == ""


def test_the_reason_on_record_still_admits(tmp_path, monkeypatch):
    w = lane(tmp_path)
    monkeypatch.setenv("OT_ALLOW_LOW_STACK", "1")
    monkeypatch.setenv("OT_ALLOW_LOW_STACK_REASON", "the user's answer of 12-26")
    assert H.refusal(w, ["bash", w + "/go.sh"]) == ""


@pytest.mark.parametrize("text", [
    'K=${1:-{W}/dsdv_eng_rr_e_hw16}\nbash "$K/run_kit.sh" "$K" grt',
    'D=$(dirname "$0")\nbash $D/dsdv_eng_rr_e_hw16/run_kit.sh $D/dsdv_eng_rr_e_hw16 route',
    'D="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"\nbash $D/dsdv_eng_rr_e_hw16/run_kit.sh $D/dsdv_eng_rr_e_hw16 route',
    'for u in dsdv_other dsdv_eng_rr_e_hw16; do bash {W}/$u/run_kit.sh {W}/$u finish; done',
    'bash {W}/inner.sh {W}/dsdv_eng_rr_e_hw16',
    'K={W}/nothing; K={W}/dsdv_eng_rr_e_hw16\nbash $K/run_kit.sh $K \\\n  grt',
])
def test_forms_a_script_can_name_its_kit_in(tmp_path, text):
    w = lane(tmp_path, text=text)
    (tmp_path / "engc/inner.sh").write_text("K=$1\nbash $K/run_kit.sh $K route\n")
    if "dsdv_other" in text:
        lane(tmp_path, "M9", text=text, unit="dsdv_other")
    why = H.refusal(w, ["bash", w + "/go.sh"])
    assert "M6" in why and "dsdv_eng_rr_e_hw16]" in why, why


def test_a_kit_the_script_does_not_reveal_is_refused_as_unreadable(tmp_path):
    w = lane(tmp_path, text='K=$(cat {W}/which)\nbash $K/run_kit.sh $K route')
    assert "HOLD-UNREADABLE" in H.refusal(w, ["bash", w + "/go.sh"])


@pytest.mark.parametrize("layer, held", [("M9", False), ("M7", True)])
def test_a_kit_mounted_into_a_container_is_found(tmp_path, layer, held):
    """DIE-HEAD-QC run_gap20_dhq.sh: the make line stands in the container, the kit is its /work"""
    w = lane(tmp_path, layer, text="""K=$1;G=${2:-finish};docker run --rm --name gap_$(basename $K)_$$ -v "$K":/work openroad/orfs:asap7lock-ot6 bash -c "cd /OpenROAD-flow-scripts && source env.sh >/dev/null 2>&1; make -C flow DESIGN_CONFIG=/work/config.mk $G" """)
    why = H.refusal(w, ["bash", "go.sh", w + "/dsdv_eng_rr_e_hw16", "finish"])
    assert ("M7" in why) == held and bool(why) == held, why


def test_comments_and_other_scripts_hold_nothing(tmp_path, capsys):
    w = lane(tmp_path, text='# bash {W}/dsdv_eng_rr_e_hw16/run_kit.sh {W}/dsdv_eng_rr_e_hw16 route\npython3 -I {W}/look.py')
    assert H.refusal(w, ["bash", w + "/go.sh"]) == ""
    assert H.refusal(w, ["bash", w + "/gone.sh"]) == "" and "gone.sh could not be read" in capsys.readouterr().err


def test_a_script_on_the_build_host_is_read_there(tmp_path):
    w = lane(tmp_path)
    remote = tmp_path / "remote"
    os.rename(w, remote)
    asked = []

    def ssh(argv, **kw):
        asked.append(argv[-2])
        r = subprocess.run(["bash", "-c", argv[-1].replace(w, str(remote))], capture_output=True, text=True)
        return SimpleNamespace(stdout=r.stdout, returncode=0)
    why = H.refusal(w, ["bash", w + "/go.sh"], hosts=["epyc13"], run=ssh)
    assert "M6" in why and set(asked) == {"epyc13"}, why


def test_a_script_that_calls_itself_ends(tmp_path):
    w = lane(tmp_path, text="bash {W}/go.sh\nbash {W}/go.sh again")
    assert H.refusal(w, ["bash", w + "/go.sh"]) == ""


GEN = """#!/bin/bash
say(){ echo "$(date) $*" | tee -a gen.log; }
stop(){ say "STOP $*"; exit 2; }
cond(){ if [ $MODE = dry ]; then say "would stop: $*"; else stop "$*"; fi; }
MODE=$1; WD={W}/new; W="built as the family's M11 kits; full settings"
python3 kit_wave.py run-item $WD/spec.json > $WD/gen.log 2>&1 || stop "no kit: run_kit.sh would not start"
K=$WD/kit; [ -f $K/run_kit.sh ] || stop "no run_kit.sh beside the kit"
v=$(grep -l OT_X $K $WD/run_kit.sh); [ -n "$v" ] || cond "stage file: run_kit.sh would leave out setup and hold repair"
say "KIT_READY $K"; [ $MODE = place ] || exit 0
"""


def test_a_script_that_only_names_the_runner_in_text_is_admitted(tmp_path):
    """KV-PV 12-25: a kit generation was refused (HOLD-UNREADABLE), the kit had no config.mk yet"""
    w = lane(tmp_path, text=GEN + 'ot-run --mem 40 --dir $K -- bash $K/run_kit.sh $K route > place.log\n')      # that ot-run is asked again when it runs
    os.mkdir(w + "/new")
    assert H.refusal(w + "/new", ["bash", w + "/go.sh", "dry"]) == ""


@pytest.mark.parametrize("text", [
    'run(){ echo "+ $*"; "$@"; }\nrun bash {W}/dsdv_eng_rr_e_hw16/run_kit.sh {W}/dsdv_eng_rr_e_hw16 grt',             # a function that runs its arguments
    'say(){ bash "$@"; }\nsay {W}/dsdv_eng_rr_e_hw16/run_kit.sh {W}/dsdv_eng_rr_e_hw16 grt\nsay(){ echo "$*"; }',       # defined twice
    'say(){ echo "$*"; }\nsay "$(bash {W}/dsdv_eng_rr_e_hw16/run_kit.sh {W}/dsdv_eng_rr_e_hw16 grt)"',                    # the call stands inside the text
    'W=/other; WD={W}; K=$WD/dsdv_eng_rr_e_hw16\nbash $K/run_kit.sh $K grt',                                            # $WD is not $W with a D behind it
    'N="the family\'s kit"; K={W}/dsdv_eng_rr_e_hw16\n: $N; bash $K/run_kit.sh $K grt',                                 # a quote in a value does not swallow the next command
])
def test_a_real_call_is_still_held(tmp_path, text):
    w = lane(tmp_path, text="#!/bin/bash\n" + text + "\n")
    why = H.refusal(w, ["bash", w + "/go.sh"])
    assert "M6" in why and "dsdv_eng_rr_e_hw16" in why, why


def test_an_ot_run_named_directly_is_still_judged(tmp_path):
    w = lane(tmp_path)
    k = w + "/dsdv_eng_rr_e_hw16"
    assert "M6" in H.refusal(w, ["ot-run", "--dir", k, "--", "bash", k + "/run_kit.sh", k, "grt"])


# a value that goes on over lines, as S81-STREET's t29_streets.sh has it (12-26): only its first word stands on the assignment's line
MULTILINE = """S={W}; T=$S/dsdv_eng_rr_e_hw16
V='import sys,json; R=sys.argv[1]; sys.path[:0]=[R+"/tools",R]
import schema; json.dump(list(map(str,schema.validate(json.load(open(sys.argv[2]))))),open(sys.argv[3],"w"))'
python3 -I -c "$V" $S "$1" "$S/err.json" > "$S/err.log" 2>&1 & VP=$!
stop() { echo "STOP $1"; [ -n "${2:-}" ] && tail -6 "$2" | cut -c1-300; exit 1; }
AW=" ${ALLOW:-} "; D=(); for w in ${T29W-}; do case "$AW" in *" $w "*) ;; *) D+=(--allow "$w");; esac; done
if L "$S/a.json" t29 "${D[@]}" > "$S/t29.log" 2>&1; then grep "^raise" "$S/t29.log" | sort > "$S/t29.r"; comm -23 "$S/t28.r" "$S/t29.r" | sed "s/^raise/T28 ONLY (T29 lane filling):/"; echo "extra cycles $(tail -1 "$S/level.log" | sed 's/.*cycles //'), without the words $(tail -1 "$S/t29.log" | sed 's/.*cycles //')"; else echo "note not available (see t29.log)"; fi
for r in 1 2 3; do
  python3 -I $S/a.py "$1" "$S/b$r.json" > "$S/a.log" 2>&1 || stop "round $r (a)" "$S/a.log"
  python3 -I $S/b.py "$S/b$r.json" > "$S/b.log" 2>&1 || stop "it's not legal (b)" "$S/b.log"; tail -1 "$S/b.log" | sed "s/$/ (round $r)/" | sed 's/a b/c d/'
done
{LAST}
"""


@pytest.mark.parametrize("quote", ["'", '"'])
def test_a_plan_script_with_a_value_over_several_lines_is_no_routing_run(tmp_path, quote):
    text = MULTILINE.replace("{LAST}", 'echo "done (all)"')
    if quote == '"':
        text = text.replace("V='import sys,json; R=sys.argv[1]; sys.path[:0]=[R+\"/tools\",R]", 'V="import sys,json; R=sys.argv[1]').replace('open(sys.argv[3],"w"))\'', 'open(sys.argv[3]))"')
    w = lane(tmp_path, text=text)
    runs, _ = H.wrapped_runs(w, ["bash", w + "/go.sh", "/x/plan.json"])
    assert runs == [] and H.refusal(w, ["bash", w + "/go.sh", "/x/plan.json"]) == ""


@pytest.mark.parametrize("last", ["bash $T/run_kit.sh $T grt", 'bash "$S/dsdv_eng_rr_e_hw16/run_kit.sh" "$T" route', "K=$T; bash $K/run_kit.sh $K finish", "cd $T && make 5_2_route",
                                  'bash -c "bash $T/run_kit.sh $T route"', "for u in dsdv_eng_rr_e_hw16; do bash $S/$u/run_kit.sh $S/$u route; done"])
def test_a_routing_build_behind_such_a_value_is_still_held(tmp_path, last):
    w = lane(tmp_path, text=MULTILINE.replace("{LAST}", last))
    assert H.refusal(w, ["bash", w + "/go.sh", "/x/plan.json"]).startswith("HELD")


def test_a_routing_build_inside_the_value_run_by_a_shell_is_held(tmp_path):
    w = lane(tmp_path, text="T={W}/dsdv_eng_rr_e_hw16\nbash -c 'cd {W}\nbash {W}/dsdv_eng_rr_e_hw16/run_kit.sh {W}/dsdv_eng_rr_e_hw16 route'\n")
    assert H.refusal(w, ["bash", w + "/go.sh"]).startswith("HELD")
