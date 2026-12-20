"""FLOW-CLOCK-R7 2026-10-29: shared post-route drive repair (tools/die_plan/post_route_drv) -- the three fixes the R6
HBM bdring canary measured (two-mode session staged, clock-freeze sink masters never resized, <= 2 passes on the
re-extracted RCX), the kit's own runner kept, opt-in only.  The loop runs against a fake `docker` (no OpenROAD)."""
import json
import os
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
PRD = ROOT / "tools" / "die_plan" / "post_route_drv"
NICK = "hbc_x"

FAKE_DOCKER = r'''#!/bin/bash
# fake docker for test_post_route_drv: dispatch on the container command
[ "$1" = ps ] && exit 0
shift
W=; declare -A E
while [ $# -gt 0 ]; do
  case $1 in
    -v)
      case "$2" in
        *:/work) W=${2%:/work} ;;
        *:/b:ro) dbdir=${2%:/b:ro} ;;
        *:/o) outdir=${2%:/o} ;;
      esac
      shift 2 ;;
    --network|-u) shift 2 ;;
    -e) E[${2%%=*}]=${2#*=}; shift 2 ;;
    --*=*) shift ;;
    --rm) shift ;;
    --name|--cpus|--memory|--memory-swap|-w) shift 2 ;;
    *) break ;;
  esac
done
if [[ "${*: -1}" == *"/t/odb_short_scan.py"* ]]; then
  read -r db flag report extra <<< "${E[OT_SHORT_SCAN_ARGS]}"
  [[ "$db" = /b/5_2_route.odb && -s "$dbdir/5_2_route.odb" && "$flag" = --out &&
     "$report" = /o/eco_route_gate.json && -z "$extra" && -d "$outdir" ]] || exit 41
  case "${FAKE_SHORT_SCAN:-clean}" in
    missing) exit 0 ;;
    shorts) echo '{"shorts":1,"short_pairs":1}' > "$outdir/eco_route_gate.json"; exit 3 ;;
    clean) echo '{"shorts":0,"short_pairs":0}' > "$outdir/eco_route_gate.json"; exit 0 ;;
    *) exit 42 ;;
  esac
fi
B=$(ls -d $W/run/results/asap7/*/base 2>/dev/null | head -1)
if [[ "$*" == *"/work/prd_filler_preclean.py"* ]]; then
  echo preclean >> "$FAKE_LOG.order"
  [ "${FAKE_PRECLEAN_MODE:-}" != tool-error ] || exit 42
  python3 -I - "$W" "$B" <<'PY_FAKE_PRECLEAN'
import os,sys,json,hashlib
from pathlib import Path
w,b=map(Path,sys.argv[1:]);source=b/'4_cts_filled.odb';out=b/'4_cts.odb'
out.write_bytes(source.read_bytes()+b' verified cold no-fillers\n')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
n=int(os.environ.get('FAKE_PRECLEAN_REMOVED','2'))
preserved={'nonfiller_instances':1,'ports':0,'nonpg_nets':0,'clock_nets':0,'wire_ops':0}
for k in ['nonfiller_placement_sha256','ports_sha256','nonpg_net_connectivity_and_exact_wire_sha256','clock_connectivity_and_exact_wire_sha256']:preserved[k]='a'*64
m={'schema':'opentallas.prd_filler_preclean.v1','status':'DERIVED_FINAL_SEED_READY_NOT_ADOPTED',
 'preservation_match':True,'source_sha256':sha(source),'output_sha256':sha(out),'output_bytes':out.stat().st_size,
 'tool_sha256':sha(w/'prd_filler_preclean.py'),'instances_before':1+n,'instances_after':1,'removed':n,'allow_empty':True,'preserved':preserved}
mode=os.environ.get('FAKE_PRECLEAN_MODE','')
if mode=='bad-preservation':m['preservation_match']=False
if mode=='bad-source':m['source_sha256']='0'*64
if mode=='bad-output':m['output_sha256']='0'*64
if mode=='bad-tool':m['tool_sha256']='0'*64
if mode=='bad-counts':m['instances_before']+=1
if mode=='bad-clock':del m['preserved']['clock_connectivity_and_exact_wire_sha256']
if mode!='missing':(w/'prd_filler_preclean.json').write_text(json.dumps(m))
PY_FAKE_PRECLEAN
  exit 0
fi
cmd="${*: -1}"
w() { echo "${1/\/work/$W}"; }
case "$cmd" in
  *do-route*)
    p=${E[OT_PRD_PASS]}; echo "$W" >> $FAKE_LOG.route
    echo route >> "$FAKE_LOG.order"
    echo "${E[OT_PRD_PROTECT_NETS]}" >> $FAKE_LOG.protected
    echo "OT_PRD pass $p hook done (sink masters restored ${FAKE_RESTORED:-0})" > $W/run/logs/asap7/$NICK/base/5_1_grt.log
    echo "$p ${E[OT_PRD_FROM]} $(cat $B/4_cts.odb)" >> $FAKE_LOG.from
    for f in 5_1_grt.odb 5_2_route.odb 5_route.odb; do echo "pass $p $f" > $B/$f; done
    if [[ "${E[OT_PRD_FROM]}" = route || "${E[OT_PRD_FROM]}" = final ]]; then   # route-keeping ECO: the pre DB already carries the clock wires
    printf '#CLKDUMP tag pre nets 1 block top\nNET\tclkA\tCLOCK\t2\t64\t0:M3 4:1\nPIN\tclkA\tb0/Y f1/CLK\nINST\tb0\tBUFx4_ASAP7_75t_R\t1\t2\tR0\tLOCKED\n' > $B/clk_freeze_pre.tsv
    else
    printf '#CLKDUMP tag pre nets 1 block top\nNET\tclkA\tCLOCK\t0\t\t\nPIN\tclkA\tb0/Y f1/CLK\nINST\tb0\tBUFx4_ASAP7_75t_R\t1\t2\tR0\tLOCKED\n' > $B/clk_freeze_pre.tsv
    fi
    echo clkA > $B/clk_freeze_nets.txt
    exit ${FAKE_ROUTE_RC:-0} ;;
  *clk_dump_db.tcl*)
    sed 's/tag pre/tag post/; s/\t0\t\t$/\t2\t64\t0:M3 4:1/' $B/clk_freeze_pre.tsv > $(w ${E[OT_OUT]}); exit 0 ;;
  *prd_count.tcl*)
    t=${E[TAG]}; n=$(echo ",$FAKE_COUNTS," | sed -n "s/.*,$t=\([0-9]*\),.*/\1/p")
    s=$(w ${E[SPEF]}); test -f $s || echo "*SPEF rcx of $(cat $(w ${E[ODB]}))" > $s
    echo "$t odb=$(w ${E[ODB]})" >> $FAKE_LOG.count
    echo "OT_PRD_COUNT $t slew ${n:-0} cap 0 placement ok"; exit 0 ;;
  *do-finish*) echo fin > $B/6_final.odb; echo "$W" >> $FAKE_LOG.finish; echo "$cmd" > $W/finish_cmd.txt; exit 0 ;;
  *) exit 0 ;;
esac
'''


def make_kit(tmp, mm=True):
    k = tmp / "kit"
    b = k / "run" / "results" / "asap7" / NICK / "base"
    b.mkdir(parents=True)
    (b / "4_1_cts.odb").write_text("kit ORIGINAL cts\n")
    (b / "5_1_grt.odb").write_text("kit grt\n")
    (b / "5_2_route.odb").write_text("kit routed\n")
    (b / "6_final.spef").write_text("*SPEF kit routed\n")
    (k / "constraint.sdc").write_text("create_clock -period 833 [get_ports clk]\n")
    cfg = "export DESIGN_NICKNAME = %s\nexport ADDITIONAL_LIBS =\n" % NICK
    if mm:
        cfg += "override export OT_HOLD_MM = 1\n"
    (k / "config.mk").write_text(cfg)
    (k / "run_kit_hbm.sh").write_text('#!/bin/bash\n# GOAL=post: sign-off only\necho "post $1 $2" >> "$FAKE_LOG.post"\n')
    return k


def env_with_fake(tmp, **extra):
    bindir = tmp / "bin"
    bindir.mkdir(exist_ok=True)
    d = bindir / "docker"
    d.write_text(FAKE_DOCKER)
    d.chmod(d.stat().st_mode | stat.S_IEXEC)
    env = dict(os.environ, PATH=f"{bindir}:{os.environ['PATH']}", FAKE_LOG=str(tmp / "log"), NICK=NICK)
    env.update({k: str(v) for k, v in extra.items()})
    return env


