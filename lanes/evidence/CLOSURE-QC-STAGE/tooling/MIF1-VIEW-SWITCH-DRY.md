# DRY: make the QC kit generator read the MIF=1 crh view (CLOSURE-QC-STAGE, 2026-12-19)

Nothing here is applied. It is the specification for the isolated code lane COORD spawns, plus the note for FLEET-FIX.

## 1. Why every su_c kit still gets the MIF=0 core (EXTRACTED)

- The live QC plan roll `physical/die_plan/qwen_compute/plan_of_record/plan_roll_qwen_compute_r002t.json`
  (sha256 7180415f8a94, epyc14 `/srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002t_1205_cland23_1209`)
  names the core view in SIX hard_cores entries:
  `partition_types.{sle_su_c, slw_su_c__cl92142dac, slw_su_c__cl19bb38ef}.hard_cores[3]` (inst `u_suvm_u_vm8q_u_cl`) and
  `hard_cores[5]` (inst `u_suvm_u_vm8q_u_ch`), each with
  `lef = physical/die_plan/qwen_compute/ft_physical_1106/crh/qfd_dv_s8_crh_rp1.lef`,
  `lib = .../ft_physical_1106/crh/qfd_dv_s8_crh_rp1_tt.lib`, and `physical_ft.proof = .../ft_physical_1106/crh/proof.json`.
- `ft_physical_1106/crh/` in that tree (files dated 11-16, read-only): LEF 6c9e07fc3651, tt lib 8aaa59c75054,
  ff lib d9390e633799, signoff.json d31f69ad7728 = the MIF=0 record (db 94142708f76f).
- `tools/die_plan/qc_island_view_event.py` (rt a8a46c3531e0) hard-codes that identity:
  `CORES["qfd_dv_s8_crh_rp1"] = ("crh", "rp1_fqc", "d31f69ad7728", "6c9e07fc3651")`, and `contract()` REFUSES a proof whose
  captured signoff/LEF is anything else. So a new view cannot be bound by re-running the event; the tool must change too.
- Kits generated from it: cl92142dac (12-11), cl19bb38ef (12-17), sle_su_c attempt_11 (12-18, running): all carry LEF 6c9e07fc3651.

## 2. The view to bind (EXTRACTED)

| item | value | where |
| routed db | a6f9421e0a6dcda4b74c9e8f5067c527f1943ad3902c7f69dcb7d9d721c427af | epyc7 `/srv/opentallas-scratch2/claude/QC-STAGE/crh_mif1_m4fix_release_1208/run/results/asap7/kq_qfd_dv_s8_crh_rp1_mif1/base/6_final.odb` |
| merged GDS | 851395766373 | same dir `6_1_merged.gds` |
| LEF (ck USE CLOCK) | 21c8527ac4d5 | installed view `~/.local/share/opentallas-views/qfd_dv_s8_crh_rp1_mif1_a6f9421e/qfd_dv_s8_crh_rp1.lef` (all hosts) |
| tt / ff lib | 1d2b8b49e327 / fb6c8c9d507d | installed view; identical to epyc7 `.../signoff_ft_edges/` whose signoff.json records odb_sha256 a6f9421e0a6d |
| sign-off record | epyc7 `.../signoff_ft_edges/signoff.json` b3ceccd8febb (rewritten 12-11 by an ARCHIVED stamp); the copy in the installed view is 631a06ddb774 | the lane must pick ONE and say which |
| LEC / pins | 4327/4327, 998/998 | installed view lec.json, pin_audit.json |
| FT declaration | ft_ports.json 5bdd370bad67: byte-identical to the 1106 one | both |
| FT interface | ft_interface.json 0cea0042162c (arcs 22.2-23.8 / 19.0-20.4 ps TT) vs 1106 interface.json d80d7e9f78de (20.9-23.8 / 18.5-20.4) | values differ: the new file must be captured, not the old one kept |

Old vs new LEF (my diff, epyc14): same SIZE 250.56 x 216; 1004 pins; 0 pins with different geometry; one attribute
difference (ck USE SIGNAL -> CLOCK); OBS M1..M5 equal within 1 nm; the old LEF has 108 M6 OBS rects, the new none (the
MIF=1 core has no M6). plan pins_file (998 pins) therefore still equals the core pins.

## 3. The change (three parts, in this order)

