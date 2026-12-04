# S81 frame-lag consumer: steps still done by hand (compiler work items; nothing here has been run as a sequence)

Row: consumer_frame_lag.row.json. S81 column families are held: no kit, and no full die bind with FRAME_LAG set, until the
representative signs off. Variables: PLAN = die plan json; M = as-built manifest of the die (repository-relative; it must
contain rtl/v41rom/ot_v41_rom_elem_q_qxpq_w10_gb_split.sv or step 2 fails in the as-built extraction; the default pd7d
manifest does not); TREE = private writable fork of the die source tree (never a sealed tree); REF, OUT = new output
directories. Heavy steps go through ot-run.

0. Private tree.

       python3 -I /srv/opentallas-scratch2/claude/rt/current/tools/fleet/ot-tree-fork SRC TREE

1. Reference bind (unstaged, FRAME_LAG unset): supplies REF/out/bind_sinks.json for the BoundDie age check.

       cd TREE && ot-run --mem 48 --dir TREE -- env MANIFEST=M physical/die_plan/s81/bind/bind_s81_current.sh PLAN REF

2. Lagged bind (the lag record is physical/die_plan/s81/autoloop_lag.json).

       cd TREE && ot-run --mem 48 --dir TREE -- env MANIFEST=M \
         FRAME_LAG=physical/die_plan/s81/autoloop_lag.json FRAME_LAG_REF_SINKS=REF/out/bind_sinks.json \
         physical/die_plan/s81/bind/bind_s81_current.sh PLAN OUT

3. Only if the record has svc entries: step 2 reports "stale schedule ROM". Install the generated headers in TREE and bind
   again (step 2 with a new OUT).

       cp OUT/frame_lag/svc_sched/rom/*.svh TREE/rtl/dsrom_sys/s81_dv/svc_rs/

4. Give the compiler the shifted calendars, from TREE (the calendars pin sources under TREE/work/frame_lag/).
   OUT/frame_lag/calendar.env exports OT_XS_FRAME_SCHEDULE_DIR and OT_XS_ASB_SCHEDULE_DIR. With the first set,
   compile_layers.sh does not prepare its own (unshifted) models. The as-built selection variables below follow
   tools/s81_dv/tokfunc/tok17_gb.sh and are not verified with these calendars.

       . OUT/frame_lag/calendar.env
       export OT_S81_SELECTED_SOURCE_ROOT=TREE OT_S81_FRAME_SOURCE_ROOT=TREE
       export OT_S81_SELECTED_ASBUILT_MANIFEST=$(cat OUT/frame_lag/manifest.path)
       export OT_BOUND_DATA=OUT/out OT_BOUND_DATA_MANIFEST=$(cat OUT/frame_lag/manifest.path)
       tools/s81_dv/tokfunc/compile_layers.sh TREE DIE_TREE FIXTURES COMPILE_OUT

5. Kit regeneration (HELD while the column family is held). Put the staged plan kit(s) in the tree the kit is generated
   from, then make a private spec and run it, as TIMING-FUNDAMENTAL did (hub ~/TIMING-FUNDAMENTAL/gen/s4/mkspec.sh).

       cd TREE && python3 -c "import json,shutil; r=json.load(open('OUT/frame_lag/frame_lag.json')); \
         [shutil.copyfile(m['kit'], m['kit_from']) for m in r['masters'].values()]"
       python3 -I RT/tools/autopilot/kit_wave.py private-spec s81 TYPE_ID --tree TREE --plan PLAN --no-plan-bundle \
         --bind-out OUT/out --lane LANE --goal route --rt RT_SHA --out SPEC_DIR
       python3 -I RT/tools/autopilot/kit_wave.py run-item SPEC_DIR/spec.json

   A route-goal private kit stops after placement for the visual review (run-item --resume-reviewed continues it).