def mk(kit, out, variant="m10", env=None):
    return subprocess.run(["bash", str(PRD / "prd_mk.sh"), str(kit), str(out), variant, str(ROOT)],
                          capture_output=True, text=True, env=env)


def test_mk_stages_two_mode_session_and_keeps_kit_runner(tmp_path):
    kit = make_kit(tmp_path)
    r = mk(kit, tmp_path / "p1")
    assert r.returncode == 0, r.stdout + r.stderr
    p1 = tmp_path / "p1"
    v = (p1 / "variant.env").read_text()
    assert "OT_HOLD_MM_KIT=1" in v and "OT_ECO_FROM=grt" in v and 'CORNERS=\\"tc bc\\"' in v or 'CORNERS="tc bc"' in v
    assert (p1 / "orfs_hold_mm.py").is_file() and (p1 / "orfs_hold_mm.tcl").is_file()   # fix 1
    assert not (p1 / "run_kit_kv.sh").exists()                                          # no KV runner over a non-KV kit
    assert (p1 / "run_kit_hbm.sh").is_file()
    eco = (p1 / "eco_post.tcl").read_text().splitlines()
    assert eco[:3] == ["source /work/kit_modes_eco.tcl", "source /work/prd_hook.tcl", "kit_modes_eco_done"]
    assert eco[-1] == "if {[llength [info commands ot_clk_freeze_assert]]} {ot_clk_freeze_assert post_chain}"   # S81-CORES-1115
    assert eco[-6] == "source /work/pg_connect.tcl"
    assert "OT_PG_STRICT" in eco[-5] and "getGlobalConnects" in eco[-5] and "ot_pg_connect_all post_route_drv" in eco[-5]
    assert eco[-4] == "ot_pg_require_bound post_route_drv"
    assert eco[-3:-1] == ["source /work/output_net_identity.tcl", "ot_output_net_identity"]   # SPEPRD3 alias cycle
    assert (p1 / "output_net_identity.tcl").is_file()
    assert (p1 / "pg_connect.tcl").read_text() == (ROOT / "tools/die_plan/pg_connect.tcl").read_text()
    base = p1 / "run/results/asap7" / NICK / "base"
    assert (base / "4_cts.odb").read_text() == "kit grt\n" and (base / "6_final.spef").read_text() == "*SPEF kit routed\n"
    assert "set_propagated_clock [all_clocks]" in (base / "4_cts.sdc").read_text()
    assert "override export POST_GLOBAL_ROUTE_TCL = /work/eco_post.tcl" in (p1 / "config.mk").read_text()
    # never relaunched into an existing dir
    assert mk(kit, p1).returncode == 2


def test_mk_maps_standard_cell_libs_to_ff(tmp_path):
    # DIE-KV-46 10-30: an explicit platform INVBUF_LVT TT lib was refused as 'missing FF macro lib'
    kit = make_kit(tmp_path)
    nl = "/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM"
    for f in ("macros/m_tt.lib", "macros/m_ff.lib", "stdlib_lvt/asap7sc7p5t_INVBUF_LVT_TT_nldm_220122.lib.gz",
              "stdlib_lvt/asap7sc7p5t_INVBUF_LVT_FF_nldm_220122.lib.gz"):
        (kit / f).parent.mkdir(parents=True, exist_ok=True)
        (kit / f).write_text("library(x) {}\n")
    libs = (f"/work/macros/m_tt.lib {nl}/asap7sc7p5t_INVBUF_LVT_TT_nldm_220122.lib.gz "
            "/work/stdlib_lvt/asap7sc7p5t_INVBUF_LVT_TT_nldm_220122.lib.gz")
    cfg = (kit / "config.mk").read_text().replace("export ADDITIONAL_LIBS =\n", f"export ADDITIONAL_LIBS = {libs}\n")
    (kit / "config.mk").write_text(cfg)
    r = mk(kit, tmp_path / "p1")
    assert r.returncode == 0, r.stdout + r.stderr
    bc = [l for l in (tmp_path / "p1" / "config.mk").read_text().splitlines() if l.startswith("export BC_LIB_FILES")][-1]
    assert bc.split()[4:] == ["/work/macros/m_ff.lib", f"{nl}/asap7sc7p5t_INVBUF_LVT_FF_nldm_220122.lib.gz",
                              "/work/stdlib_lvt/asap7sc7p5t_INVBUF_LVT_FF_nldm_220122.lib.gz"]
    # a /work copy without its FF twin still fails closed
    (kit / "stdlib_lvt/asap7sc7p5t_INVBUF_LVT_FF_nldm_220122.lib.gz").unlink()
    r = mk(kit, tmp_path / "p2")
    assert r.returncode == 2 and "missing FF macro lib /work/stdlib_lvt/" in r.stdout


def test_mk_keeps_macro_libs_listed_in_tc_lib_files(tmp_path):
    # FLOW-19 10-31 (HBM-CORES-KITS-37): HBM SRAM kits list the macro lib in TC_LIB_FILES, not ADDITIONAL_LIBS; the
    # PRD's TC_LIB_FILES line dropped it (SRAM black-boxed, 544 unconstrained endpoints in the post sign-off)
    kit = make_kit(tmp_path)
    for f in ("macros/ot_sram_a_tt.lib", "macros/ot_sram_a_ff.lib"):
        (kit / f).parent.mkdir(parents=True, exist_ok=True)
        (kit / f).write_text("library(x) {}\n")
    cfg = (kit / "config.mk").read_text().replace("export ADDITIONAL_LIBS =\n", "")
    cfg += ("export TC_LIB_FILES = $(TC_NLDM_LIB_FILES) /work/macros/ot_sram_a_tt.lib\n"
            "export BC_LIB_FILES = $(BC_NLDM_LIB_FILES) /work/macros/ot_sram_a_ff.lib\n")
    (kit / "config.mk").write_text(cfg)
    r = mk(kit, tmp_path / "p1")
    assert r.returncode == 0, r.stdout + r.stderr
    lines = (tmp_path / "p1" / "config.mk").read_text().splitlines()
    tc = [l for l in lines if l.startswith("export TC_LIB_FILES")][-1]
    bc = [l for l in lines if l.startswith("export BC_LIB_FILES")][-1]
    assert tc.split()[3:] == ["$(TC_NLDM_LIB_FILES)", "/work/macros/ot_sram_a_tt.lib"]
    assert bc.split()[3:] == ["$(BC_NLDM_LIB_FILES)", "/work/macros/ot_sram_a_ff.lib"]
    # a kit with no macro lib anywhere is unchanged
    r = mk(make_kit(tmp_path / "k2"), tmp_path / "p2")
    tc = [l for l in (tmp_path / "p2" / "config.mk").read_text().splitlines() if l.startswith("export TC_LIB_FILES")][-1]
    assert r.returncode == 0 and tc.split()[3:] == ["$(TC_NLDM_LIB_FILES)"]


@pytest.mark.parametrize("rhs", ["$(BC_NLDM_LIB_FILES) /work/macros/pk2_BC.lib",
                                  "/work/macros/pk2_BC.lib"])
def test_mk_preserves_explicit_custom_bc_lib_rhs(tmp_path, rhs):
    # Bksel's actual custom TC/BC names do not obey the _tt -> _ff fallback.
    kit = make_kit(tmp_path)
    (kit / "macros").mkdir()
    for name in ("pk2_tc.lib", "pk2_BC.lib"):
        (kit / "macros" / name).write_text("library(x) {}\n")
    cfg = (kit / "config.mk").read_text().replace(
        "export ADDITIONAL_LIBS =\n", "export ADDITIONAL_LIBS = /work/macros/pk2_tc.lib\n")
    (kit / "config.mk").write_text(cfg + f"export BC_LIB_FILES = {rhs}\n")
    r = mk(kit, tmp_path / "p1")
    assert r.returncode == 0, r.stdout + r.stderr
    lines = (tmp_path / "p1/config.mk").read_text().splitlines()
    assert [line for line in lines if line.startswith("export BC_LIB_FILES")][-1] == f"export BC_LIB_FILES = {rhs}"
    assert [line for line in lines if line.startswith("export TC_LIB_FILES")][-1].endswith(" /work/macros/pk2_tc.lib")


def test_mk_refuses_missing_explicit_bc_even_when_tc_exists(tmp_path):
    kit = make_kit(tmp_path)
    (kit / "macros").mkdir()
    (kit / "macros/pk2_tc.lib").write_text("library(x) {}\n")
    cfg = (kit / "config.mk").read_text().replace(
        "export ADDITIONAL_LIBS =\n", "export ADDITIONAL_LIBS = /work/macros/pk2_tc.lib\n")
    (kit / "config.mk").write_text(cfg + "export BC_LIB_FILES = $(BC_NLDM_LIB_FILES) /work/macros/pk2_BC.lib\n")
    r = mk(kit, tmp_path / "p1")
    assert r.returncode == 2 and "missing declared FF macro lib /work/macros/pk2_BC.lib" in r.stdout


