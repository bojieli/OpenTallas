# KV pair-period consumer: steps still done by hand (compiler work items; nothing here has been run as a sequence)

Row: consumer_pair_period.row.json. KV is a held family: no kit, no adoption. Variables: TREE = the compile tree of the
row (x_compile_tree), BASE = bind directory of the die without the lag, BIND = bind directory of the lagged die, OUT = a
pair_regen output, QCV = the compute die netlist of the QC bind in use, LAG = physical/die_plan/qwen_kvsys/autoloop_lag.json,
NEW = a new profile name. Heavy steps go through ot-run. Run from a checkout of main.

0. Preconditions (automatic): kv.py --consumer wrote LAG; the die is re-bound and the calendar regenerated:

       python3 tools/diecomp/pair_regen.py --tree TREE --nc32 NC32 --gates full --lag LAG --plan PLAN --base-bind BASE \
         --rebind --old-target1 OFF/img/cmp_mu833/target1.hex --profile-name NEW --out OUT

1. Compute-die lanes -> pair knobs (no map from QC lane lag to the knobs exists). Only if the compute die moved. Read
   the six compute seam stages from the bound compute netlist:

       python3 tools/qwen_split/record_bundles.py seam-stages QCV

   For each i whose value differs from knobs.CST[i] of tools/diecomp/pair_profile.json, add to LAG one entry
   {"type":"qwen_compute","scope":"pair:CST<i>","delta_cycles":<new - CST[i]>,"rate":1,"access_cycles":1,
   "request":"qc-seam/0/<i>","generator_args":[]} and run step 0 again with a new OUT. HEAD_PREPARE_EDGES, CAL_OFS and
   COMPUTE_RECORD_TXD have no measured producer at all: they are decided by their owner.

2. Compute face T / L / E calendars (config ROM of the system face). OUT/record/link/dv holds the program; there is no
   production face image of this frame. The builder exists, its event file is only made inside the pair bench
   (rtl/test/mu_qwen_pair/run_pair.py, face_events): T from link/dv/user0_face_starts.json, L from qc_prog_roms.l_pattern
   on link/pair_calendar.json plus a bench-booked QSLOT burst, E from rtl/test/qwen_split/sys_face_bench_events.json.

       python3 tools/qwen_split/sys_face_image.py --events EVENTS.json --program OUT/record/link/dv/program.memh --out FACE

   MISSING producers: a compiler QSLOT booking (L) and an E-event producer. Until both exist this step cannot be done for
   production.

3. QC glue rebuild (u_cseq constants and the face core are netlist). Only if OUT/include differs from the committed
   include. Install the include and gen script into a private tree, then a source-change row through the row gate with
   --types all, as lane KV-PERIOD-Q did for the one-period fix (row script: hub ~/coord/lanes/handoff/KV-PERIOD-Q/
   row_glue_kvperiod.py; gate command: its a2/gate_inner_a2.sh):

       python3 tools/diecomp/pair_regen.py ... --install TREE_QC
       python3 RT/tools/die_plan/row_gate.py gate --local --cow --die qwen_compute --src SRC --base PLAN --asbuilt ASB \
         --row 'script:ROW.py::{in} {out} {report}' --types all --out GATE

   Then (HELD: kit) one private glue build, rendered review before route, as in KV-PERIOD-Q chain.sh
   (kit_wave.py private-spec qwen_compute glue --plan P --tree GATE/tree --bind-out GATE/bind --goal route ...).
   Today's own state: KV-PERIOD-Q's gate (epyc13 KV-PERIOD/Q/a4/gate) reads READY; the counted glue 3905c364dcb5 is unbuilt.

4. KV calendar ROM profile bind. main 18faa37b105 (KV-BOOT-R5F) put cal_pair_onet_1203 at the default VIAMAP path
   (byte-identical). For a new calendar, if OUT/profiles/NEW/kv_dcal.profile.json differs from it:

       D=physical/die_plan/qwen_kvsys/dcal_rom/bind/position2144b19/content
       cp OUT/profiles/NEW/kv_dcal.hex OUT/profiles/NEW/kv_dcal.profile.json OUT/profiles/NEW/kv_dcal.personalisation.json \
          OUT/profiles/NEW/kv_dcal_r0_c0.viamap.hex $D/
       cp OUT/profiles/NEW/kv_dcal_r0_c0.viamap.hex $D/kv_dcal.viamap.hex
       python3 tools/mem_compiler/rom_gen.py verify --manifest $D/kv_dcal.personalisation.json --image $D/kv_dcal.hex \
         --macro physical/asap7_memory_macros_v2/ot_rom_64x32_m2/ot_rom_64x32_m2.json

   The live sealed KV tree is not re-pointed by this; that is the KV publisher's cut.

5. KV boot image / record of the new frame: commit OUT/record as a new results/rtl directory (never over an old record),
   then point tools/uarch_model.py qwen_kv_mu_frame_price and tools/diecomp/pair_profile.json "record" at it. main's
   compiler has since changed for per-group PC depth (18faa37b105): the compile tree of this row does not contain it.
