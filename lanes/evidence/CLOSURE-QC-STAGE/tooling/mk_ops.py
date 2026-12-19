import json
S = "/home/ubuntu/.claude/jobs/7fb75b18/tmp/closure_fable/qcstage/"
d = json.load(open(S + "plan_cores.json"))
# counted views: (lef, tt lib, ff lib, counted child odb); lane cores from epyc7 QC-STAGE/su_parent_retime_1210/bundle (core_receipt.json), crh from the release view
new = {
 "qfd_qc_su_lane_w_l0": ("983bf5f4fca32fdd5c82f6cbeaa92eae315ac716edeea42ec710e221315d5419", "a9143d0771ad1c76a4403f3737b5a8d78d4f960bc3dab3c88028c410e2d5c93a", "e0f083684bebd3cd081c0d19ef89fa0c207f49760b44ec29511835744c759c6f", "e8bdca2ee03a081fb398bc3b94c0a805a277223ef78868943a8d63f14dd1dd88"),
 "qfd_qc_su_lane_w_l1": ("f4a5be6b9dfe60648f2c14381262772296bcf4df6f08925cf8e7d1625f1e058b", "e6f4f6360343f277a267462ce4b41e0350b2eb41444fa2aa3190e5f4ecf2ad73", "af648a7df0754787cf0196f76c96f2eb4eca0d87e10e6f49972db81b38e2be20", "a2b1791919d3133aebfedd87d0f395b84eebe40b5550c9a5d82d040529c4db43"),
 "qfd_qc_su_lane_w_l2": ("11adcb1a40b4b118be0667dd1a76e8ceca0b7fef436ee9419049dd8ecb97c7d6", "d355b675ff2124706e4b3205d0c271a36c60f54838f9a10cdc3b304740c7f811", "184f2ae1e8033b8889a2b574514963771e09dac0b70460bcfaee077027b6d249", "88ed5c607e68d4e09c95b8164629d92c0409d2d1f3bccdcbccf1be6e83cd93f9"),
 "qfd_qc_su_lane_w_l3": ("2402a79edcc3eb1efeaaf9f4762a842502d4a9d3f1d2d7956259663a462927cd", "0fb407b9099beed43bbe12037e24cfdecbab7a5d98299d1025129ec8cad8ffd7", "a337e0afa57873e892d3ed88d040c685ee82c941b3ece8dd53b67210213c7bac", "71b7774d9cdbae0a1ff9a48f1359727572610d8e3f8ac010374010b1aede000c"),
 "qfd_qc_su_lane_w_l4": ("854ae13110d8ef70eebe7e90c56243f706bf821ecb7db69d1ccd6764b9b91d56", "b2afdafea2690b79b75cc6e0eb91b57beaed608df5056986ee1273f8dd076f42", "9c18460d922908e8e9a96448878dc879274266d645a0ed8de36af3f1595189fb", "b679baa414c588ccf05d7ee5e3ff10367ae7d2b67d2c51f98138990034a1f96d"),
 "qfd_qc_su_lane_w_l5": ("a0af9bcaa01fedbee89c8b5481a8c956ad8582ebfdf7b55b073136240270f58c", "3f403b3584ca0b4cd5a04e58702aefc3c0f25716ae53bd64582873d1e3ba01ef", "93dc8ce54ab406969c84d519017dd0a807dbfe408882c4315b342f5577aa5197", "a9b3f61a406d89666e0b4113881f29b73fa0907a082c7a9274a606c629ba0bb1"),
 "qfd_qc_su_lane_w_l6": ("67ac2927be6e67c54bb090d29d564f37e68aabb124667d29c9db3dba0a09dce7", "26ecd9d9b5902082277ddaeabdb96042612d6344837891731fe10c2430837b95", "10f8d4e5df53bb8259b821acf4f3109e952e9f57d9c4d5d22c9c285f6b8c613f", "1e3fb02dcaea503d2f881fc9e547a1e9126565503e0fad658b8b09b32d61c7f7"),
 "qfd_qc_su_lane_w_l7": ("a44316eb5b6dbf523f83a25344128fe763afd0a938d9703c2ac5f8a7290c64bc", "72077e9cba4e09736d212d26d4f05c685027d7b1049fb1962089ee74196117e2", "70e93e7d9f94769a3c9a5e429f9b3915deaba289e74605323c8d9a7afd5c6af5", "e779126ba032ee9a6d853d4938dae4a1a707770e00bd1c2822c1e9c25a70baee"),
 "qfd_dv_s8_crh_rp1": ("21c8527ac4d5f3358c500d646f98dc71615a24a3238fbf2718d7c9ec7c89f5ae", "1d2b8b49e3270d924b4d4034c46ffaf005fce8a37096f64b3c1f2d658d477d75", "fb6c8c9d507dc0a492db827cd05c924dcaaebead599a37e88b379810160845a2", "a6f9421e0a6dcda4b74c9e8f5067c527f1943ad3902c7f69dcb7d9d721c427af"),
}
vdir = lambda m: "physical/die_plan/qwen_compute/ft_physical_1208/crh" if m == "qfd_dv_s8_crh_rp1" else f"physical/die_plan/qwen_compute/qcviews_1209/views/{m}"
ops = []
for r in d["rows"]:
    m = r["module"]; nl, nt, nf, no = new[m]; nd = vdir(m)
    base = f"partition_types.{r['type']}.hard_cores[{r['index']}]"
    sel = dict(type=r["type"], index=r["index"], inst=r["inst"], module=m)
    ops.append(dict(op="replace", path=base + ".lef", select=sel, old=r["lef"], old_file_sha256=r["lef_sha256"], new=f"{nd}/{m}.lef", new_file_sha256=nl, file_bytes_change=r["lef_sha256"] != nl))
    ops.append(dict(op="replace", path=base + ".lib", select=sel, old=r["lib"], old_file_sha256=r["lib_sha256"], new=f"{nd}/{m}_tt.lib", new_file_sha256=nt, file_bytes_change=r["lib_sha256"] != nt))
    if m == "qfd_dv_s8_crh_rp1":
        ops.append(dict(op="replace", path=base + ".physical_ft.proof", select=sel, old=r["proof"], new=f"{nd}/proof.json"))
        ops.append(dict(op="replace", path=base + ".physical_ft.proof_sha256", select=sel, old=r["proof_sha256"],
                        new="REQUIRES-BUILD: sha256 of ft_physical_1208/crh/proof.json as written by core_ft_physical.py capture of db a6f9421e0a6d"))