def test_mk_no_fanout_limit_by_default(tmp_path):
    # R8: sign-off fanout is WARN-only; a default max_fanout split wide nets with weak buffers (bdring TT setup -22 -> -40)
    kit = make_kit(tmp_path)
    assert mk(kit, tmp_path / "p1").returncode == 0
    assert "OT_MAX_FANOUT=0" in (tmp_path / "p1" / "variant.env").read_text().splitlines()
    r = mk(kit, tmp_path / "p2", env=dict(os.environ, OT_PRD_MAX_FANOUT="24"))
    assert r.returncode == 0, r.stdout + r.stderr
    assert "OT_MAX_FANOUT=24" in (tmp_path / "p2" / "variant.env").read_text().splitlines()
    assert mk(kit, tmp_path / "p3", env=dict(os.environ, OT_PRD_MAX_FANOUT="x")).returncode == 2


def test_mk_refuses_ff_only_variant_on_two_mode_kit(tmp_path):
    kit = make_kit(tmp_path)
    r = mk(kit, tmp_path / "p1", "b10")
    assert r.returncode == 2 and "use variant m" in r.stdout


def test_hook_sink_guard_order():
    s = (PRD / "prd_hook.tcl").read_text()
    order = ["ot_clk_freeze\n", "set_dont_use $lc", "repair_design {*}${_drv_args}", "repair_timing {*}$_st_args",
             "ot_repair_hold_guarded $args", "repair_timing -hold {*}$args", "set ::ot_prd_reverted [ot_prd_sink_revert]", "\ndetailed_placement\n",
             "check_placement", "\nglobal_route -end_incremental", "ot_clk_freeze_assert post_grt"]
    pos = [s.index(x) for x in order]
    assert pos == sorted(pos), list(zip(order, pos))
    assert "ot_prd_spef_arm $::env(RESULTS_DIR)/6_final.spef" in s
    # two-mode kits use the shared chunk-capped hold guard (no -hold in the guarded args: the guard adds it)
    assert "if {[llength [info commands ot_repair_hold_guarded]] && [ot_hold_guard_on]}" in s
    assert "set args [list -hold_margin" in s
    # buffer / inverter / hold-cell families are never made dont_use (repair needs them)
    assert re.search(r"regexp \{\^\(BUF\|INV\|HB\[0-9\]\|CKINV\)\}", s)


def test_hook_family_pattern():
    s = (PRD / "prd_hook.tcl").read_text()
    proc = s[s.index("proc ot_prd_family"):]
    proc = proc[:proc.index("\n}\n") + 3]
    tcl = proc + ("foreach m {DFFHQNx1_ASAP7_75t_R DFFHQNx3_ASAP7_75t_R ICGx2p67DC_ASAP7_75t_R DFFLQNx1_ASAP7_75t_SL "
                  "sram_bank_256x64} { puts [ot_prd_family $m] }\n")
    out = subprocess.run(["tclsh"], input=tcl, capture_output=True, text=True).stdout.split()
    assert out == ["DFFHQNx*_ASAP7_75t_R", "DFFHQNx*_ASAP7_75t_R", "ICGx*_ASAP7_75t_R", "DFFLQNx*_ASAP7_75t_SL",
                   "sram_bank_256x64"]


def run_loop(tmp_path, counts, maxp=2, **extra):
    kit = make_kit(tmp_path)
    p1 = tmp_path / "p1"
    env = env_with_fake(tmp_path, FAKE_COUNTS=counts, **extra)
    assert mk(kit, p1, env=env).returncode == 0
    r = subprocess.run(["bash", str(PRD / "prd_run.sh"), str(p1), "2", "4", str(maxp)], capture_output=True, text=True, env=env)
    res = json.loads((p1 / "prd_result.json").read_text())
    log = lambda k: (tmp_path / f"log.{k}").read_text().split() if (tmp_path / f"log.{k}").exists() else []
    return r, res, log


def test_short_or_missing_scan_stops_before_finish(tmp_path):
    for mode, expected in (("shorts", "3"), ("missing", "2")):
        case = tmp_path / mode
        r, res, log = run_loop(case, "p1_tc=0,p1_bc=0", FAKE_SHORT_SCAN=mode)
        assert r.returncode == 9, r.stdout + r.stderr
        assert res["passes"][0]["short_gate_rc"] == expected
        assert not log("count") and not log("finish") and not log("post")


def test_loop_stops_after_one_clean_pass(tmp_path):
    r, res, log = run_loop(tmp_path, "p1_tc=0,p1_bc=0")
    assert r.returncode == 0, r.stdout + r.stderr
    assert res["passes"][0]["short_gate_rc"] == "0"
    assert len(res["passes"]) == 1 and res["passes"][0]["tc_slew"] == "0" and res["passes"][0]["clk_check_rc"] == "0"
    assert res["final"]["dir"] == str(tmp_path / "p1") and res["final"]["post_runner"] == "run_kit_hbm.sh"
    assert log("route") == [str(tmp_path / "p1")] and log("finish") == [str(tmp_path / "p1")]
    assert log("post") == ["post", str(tmp_path / "p1"), "post"]
    # finish runs in the variant's corners as ONE make word list (R7 canary: unquoted expansion broke 'CORNERS="tc bc"')
    assert 'do-finish CORNER=TC CORNERS="tc bc"' in (tmp_path / "p1" / "finish_cmd.txt").read_text()


def test_final_only_resume_keeps_pass_record(tmp_path):
    r, res, log = run_loop(tmp_path, "p1_tc=0,p1_bc=0")
    p1 = tmp_path / "p1"
    env = env_with_fake(tmp_path, OT_PRD_FINAL_ONLY=p1)
    r2 = subprocess.run(["bash", str(PRD / "prd_run.sh"), str(p1), "2", "4"], capture_output=True, text=True, env=env)
    assert r2.returncode == 0, r2.stdout + r2.stderr
    assert json.loads((p1 / "prd_result.json").read_text())["passes"][0]["tc_slew"] == "0"   # pass record kept
    fin = json.loads((p1 / "prd_result_final.json").read_text())
    assert fin["passes"] == [] and fin["final"]["dir"] == str(p1)
    assert log("route") == [str(p1)] and log("finish") == [str(p1), str(p1)]


def test_post_only_with_signoff_goal(tmp_path):
    kit = make_kit(tmp_path)
    (kit / "run_kit_hbm.sh").unlink()
    (kit / "run_kit.sh").write_text('#!/bin/bash\n# post-synth face_guard; run_kit.sh KITDIR [GOAL=finish]\necho "x" >> "$FAKE_LOG.post"\n')
    p1 = tmp_path / "p1"
    env = env_with_fake(tmp_path, FAKE_COUNTS="p1_tc=0,p1_bc=0")
    assert mk(kit, p1, env=env).returncode == 0
    r = subprocess.run(["bash", str(PRD / "prd_run.sh"), str(p1), "2", "4"], capture_output=True, text=True, env=env)
    res = json.loads((p1 / "prd_result.json").read_text())
    assert r.returncode == 0 and res["final"]["post_runner"] == "-" and not (tmp_path / "log.post").exists()


def test_loop_second_pass_reads_pass1_rcx_and_stops_at_two(tmp_path):
    r, res, log = run_loop(tmp_path, "p1_tc=1038,p1_bc=648,p2_tc=12,p2_bc=3")
    assert r.returncode == 0, r.stdout + r.stderr
    p2 = tmp_path / "p1_p2"
    assert [p["pass"] for p in res["passes"]] == ["1", "2"] and res["passes"][1]["tc_slew"] == "12"
    assert log("route") == [str(tmp_path / "p1"), str(p2)]        # never a third pass
    b2 = p2 / "run/results/asap7" / NICK / "base"
    # pass 2 starts from pass 1's ECO'd GRT DB and repairs on pass 1's re-extracted RCX of its filled route
    assert (b2 / "4_cts.odb").read_text() == "pass 1 5_1_grt.odb\n"
    assert (b2 / "4_1_cts.odb").read_text() == "kit ORIGINAL cts\n"
    assert (b2 / "6_final.spef").read_text().startswith("*SPEF rcx of pass 1 5_route.odb")
    assert res["final"]["dir"] == str(p2) and log("finish") == [str(p2)]
    assert (p2 / "config.mk").read_text().count("# OT_PRD post-route drive repair") == 1