A. New view directory in the plan tree (a NEW directory; the 1106 one stays byte-identical so every existing proof sha holds):
   `physical/die_plan/qwen_compute/ft_physical_1208/crh/` built by `tools/die_plan/core_ft_physical.py` capture from the exact
   a6f9421e base (routed netlist route.v.gz, signoff.json, lec.json, ft_ports.json, ft_interface.json -> interface.json,
   primitive.lib.gz, LEF, tt/ff lib, pins.json, PROVENANCE.json) -> `proof.json`. Never hand-copy: the proof re-derives the
   isolation graph from the captured netlist.

B. Tool: `qc_island_view_event.py`: make the proof directory and signed identity a per-master table that can carry a
   second generation, e.g. `CORES_1208 = {"qfd_dv_s8_crh_rp1": ("ft_physical_1208/crh", "mif1_a6f9421e", <signoff sha>, "21c8527ac4d5")}`,
   selected by an explicit argument (default stays 1106: no behaviour change for vmr or for old plans). `apply()` today raises
   on "an entry that already carries a different FT contract": the new mode must be REPLACE-ONLY with the old value as the
   test (old proof path + old proof_sha256 must be exactly the 1106 ones), so a second run or a foreign edit fails loudly.

C. Plan event on the plan roll: replace-only ops on the six entries of section 1:
   `lef`, `lib`, `physical_ft.proof`, `physical_ft.proof_sha256` -> the 1208 values. `native_port_adapter`, `inst`, `module`,
   pins_file, origins, every other type and top-level key byte-identical. vmr untouched.

## 4. Tests the lane must write (and mutate: break the condition in the source, watch it go red)

1. Contract, not snapshot: after the event, for each of the six entries the LEF the plan names hashes to the LEF the proof
   captured, and the proof's captured signoff is not d31f69ad7728. Mutation: point one entry back at 1106 -> RED.
2. Replace-only: running the event twice, or on a plan where one entry's old proof_sha256 differs, raises. Mutation:
   drop the old-value test -> RED.
3. Denominator: the test asserts it visited exactly 6 entries in exactly 3 types (a filter that matches 0 entries must fail,
   not pass). Mutation: rename the module in the fixture -> RED, not green-with-zero.
4. Generator end to end (the check that matters): generate ONE kit (slw_su_c__cl92142dac) from the event plan and assert
   `macros/qfd_dv_s8_crh_rp1.lef` sha256 starts 21c8527ac4d5 and `.kw_inputs.json` lists `ft_physical_1208/...`.
   The plan edit alone has no-op'd three times in this project (plan-file fragmentation): the proof is the kit, not the plan.
5. Kit gate (new, small): gen refuses a kit whose child signoff.json sha is on the withdrawn list (d31f69ad7728, 4ab18333a125;
   QC-STAGE 12-08 19:10 "Withdraw MIF=0 records"). Mutation: empty the list -> the MIF=0 kit generates -> RED.

## 5. What it does NOT do

It does not change any counted record. Parents rebuilt from the event plan are new databases (die-fit + SWAP-ALLOWED each).
The measured effect of the MIF=1 libs on an existing parent is CLOSURE-QC-STAGE LAUNCH 1 (cl92142dac).

## 6. FLEET-FIX: installed view directory is mislabelled (hosts/paths)

`~/.local/share/opentallas-views/qfd_dv_s8_crh_rp1_mif1_a6f9421e/` on epyc14, epyc7, intel3 (read by me; QC-STAGE 12-10 03:30
names intel3, epyc7, epyc9; treat every host as affected until hashed):
- `6_final.odb` is 3e0ef071c217 (must be a6f9421e0a6d), `6_1_merged.gds` is f7c666d35d40 (must be 851395766373); the
  directory's own SHA256SUMS lists the wrong pair, while `route_drc_rebind.json` and README.txt in the same directory name the right one.
- LEF 21c8527ac4d5 and libs 1d2b8b49e327 / fb6c8c9d507d are right (they are the a6f9421e sign-off libs).
- The sibling directories `..._mif1_3e0ef071` and `..._mif1_fallback_fb45d83c` hold the SAME odb/gds/lib bytes as each other
  (odb 3e0ef071c217 in all three): the fallback directory does not contain fb45d83c either.
- Source of the right files: epyc7 `/srv/opentallas-scratch2/claude/QC-STAGE/crh_mif1_m4fix_release_1208/run/results/asap7/kq_qfd_dv_s8_crh_rp1_mif1/base/{6_final.odb,6_1_merged.gds}`
  (that directory carries `.ot-keep-until`; copy before it expires).
- Effect today: any merged-GDS or nested check of a parent that takes the core layout from the installed view checks the
  3e0ef071 layout (44 merged-deck markers before its M4 stubs), not the released one.