doc = dict(schema="closure-qc-stage.dry_plan_event.v1", status="DRY: not applied, not gated",
           applies_to=dict(file="physical/die_plan/qwen_compute/plan_of_record/plan_roll_qwen_compute_r002t.json", sha256=d["plan_sha256"],
                           read_at="epyc14:/srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002t_1205_cland23_1209",
                           note="QC die plan roll (qwen_compute). NOT the S81 plan of record 33aebeb712b4 that S81-SVC-PLAN composes."),
           rule="replace-only: each op's old value, and the sha256 of the file the old value names, is the test; one mismatch aborts the whole event",
           new_view_dirs={m: dict(dir=vdir(m), lef_sha256=v[0], tt_lib_sha256=v[1], ff_lib_sha256=v[2], counted_child_odb_sha256=v[3]) for m, v in new.items()},
           counts=dict(ops=len(ops), entries=len(d["rows"]), types=len(set(r["type"] for r in d["rows"])), crh_entries=sum(r["module"] == "qfd_dv_s8_crh_rp1" for r in d["rows"]),
                       lane_entries=sum(r["module"] != "qfd_dv_s8_crh_rp1" for r in d["rows"]), ops_whose_file_bytes_change=sum(1 for o in ops if o.get("file_bytes_change")),
                       ops_path_only_same_bytes=sum(1 for o in ops if o.get("file_bytes_change") is False)),
           untouched="pins_file, origin_um, orient, outline_um, track_offset_um, native_port_adapter, note; every other type and top-level key",
           ops=ops)
json.dump(doc, open(S + "QC-PLAN-VIEW-EVENT-DRY.ops.json", "w"), indent=1)
print(doc["counts"])