def test_loop_route_failure_stops_without_signoff(tmp_path):
    r, res, log = run_loop(tmp_path, "p1_tc=5", FAKE_ROUTE_RC=2)
    assert r.returncode == 2 and "final" not in res and res["passes"][0]["route_rc"] == "2"
    assert log("finish") == [] and log("post") == []


def test_optional_wire_limit_uses_real_repair_command():
    import subprocess
    source = (PRD / "prd_hook.tcl").read_text()
    start = source.index("set _drv_args")
    end = source.index("repair_design {*}${_drv_args}\n}", start) + len("repair_design {*}${_drv_args}\n}")
    fragment = source[start:end]
    prefix = "set ::env(OT_SLEW_MARGIN) 20\nset _pass 1\nproc repair_design {args} {puts \"CALL $args\"}\n"
    for limit, expected in ((None, "-slew_margin 20 -cap_margin 20"), (100, "-slew_margin 20 -cap_margin 20 -max_wire_length 100")):
        envset = "" if limit is None else f"set ::env(OT_PRD_MAX_WIRE_LENGTH) {limit}\n"
        result = subprocess.run(["tclsh"], input=prefix + envset + fragment, text=True, capture_output=True)
        assert result.returncode == 0 and not result.stderr, result.stderr
        assert f"CALL {expected}" in result.stdout


def test_protected_data_net_survives_both_eco_passes(tmp_path):
    kit = make_kit(tmp_path)
    env = env_with_fake(tmp_path, FAKE_COUNTS="p1_tc=1,p1_bc=1,p2_tc=0,p2_bc=0",
                        OT_PRD_PROTECT_NETS="_003685_ other_exact_net")
    out = tmp_path / "protected"
    assert mk(kit, out, env=env).returncode == 0
    run = subprocess.run(["bash", str(PRD / "prd_run.sh"), str(out), "2", "4"],
                         env=env, text=True, capture_output=True)
    assert run.returncode == 0, run.stdout + run.stderr
    assert (tmp_path / "log.protected").read_text().splitlines() == [
        "_003685_ other_exact_net", "_003685_ other_exact_net"]


def test_stray_protected_net_export_cannot_change_a_pinned_pass(tmp_path):
    kit = make_kit(tmp_path)
    env = env_with_fake(tmp_path, FAKE_COUNTS="p1_tc=0,p1_bc=0")
    out = tmp_path / "pinned"
    assert mk(kit, out, env=env).returncode == 0
    env["OT_PRD_PROTECT_NETS"] = "unrecorded_net"
    run = subprocess.run(["bash", str(PRD / "prd_run.sh"), str(out), "2", "4"],
                         env=env, text=True, capture_output=True)
    assert run.returncode == 0, run.stdout + run.stderr
    assert (tmp_path / "log.protected").read_text().splitlines() == [""]


@pytest.mark.parametrize("name,signal_type,clock_nets,ok", [
    ("_003685_", "SIGNAL", "", True),
    ("missing", "SIGNAL", "", False),
    ("data*", "SIGNAL", "", False),
    ("clk", "CLOCK", "", False),
    ("clk", "SIGNAL", "dbnet", False),
    ("VDD", "POWER", "", False),
])
def test_protected_net_is_exact_data_only(name, signal_type, clock_nets, ok):
    source = (PRD / "prd_hook.tcl").read_text()
    fragment = source[source.index("if {[info exists ::env(OT_PRD_PROTECT_NETS)]"):
                      source.index("global_route -start_incremental")]
    harness = f'''
set ::env(OT_PRD_PROTECT_NETS) {{{name}}}
set ::env(OT_PRD_REPAIR_RC) grt
namespace eval ord {{ proc get_db_block {{}} {{return block}} }}
proc block {{command name}} {{if {{$name eq "missing"}} {{return NULL}}; return dbnet}}
proc dbnet {{command}} {{return {signal_type}}}
proc get_nets {{args}} {{return _003685_}}
proc get_full_name {{obj}} {{return [expr {{"{name}" eq "data*" ? "data0" : "{name}"}}]}}
proc ot_clk_dbnets {{}} {{return {{{clock_nets}}}}}
proc set_dont_touch {{nets}} {{puts "PROTECTED $nets"}}
if {{[catch {{{fragment}}} message]}} {{puts stderr $message; exit 1}}
'''
    run = subprocess.run(["tclsh"], input=harness, text=True, capture_output=True)
    assert (run.returncode == 0) == ok, run.stdout + run.stderr
    assert ("PROTECTED " in run.stdout) == ok


def test_finish_passes_both_mm_corners_as_one_make_argument(tmp_path):
    result, record, log = run_loop(tmp_path, "p1_tc=0,p1_bc=0")
    assert result.returncode == 0, result.stdout + result.stderr
    command = (tmp_path / "p1" / "finish_cmd.txt").read_text()
    command = command[command.index("make DESIGN_CONFIG="):]
    argfile = tmp_path / "make_args.txt"
    prefix = 'make() { printf "%s\\n" "$@" > "$ARGFILE"; }; '
    env = dict(os.environ, ARGFILE=str(argfile), ROUTE_CORNERS='CORNER=TC CORNERS="tc bc"')
    run = subprocess.run(["bash", "-c", prefix + command], env=env, capture_output=True, text=True)
    assert run.returncode == 0, run.stderr
    args = argfile.read_text().splitlines()
    assert "CORNER=TC" in args and "CORNERS=tc bc" in args
    assert 'bc"' not in args
    # Old R7 expanded this variable inside the container: quote characters in
    # its value become data, so word splitting creates a literal bc" target.
    mutant = command.replace('CORNER=TC CORNERS="tc bc"', '$ROUTE_CORNERS')
    bad = subprocess.run(["bash", "-c", prefix + mutant], env=env, capture_output=True, text=True)
    assert bad.returncode == 0, bad.stderr
    broken = argfile.read_text().splitlines()
    assert "CORNERS=tc bc" not in broken and 'bc"' in broken


def test_prd_preserves_original_cts_stage_identity_and_refuses_missing_checkpoint(tmp_path):
    kit=make_kit(tmp_path)
    out=tmp_path/"prd_stage"
    result=mk(kit,out)
    assert result.returncode==0,result.stdout+result.stderr
    base=out/"run/results/asap7"/NICK/"base"
    assert (base/"4_1_cts.odb").read_text()=="kit ORIGINAL cts\n"
    assert (base/"4_cts.odb").read_text()=="kit grt\n"
    # Exercise the real stage-policy selector, rather than a test imitation.
    source=(ROOT/"tools/orfs_hold_mm.tcl").read_text()
    stage=re.search(r"proc ot_hold_stage \{\} \{\n.*?\n\}",source,re.S).group(0)
    script=stage+f'\nset ::env(RESULTS_DIR) {{{base}}}\nputs [ot_hold_stage]\n'
    selected=subprocess.run(["tclsh"],input=script,text=True,capture_output=True,check=True)
    assert selected.stdout.strip()=="grt" and not selected.stderr
    (kit/"run/results/asap7"/NICK/"base/4_1_cts.odb").unlink()
    # DIE-QC-66 11-03: pruned 4_1_cts.odb -> the stage identity comes from the kit's 5_1_grt.odb (post-CTS), recorded
    alt=tmp_path/"grt_identity"
    result=mk(kit,alt)
    assert result.returncode==0,result.stdout+result.stderr
    assert "GRT stage identity from 5_1_grt.odb" in result.stdout
    abase=alt/"run/results/asap7"/NICK/"base"
    assert (abase/"4_1_cts.odb").read_text()=="kit grt\n"
    selected=subprocess.run(["tclsh"],input=stage+f'\nset ::env(RESULTS_DIR) {{{abase}}}\nputs [ot_hold_stage]\n',
                            text=True,capture_output=True,check=True)
    assert selected.stdout.strip()=="grt"
    rec=json.loads((alt/"PRD.json").read_text())
    assert rec["cts_identity"].endswith("5_1_grt.odb (original 4_1_cts.odb absent)")
    assert "cts_identity" not in json.loads((out/"PRD.json").read_text())  # default record unchanged
    # neither checkpoint -> refused, nothing created
    (kit/"run/results/asap7"/NICK/"base/5_1_grt.odb").unlink()
    missing=tmp_path/"missing_cts"
    result=mk(kit,missing)
    assert result.returncode==2 and "lacks 5_1_grt.odb" in result.stdout
    assert not missing.exists()  # never fake a checkpoint or create an invalid vehicle
    # OT_PRD_FROM=route seeds from 5_2_route.odb: that alone is not a stage identity either
    (kit/"run/results/asap7"/NICK/"base/5_2_route.odb").write_text("kit route\n")
    missing2=tmp_path/"missing_cts_route"
    result=subprocess.run(["bash",str(PRD/"prd_mk.sh"),str(kit),str(missing2),"b0",str(ROOT)],
                          env=dict(os.environ,OT_PRD_FROM="route"),capture_output=True,text=True)
    assert result.returncode==2 and "lacks original 4_1_cts.odb and 5_1_grt.odb" in result.stdout
    assert not missing2.exists()


def test_mk_stages_eco_drt_pre_hook_and_chains_kit_hook(tmp_path):
    """FLOW-9 10-30 (KVHEAD-KITS-2 rx259 eco8 SIGSEGVs): DRT of the ECO'd GRT DB runs eco_drt_pre.tcl; a kit's own
    PRE_DETAIL_ROUTE hook still runs after it; the pass-dir guard (OT_PRD header) keeps it single."""
    kit = make_kit(tmp_path)
    assert mk(kit, tmp_path / "p1").returncode == 0
    cfg = (tmp_path / "p1" / "config.mk").read_text()
    assert "override export PRE_DETAIL_ROUTE_TCL = /work/eco_drt_pre.tcl" in cfg and "OT_ECO_DRT_PRE_CHAIN" not in cfg
    assert (tmp_path / "p1" / "eco_drt_pre.tcl").read_text() == (PRD / "eco_drt_pre.tcl").read_text()
    with open(kit / "config.mk", "a") as f:
        f.write("export PRE_DETAIL_ROUTE_TCL = /work/kit_drt_pre.tcl\n")
    assert mk(kit, tmp_path / "p2").returncode == 0
    cfg2 = (tmp_path / "p2" / "config.mk").read_text()
    assert "override export OT_ECO_DRT_PRE_CHAIN = /work/kit_drt_pre.tcl" in cfg2
    assert cfg2.rstrip().count("PRE_DETAIL_ROUTE_TCL = /work/eco_drt_pre.tcl") == 1


def test_eco_drt_pre_hook_contract():
    t = (PRD / "eco_drt_pre.tcl").read_text()
    # no-op on ordinary DBs: guides only on special SIGNAL nets that have guides; AP wipe only for a mixed catalog
    assert "[$n isSpecial] || [$n getSigType] in {POWER GROUND}" in t and "if {[llength [$n getGuides]]}" in t
    assert "if {!$nneg || (!$npos && ![llength $aps])}" in t
    assert 'error "OT_ECO_DRT_PRE FAIL: pin_access_idx' in t       # fail closed beyond the cleared slots
    code = "\n".join(ln for ln in t.splitlines() if not ln.lstrip().startswith("#"))
    # bcb66d99bd (11-06): the opt-in data reroute (OT_ECO_REROUTE_DATA=1 only) rips data wires and writes one
    # checkpoint; it is the only place allowed to write_db/dbWire, and it must stay behind the env guard
    s0 = code.index("proc ot_eco_reroute_data")
    s1 = code.index('if {[info exists ::env(OT_ECO_REROUTE_DATA)] && $::env(OT_ECO_REROUTE_DATA) eq "1"} {')
    assert s0 < s1 and code[s1:].count("ot_eco_reroute_data") >= 1
    code = code[:s0] + code[s1:]
    for forbidden in ("setLocation", "setPlacementStatus", "destroy $n", "swapMaster", "write_db", "dbWire"):
        assert forbidden not in code



_ECO_MOCK = r"""
# minimal odb mock: two insts (one ECO'd at idx -1), one master with one mpin; access points a1 (mpin-owned, freed by
# clearPinAccess) and a2 (block-only).  Destroying a freed access point is the LEP ECO4 use-after-free.
set ::aps {a1 a2}; set ::freed {}; set ::idx [dict create i1 0 i2 -1]
proc blk {m args} { switch $m { getNets {return {}} getInsts {return {i1 i2}} getAccessPoints {return $::aps} } }
proc ord::get_db_block {} { return blk }
foreach i {i1 i2} { proc $i {m args} "switch \$m { getPinAccessIdx {return \[dict get \$::idx $i\]} setPinAccessIdx {dict set ::idx $i \[lindex \$args 0\]} getMaster {return mst} getName {return $i} }" }
proc mst {m args} { switch $m { getName {return M} getMTerms {return {mt}} } }
proc mt {m args} { return {mp} }
proc mp {m args} { if {$m eq "clearPinAccess" && [lsearch $::aps a1] >= 0} { set ::aps [lsearch -all -inline -not $::aps a1]; lappend ::freed a1 } }
proc odb::dbAccessPoint_destroy {ap} {
  if {$ap in $::freed} { error "SIGSEGV dbAccessPoint::destroy on freed $ap" }
  set ::aps [lsearch -all -inline -not $::aps $ap]
}
"""


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh not installed")
def test_eco_drt_pre_destroys_only_live_access_points():
    """DIE-HEAD-42 14:12: clearPinAccess frees mpin-owned access points; the wipe must not destroy the stale list."""
    hook = (PRD / "eco_drt_pre.tcl").read_text()
    r = subprocess.run(["tclsh"], input="namespace eval ord {}\nnamespace eval odb {}\n" + _ECO_MOCK + hook +
                       "\nputs AFTER=[llength $::aps]\n", capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert "block_aps_destroyed 1" in r.stdout and "AFTER=0" in r.stdout


# FLOW-12 10-30 (COORD 20:13 (2)): opt-in route-keeping ECO OT_PRD_FROM=route (DIE-QC-50 P6/P8eco recipe)
def test_mk_default_grt_unchanged_and_route_opt_in(tmp_path):
    kit = make_kit(tmp_path)
    assert mk(kit, tmp_path / "g").returncode == 0
    g = tmp_path / "g"
    vg = (g / "variant.env").read_text()
    assert "OT_ECO_FROM=grt" in vg.splitlines() and "OT_PRD_FROM" not in vg
    assert '"source_grt"' in (g / "PRD.json").read_text() and '"from"' not in (g / "PRD.json").read_text()
    assert (g / "run/results/asap7" / NICK / "base/4_cts.odb").read_text() == "kit grt\n"
    r = mk(kit, tmp_path / "r", env=dict(os.environ, OT_PRD_FROM="route"))
    assert r.returncode == 0, r.stdout + r.stderr
    p = tmp_path / "r"
    v = (p / "variant.env").read_text().splitlines()
    assert "OT_ECO_FROM=route" in v and "OT_PRD_FROM=route" in v          # clk_freeze_check: no --pre-unrouted
    prd = json.loads((p / "PRD.json").read_text())
    assert prd["from"] == "route" and prd["source_route"].endswith("/5_2_route.odb")
    assert (p / "run/results/asap7" / NICK / "base/4_cts.odb").read_text() == "kit routed\n"
    assert (p / "run/results/asap7" / NICK / "base/4_1_cts.odb").read_text() == "kit ORIGINAL cts\n"
    assert (p / "prd_route_keep.tcl").is_file()
    assert mk(kit, tmp_path / "x", env=dict(os.environ, OT_PRD_FROM="drt")).returncode == 2
    (kit / "run/results/asap7" / NICK / "base/5_2_route.odb").unlink()
    r = mk(kit, tmp_path / "y", env=dict(os.environ, OT_PRD_FROM="route"))
    assert r.returncode == 2 and "lacks 5_2_route.odb" in r.stdout


def test_loop_route_mode_passes_flag_and_pass2_keeps_routes(tmp_path):
    kit = make_kit(tmp_path)
    p1 = tmp_path / "p1"
    env = env_with_fake(tmp_path, FAKE_COUNTS="p1_tc=3,p1_bc=0,p2_tc=0,p2_bc=0")
    assert mk(kit, p1, env=dict(env, OT_PRD_FROM="route")).returncode == 0
    r = subprocess.run(["bash", str(PRD / "prd_run.sh"), str(p1), "2", "4", "2"], capture_output=True, text=True, env=env)
    assert r.returncode == 0, r.stdout + r.stderr
    res = json.loads((p1 / "prd_result.json").read_text())
    assert [p["clk_check_rc"] for p in res["passes"]] == ["0", "0"]          # strict clock-wire diff passed both passes
    frm = (tmp_path / "log.from").read_text().splitlines()
    assert frm == ["1 route kit routed", "2 route pass 1 5_2_route.odb"]    # pass 2 starts from pass 1's ROUTED DB
    assert "OT_PRD_FROM=route" in (tmp_path / "p1_p2" / "variant.env").read_text().splitlines()


def test_loop_grt_dir_ignores_stray_exported_route(tmp_path):
    kit = make_kit(tmp_path)
    p1 = tmp_path / "p1"
    env = env_with_fake(tmp_path, FAKE_COUNTS="p1_tc=0,p1_bc=0")
    assert mk(kit, p1, env=env).returncode == 0                               # a grt pass dir
    r = subprocess.run(["bash", str(PRD / "prd_run.sh"), str(p1), "2", "4", "2"], capture_output=True, text=True,
                       env=dict(env, OT_PRD_FROM="route"))
    assert r.returncode == 0, r.stdout + r.stderr
    assert (tmp_path / "log.from").read_text().split()[:2] == ["1", "grt"]


def test_hook_route_keep_after_clock_assert_before_guides():
    s = (PRD / "prd_hook.tcl").read_text()
    # FLOW-13: select + rip + park BEFORE the incremental GRT end (updateDirtyNets destroys dirty nets' wires), restore after
    order = ["detailed_placement", "source [file join $_here prd_route_keep.tcl]", "ot_prd_route_keep\n",
             "\nglobal_route -end_incremental", "ot_clk_freeze_assert post_grt", "ot_prd_route_keep_restore", "write_guides"]
    pos = [s.index(x) for x in order]
    assert pos == sorted(pos)
    assert 'set _route_keep [expr {[info exists ::env(OT_PRD_FROM)] && $::env(OT_PRD_FROM) in {route final}}]' in s


MOCK_ODB = r"""
# tiny odb mock: objects are Tcl procs over dicts
set ::blk {}
proc mkobj {name body} { proc $name {m args} $body }
proc mk_inst {n master loc {orient R0}} {
  set ::I($n) [list $master $loc $orient]
  mkobj inst_$n "switch \$m { getName {return $n} getMaster {return master_\[lindex \$::I($n) 0\]} getLocation {return \[lindex \$::I($n) 1\]} getOrient {return \[lindex \$::I($n) 2\]} getITerms {set l {}; foreach {k v} \[array get ::T\] { if {\[lindex \$v 0\] eq {$n}} {lappend l it_\$k} }; return \$l} }"
}
# wires: ::WIRE(net) = attached wire; detach/attach/destroy as odb (FLOW-13 park/restore)
proc mk_wire {w n} {
  set ::WIRE($n) $w; set ::WN($w) $n
  proc $w {m args} "switch \$m { detach {unset ::WIRE(\$::WN($w)); set ::WN($w) {}} attach {set nn \[\[lindex \$args 0\] getName\]; set ::WIRE(\$nn) $w; set ::WN($w) \$nn} }"
}
namespace eval odb {}
proc odb::dbWire_destroy {w} { if {$::WN($w) ne {}} { unset ::WIRE($::WN($w)) }; unset ::WN($w); rename $w {}; lappend ::destroyed $w }
proc master_name {m} { return $m }
foreach mm {BUFx2 BUFx4 DFF INVx1} { mkobj master_$mm "if {\$m eq {getName}} {return $mm}" }
foreach mt {A Y D Q} { mkobj mt_$mt "if {\$m eq {getName}} {return $mt}" }
proc mk_term {k inst mt net} {
  set ::T($k) [list $inst $mt $net]
  mkobj it_$k "switch \$m { getInst {return inst_$inst} getMTerm {return mt_$mt} getNet {return net_\[lindex \$::T($k) 2\]} }"
}
proc mk_net {n {wired 1} {sig SIGNAL}} {
  set ::N($n) [list $wired $sig]
  if {$wired} { mk_wire w_$n $n }
  mkobj net_$n "switch \$m { getName {return $n} getSigType {return \[lindex \$::N($n) 1\]} getWire {return \[expr {\[info exists ::WIRE($n)\] ? \$::WIRE($n) : {NULL}}\]} getBTerms {return {}} getITerms {set l {}; foreach {k v} \[array get ::T\] { if {\[lindex \$v 2\] eq {$n}} {lappend l it_\$k} }; return \$l} }"
}
mkobj block "switch \$m { getNets {set l {}; foreach n \[lsort \[array names ::N\]\] {lappend l net_\$n}; return \$l} getInsts {set l {}; foreach n \[lsort \[array names ::I\]\] {lappend l inst_\$n}; return \$l} findNet {return net_\[lindex \$args 0\]} }"
"""


def _keep_procs():
    return (PRD / "prd_route_keep.tcl").read_text()


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh not installed")
def test_route_keep_select_rips_only_touched_nets():
    tcl = MOCK_ODB + _keep_procs() + r"""
mk_inst u1 DFF {0 0}; mk_inst u2 DFF {10 0}; mk_inst u3 INVx1 {20 0}; mk_inst u4 BUFx2 {30 0}
mk_net a; mk_net b; mk_net c; mk_net d; mk_net vdd 0 POWER
mk_term 1 u1 Q a; mk_term 2 u2 D a; mk_term 3 u2 Q b; mk_term 4 u3 A b; mk_term 5 u3 Y c; mk_term 6 u4 A c; mk_term 7 u4 Y d
set ref [ot_prd_route_snapshot block]
# ECO: hold buffer h1 on net a (u2/D moves to new net a_h), u4 resized BUFx2 -> BUFx4, u3 moved by DPL; net b untouched
mk_inst h1 BUFx2 {5 5}; mk_net a_h 0; set ::T(2) [list u2 D a_h]; mk_term 8 h1 A a; mk_term 9 h1 Y a_h
set ::I(u4) [list BUFx4 {30 0} R0]
set ::I(u3) [list INVx1 {21 0} R0]
set sel [ot_prd_route_keep_select block $ref]
puts "RIP [lsort [dict get $sel rip]] NEW [dict get $sel new] CONN [dict get $sel conn] MV [dict get $sel moved] CH [dict get $sel insts_changed]"
"""
    r = subprocess.run(["tclsh"], input=tcl, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    line = [l for l in r.stdout.splitlines() if l.startswith("RIP")][-1]
    # a: connectivity (u2/D left, h1/A joined); a_h: new; b, c (moved u3) and c, d (resized u4): instance changed
    assert line == "RIP a a_h b c d NEW 1 CONN 1 MV 3 CH 3"


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh not installed")
def test_route_keep_select_keeps_everything_when_eco_is_empty():
    tcl = MOCK_ODB + _keep_procs() + r"""
mk_inst u1 DFF {0 0}; mk_inst u2 DFF {10 0}; mk_net a; mk_net b; mk_term 1 u1 Q a; mk_term 2 u2 D a; mk_term 3 u2 Q b
set ref [ot_prd_route_snapshot block]
set sel [ot_prd_route_keep_select block $ref]
puts "RIP [llength [dict get $sel rip]] WIRED [dict size [dict get $ref wired]]"
"""
    r = subprocess.run(["tclsh"], input=tcl, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert "RIP 0 WIRED 2" in r.stdout


# FLOW-13 10-30: GRT updateDirtyNets destroys the wire of every dirty net; kept wires are parked (detached) across it
@pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh not installed")
def test_route_keep_parks_kept_wires_across_incremental_grt():
    tcl = MOCK_ODB + _keep_procs() + r"""
mk_inst u1 DFF {0 0}; mk_inst u2 DFF {10 0}; mk_inst u3 INVx1 {20 0}; mk_inst u4 BUFx2 {30 0}
mk_net a; mk_net b; mk_net c; mk_net d; mk_net ck; mk_net vdd 0 POWER
mk_term 1 u1 Q a; mk_term 2 u2 D a; mk_term 3 u2 Q b; mk_term 4 u3 A b; mk_term 5 u3 Y c; mk_term 6 u4 A c; mk_term 7 u4 Y d
mk_term 10 u1 A ck
set ::REF [ot_prd_route_snapshot block]
rename ot_prd_route_snapshot ot_prd_route_snapshot_real
proc ot_prd_route_snapshot {b} { if {$b eq "refblock"} { return $::REF }; ot_prd_route_snapshot_real $b }
proc odb::dbDatabase_create {} { return rdb }
proc odb::read_db {d f} {}
proc odb::dbDatabase_destroy {d} {}
proc rdb {m} { return chip }
proc chip {m} { return refblock }
namespace eval ord {}
proc ord::get_db_block {} { return block }
proc ot_clk_dbnets {} { return net_ck }
# ECO: u4 resized -> c, d ripped; a, b kept
set ::I(u4) [list BUFx4 {30 0} R0]
ot_prd_route_keep /ref.odb
puts "PARKED [lsort [dict keys $::ot_prd_parked]] ATTACHED [lsort [array names ::WIRE]] DESTROYED [lsort $::destroyed]"
# incremental GRT end: destroys the wire of every dirty net that still has one (a, b were journaled dirty too)
foreach n {a b ck} { if {[info exists ::WIRE($n)]} { odb::dbWire_destroy $::WIRE($n) } }
mk_wire w_ck2 ck
ot_prd_route_keep_restore
puts "FINAL [lsort [array names ::WIRE]] A=$::WIRE(a) B=$::WIRE(b)"
"""
    r = subprocess.run(["tclsh"], input=tcl, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "PARKED a b ATTACHED ck DESTROYED w_c w_d" in r.stdout
    assert "FINAL a b ck A=w_a B=w_b" in r.stdout
    assert "re-attached 2 parked wires (0 replaced" in r.stdout

@pytest.mark.parametrize('strict,rules,connected', [(False, True, 1), (True, True, 0), (False, False, 0), (True, False, 0)])
def test_prd_pg_preserves_native_ownership_and_checks_actual_binding(tmp_path, strict, rules, connected):
    if not shutil.which('tclsh'):
        pytest.skip('tclsh unavailable')
    kit = make_kit(tmp_path)
    out = tmp_path / 'p1'
    result = mk(kit, out)
    assert result.returncode == 0, result.stdout + result.stderr
    tail = (out / 'eco_post.tcl').read_text().splitlines()[-5:-3]
    script = ('namespace eval ord {}\n'
              'proc ord::get_db_block {} {return block}\n'
              'proc block {m} {return {' + ('r1' if rules else '') + '}}\n'
              'set calls 0; set checked 0\n'
              'proc ot_pg_connect_all {where} {incr ::calls}\n'
              'proc ot_pg_require_bound {where} {set ::checked 1}\n'
              f'set ::env(OT_PG_STRICT) {int(strict)}\n' + '\n'.join(tail) + '\nputs "$calls $checked"\n')
    run = subprocess.run(['tclsh'], input=script, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == f'{connected} 1'


def test_mk_tt_only_variant_on_single_mode_kit(tmp_path):
    # KW-ECO-1: t<N> = TT setup + DRV pass of a single-mode kit (hold stays in the FF-only b<N> pass)
    kit = make_kit(tmp_path, mm=False)
    (kit / "vclk_corner.tcl").write_text("# vclk\n")
    r = mk(kit, tmp_path / "p1", "t10")
    assert r.returncode == 0, r.stdout + r.stderr
    p1 = tmp_path / "p1"
    v = (p1 / "variant.env").read_text().splitlines()
    assert "OT_PRD_NO_HOLD=1" in v and "OT_SETUP_MARGIN=10" in v and "ROUTE_CORNERS='CORNER=TC CORNERS=tc'" in v
    assert not any(x.startswith("OT_VCLK_CORNER") for x in v)
    cfg = (p1 / "config.mk").read_text()
    assert "override export CORNERS = tc" in cfg and "override export OT_HOLD_MM = 0" in cfg
    assert "CORNERS = bc" not in cfg
    # refused on a two-mode kit (m<N> covers both corners there)
    assert mk(make_kit(tmp_path / "mm"), tmp_path / "p2", "t10").returncode == 2


def test_tt_only_eco_contract():
    hook = (PRD / "prd_hook.tcl").read_text()
    i = hook.index("OT_PRD_NO_HOLD")
    assert hook.index("repair_timing {*}$_st_args") < i < hook.index("ot_repair_hold_guarded")
    km = (ROOT / "tools/die_plan/kit_modes_eco.tcl").read_text()
    t = km.index('$km_cs eq "tc"')
    assert t < km.index('[lindex $km_cs 0] ne "bc"') and "OT_PRD_NO_HOLD" in km[t:t + 200]
    assert "-e OT_PRD_NO_HOLD" in (PRD / "prd_run.sh").read_text()


# FLOW-24 11-03 (B): stale-seed class (S81 l4: 6_final.{odb,spef} rewritten by a later peco; 5_1/5_2 pre-ECO)
def _odb(*names):
    return b"ODB\x00" + b"".join(len(n).to_bytes(4, "little") + n.encode() + b"\x00" for n in names) + b"\x00"


def _spef(nets, insts, extra_map=()):
    names = list(nets) + list(insts) + list(extra_map)
    s = ['*SPEF "ieee 1481-1999"', "*NAME_MAP"] + [f"*{i + 1} {n}" for i, n in enumerate(names)] + ["", "*PORTS", ""]
    for j, n in enumerate(nets):
        s += [f"*D_NET *{j + 1} 0.001", "*CONN"] + [f"*I *{len(nets) + k + 1}:A I *D BUFx2_ASAP7_75t_R"
                                                   for k in range(len(insts))] + ["*END", ""]
    return "\n".join(s) + "\n"


def _seed_kit(tmp_path, final_extra):
    kit = make_kit(tmp_path)
    b = kit / "run/results/asap7" / NICK / "base"
    base = ["n1", "n2", "u1", "u2"]
    (b / "5_1_grt.odb").write_bytes(_odb(*base))
    (b / "5_2_route.odb").write_bytes(_odb(*base))
    (b / "6_final.odb").write_bytes(_odb(*base, "FILLER_0_1", *final_extra))
    nets = ["n1", "n2"] + [n for n in final_extra if n.endswith("_n")]
    insts = ["u1", "u2"] + [n for n in final_extra if not n.endswith("_n")]
    (b / "6_final.spef").write_text(_spef(nets, insts, extra_map=["FILLER_0_1"]))
    return kit


def test_prd_seed_detects_stale_seed_and_ignores_pinless_fillers(tmp_path):
    kit = _seed_kit(tmp_path, ["hxeco_0", "hxeco_0_n"])
    b = kit / "run/results/asap7" / NICK / "base"
    r = subprocess.run([sys.executable, "-I", str(PRD / "prd_seed.py"), str(b / "5_2_route.odb"),
                        str(b / "6_final.odb"), str(b / "6_final.spef")], capture_output=True, text=True)
    assert r.returncode == 3, r.stdout + r.stderr
    rec = json.loads(r.stdout)
    assert rec["stale"] and rec["missing"] == 2 and set(rec["examples"]) == {"hxeco_0", "hxeco_0_n"}
    ok = _seed_kit(tmp_path / "ok", [])   # a normal finish: 6_final adds only pin-less fillers (in the NAME_MAP)
    b = ok / "run/results/asap7" / NICK / "base"
    r = subprocess.run([sys.executable, "-I", str(PRD / "prd_seed.py"), str(b / "5_2_route.odb"),
                        str(b / "6_final.odb"), str(b / "6_final.spef")], capture_output=True, text=True)
    assert r.returncode == 0 and not json.loads(r.stdout)["stale"], r.stdout + r.stderr


@pytest.mark.parametrize("frm", ["grt", "route"])
def test_mk_stale_seed_stages_final_before_the_session(tmp_path, frm):
    kit = _seed_kit(tmp_path, ["hxeco_0", "hxeco_0_n"])
    r = mk(kit, tmp_path / "p", env=dict(os.environ, OT_PRD_FROM=frm))
    assert r.returncode == 0, r.stdout + r.stderr
    assert "STALE SEED" in r.stdout
    p = tmp_path / "p"
    v = (p / "variant.env").read_text().splitlines()
    assert "OT_ECO_FROM=final" in v and "OT_PRD_FROM=final" in v      # hook: fillers removed + route-keep
    prd = json.loads((p / "PRD.json").read_text())
    assert prd["from"] == "final" and prd["source_route"].endswith("/6_final.odb")
    b = p / "run/results/asap7" / NICK / "base"
    assert (b / "4_cts.odb").read_bytes() == (kit / "run/results/asap7" / NICK / "base/6_final.odb").read_bytes()
    assert json.loads((p / "prd_seed.json").read_text())["missing"] == 2


def test_mk_consistent_seed_unchanged(tmp_path):
    kit = _seed_kit(tmp_path, [])
    r = mk(kit, tmp_path / "g")
    assert r.returncode == 0 and "STALE" not in r.stdout, r.stdout + r.stderr
    g = tmp_path / "g"
    assert "OT_ECO_FROM=grt" in (g / "variant.env").read_text().splitlines()
    assert (g / "run/results/asap7" / NICK / "base/4_cts.odb").read_bytes() == _odb("n1", "n2", "u1", "u2")



def _final_kit(tmp):
    kit=make_kit(tmp)
    base=kit/'run/results/asap7'/NICK/'base'
    (base/'6_final.odb').write_text('immutable final with fillers\n')
    return kit


def test_mk_preclean_final_keeps_original_seed_and_pins_request(tmp_path):
    kit=_final_kit(tmp_path);out=tmp_path/'cold'
    env=env_with_fake(tmp_path,OT_PRD_FROM='final',OT_PRD_PRECLEAN_FINAL=1)
    result=mk(kit,out,env=env)
    assert result.returncode==0,result.stdout+result.stderr
    b=out/'run/results/asap7'/NICK/'base'
    assert (b/'4_cts_filled.odb').read_text()=='immutable final with fillers\n'
    assert not (b/'4_cts.odb').exists()
    assert 'OT_PRD_PRECLEAN_FINAL=1' in (out/'variant.env').read_text()
    assert json.loads((out/'PRD.json').read_text())['filler_preclean']['requested'] is True
    for name in ['prd_filler_preclean.py','prd_filler_seed_check.py']:
        assert (out/name).read_bytes()==(PRD/name).read_bytes()


@pytest.mark.parametrize('removed',[0,2])
def test_preclean_runs_before_route_and_accepts_verified_empty_seed(tmp_path,removed):
    kit=_final_kit(tmp_path);out=tmp_path/'cold'
    env=env_with_fake(tmp_path,OT_PRD_FROM='final',OT_PRD_PRECLEAN_FINAL=1,
                      FAKE_PRECLEAN_REMOVED=removed,FAKE_COUNTS='p1_tc=0,p1_bc=0')
    result=mk(kit,out,env=env);assert result.returncode==0,result.stdout+result.stderr
    result=subprocess.run(['bash',str(PRD/'prd_run.sh'),str(out),'2','4','1'],env=env,capture_output=True,text=True)
    assert result.returncode==0,result.stdout+result.stderr
    assert (tmp_path/'log.order').read_text().splitlines()==['preclean','route']
    receipt=json.loads((out/'prd_filler_preclean_adopted.json').read_text())
    assert receipt['status']=='VERIFIED_FINAL_SEED' and receipt['removed']==removed
    b=out/'run/results/asap7'/NICK/'base'
    assert (b/'4_cts_filled.odb').read_text()=='immutable final with fillers\n'
    assert 'verified cold no-fillers' in (b/'4_cts.odb').read_text()


@pytest.mark.parametrize('mode',['tool-error','missing','bad-preservation','bad-source','bad-output','bad-tool','bad-counts','bad-clock'])
def test_preclean_failure_never_starts_route_or_finish(tmp_path,mode):
    kit=_final_kit(tmp_path);out=tmp_path/'cold'
    env=env_with_fake(tmp_path,OT_PRD_FROM='final',OT_PRD_PRECLEAN_FINAL=1,FAKE_PRECLEAN_MODE=mode)
    result=mk(kit,out,env=env);assert result.returncode==0,result.stdout+result.stderr
    result=subprocess.run(['bash',str(PRD/'prd_run.sh'),str(out),'2','4','1'],env=env,capture_output=True,text=True)
    assert result.returncode==8,result.stdout+result.stderr
    assert not (tmp_path/'log.route').exists() and not (tmp_path/'log.finish').exists()
    assert not (out/'prd_filler_preclean_adopted.json').exists()
    assert json.loads((out/'prd_result.json').read_text())['passes'][0]['route_rc']=='8'


@pytest.mark.parametrize('from_,flag',[('grt',0),('route',0),('final',0),('grt',1),('route',1)])
def test_preclean_default_or_nonfinal_staging_unchanged(tmp_path,from_,flag):
    kit=_final_kit(tmp_path);out=tmp_path/'plain'
    env=env_with_fake(tmp_path,OT_PRD_FROM=from_,OT_PRD_PRECLEAN_FINAL=flag,OT_PRD_SEED_CHECK=0)
    result=mk(kit,out,env=env);assert result.returncode==0,result.stdout+result.stderr
    b=out/'run/results/asap7'/NICK/'base'
    expected={'grt':'kit grt\n','route':'kit routed\n','final':'immutable final with fillers\n'}[from_]
    assert (b/'4_cts.odb').read_text()==expected
    assert not (b/'4_cts_filled.odb').exists()
    assert 'OT_PRD_PRECLEAN_FINAL' not in (out/'variant.env').read_text()
    assert 'filler_preclean' not in json.loads((out/'PRD.json').read_text())



def test_preclean_only_first_final_seed_of_two_passes(tmp_path):
    kit=_final_kit(tmp_path);out=tmp_path/'cold'
    env=env_with_fake(tmp_path,OT_PRD_FROM='final',OT_PRD_PRECLEAN_FINAL=1,
                      FAKE_COUNTS='p1_tc=1,p1_bc=0,p2_tc=0,p2_bc=0')
    result=mk(kit,out,env=env);assert result.returncode==0,result.stdout+result.stderr
    result=subprocess.run(['bash',str(PRD/'prd_run.sh'),str(out),'2','4','2'],env=env,capture_output=True,text=True)
    assert result.returncode==0,result.stdout+result.stderr
    assert (tmp_path/'log.order').read_text().splitlines()==['preclean','route','route']
    second=tmp_path/'cold_p2'
    assert 'OT_PRD_PRECLEAN_FINAL' not in (second/'variant.env').read_text()
    assert json.loads((second/'PRD.json').read_text())['from']=='route'



@pytest.mark.parametrize('from_',['route','final'])
def test_mk_clock_inventory_is_pinned_after_native_pregrt_chain(tmp_path,from_):
    kit=_final_kit(tmp_path);out=tmp_path/'inventory'
    (kit/'native_pre.tcl').write_text('set ::native_seen 1\n')
    with (kit/'config.mk').open('a') as f:f.write('export PRE_GLOBAL_ROUTE_TCL = /work/native_pre.tcl\n')
    env=env_with_fake(tmp_path,OT_PRD_FROM=from_,OT_PRD_CLOCK_INVENTORY=1,OT_PRD_SEED_CHECK=0)
    result=mk(kit,out,env=env);assert result.returncode==0,result.stdout+result.stderr
    assert (out/'prd_clock_inventory.tcl').read_bytes()==(PRD/'prd_clock_inventory.tcl').read_bytes()
    hook=(out/'eco_grt_pre.tcl').read_text()
    assert hook.startswith((PRD/'eco_grt_pre.tcl').read_text())
    assert hook.endswith('source /work/prd_clock_inventory.tcl\n')
    assert 'OT_PRD_CLOCK_INVENTORY=1' in (out/'variant.env').read_text()
    assert json.loads((out/'PRD.json').read_text())['clock_inventory']['requested'] is True
    assert 'OT_ECO_GRT_PRE_CHAIN = /work/native_pre.tcl' in (out/'config.mk').read_text()
    assert 'MAX_CLK_ROUTING_LAYER' not in (out/'config.mk').read_text()


@pytest.mark.parametrize('from_,flag',[('grt',0),('route',0),('final',0),('grt',1)])
def test_mk_clock_inventory_default_or_ordinary_grt_unchanged(tmp_path,from_,flag):
    kit=_final_kit(tmp_path);out=tmp_path/'plain_inventory'
    env=env_with_fake(tmp_path,OT_PRD_FROM=from_,OT_PRD_CLOCK_INVENTORY=flag,OT_PRD_SEED_CHECK=0)
    result=mk(kit,out,env=env);assert result.returncode==0,result.stdout+result.stderr
    assert (out/'eco_grt_pre.tcl').read_bytes()==(PRD/'eco_grt_pre.tcl').read_bytes()
    assert not (out/'prd_clock_inventory.tcl').exists()
    assert 'OT_PRD_CLOCK_INVENTORY' not in (out/'variant.env').read_text()
    assert 'clock_inventory' not in json.loads((out/'PRD.json').read_text())


def test_clock_inventory_request_survives_second_routekeeping_pass(tmp_path):
    kit=_final_kit(tmp_path);out=tmp_path/'clock_keep'
    env=env_with_fake(tmp_path,OT_PRD_FROM='route',OT_PRD_CLOCK_INVENTORY=1,OT_PRD_SEED_CHECK=0,
                      FAKE_COUNTS='p1_tc=1,p1_bc=0,p2_tc=0,p2_bc=0')
    result=mk(kit,out,env=env);assert result.returncode==0,result.stdout+result.stderr
    result=subprocess.run(['bash',str(PRD/'prd_run.sh'),str(out),'2','4','2'],env=env,capture_output=True,text=True)
    assert result.returncode==0,result.stdout+result.stderr
    second=tmp_path/'clock_keep_p2'
    assert 'OT_PRD_CLOCK_INVENTORY=1' in (second/'variant.env').read_text()
    hook=(second/'eco_grt_pre.tcl').read_text()
    assert hook.count('source /work/prd_clock_inventory.tcl')==1
