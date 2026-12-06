"""Price a receiver phase repair against the selected bound KV pair programme.

The E phase census is grouped by its source vport. The narrow request and V
return keep their row order. The result offset is the *common* end-to-end edge
shift of the two candidate trunks, including the bank shift. The generated
record supplies calendar RTL parameters and a native link/frame cost preview.
"""
import argparse
from collections import Counter
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import sys


def digest(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def read(path):
    return json.loads(path.read_text())


def receiver_rows(halves, e_phase, ages, result_extra, issue_extra=None):
    """Resolve both halves of every bank and one constant E advance per vport."""
    lags = {}
    covered = set()
    for row in halves:
        sink = row["sink"] + "." + row["port"].replace("pv2", "pe2")
        low = row["lo"]
        if low not in (0, 128) or row["hi"] != low + 127 or (sink, low) in covered:
            raise ValueError(f"invalid or duplicate bank half at {sink}/{low}")
        covered.add((sink, low))
        port = row["source"].split(".", 1)[0]
        value = e_phase[sink][low // 128]
        if type(value) is not int or value < 0:
            raise ValueError(f"invalid E lag at {sink}/{low}")
        lags.setdefault(port, Counter())[value] += 1
    if len(covered) != 1024 or len(e_phase) != 512 or set(lags) != set(ages["vport"]):
        raise ValueError("expected 512 E bank pairs and sixteen matching boot vports")
    for port, counts in lags.items():
        if len(counts) != 1 or counts.total() != 64:
            raise ValueError(f"expected one E phase over all 64 halves from {port}: {counts}")
    advance = {port: next(iter(counts)) for port, counts in lags.items()}
    publish = {port: v["DQ"] + v["RT"] + 2 for port, v in ages["vport"].items()}
    minimum_delay = max(0, max(advance[port] - publish[port] for port in advance))
    if issue_extra is None:
        issue_extra = minimum_delay
    if not minimum_delay <= issue_extra <= max(advance.values()):
        raise ValueError(f"V request delay {issue_extra} outside {minimum_delay}..{max(advance.values())}")
    take_extra = max(advance.values())
    start_extra = take_extra - issue_extra
    if result_extra < take_extra:
        raise ValueError("common result offset precedes bank take offset")
    ports = {
        port: dict(
            e_advance_from_retimed_v=advance[port],
            e_read_shift=take_extra - advance[port],
            request_pin_to_e_output_delay=publish[port] + issue_extra - advance[port],
            v_request_extra=issue_extra,
            boot_dq=ages["vport"][port]["DQ"],
            boot_rt=ages["vport"][port]["RT"],
        )
        for port in sorted(advance)
    }
    return dict(
        bank_take_extra=take_extra,
        pv_start_extra=start_extra,
        v_issue_extra=issue_extra,
        common_result_extra=result_extra,
        result_extra_after_pv_start=result_extra - start_extra,
        effective_first_input_age={pair: fia + issue_extra for pair, fia in ages["pv"].items()},
        vport=ports,
    )


def runtime_ages(context, d_qk, d_rl, zb_add, start_extra, result_extra):
    """Integer calendar law of the selected qkd_attn_cal_gen_r17.

    Match S2..S8's clipped scan and four owners. Apply receiver shifts
    after the original adj4 calculation, so moving P0 cannot advance
    any ASTK read. The repaired pairs both use END FLOOR.
    """
    if not 1 <= context <= 8192:
        raise ValueError("native attention context outside 1..8192")
    half_count = 128 * (context >> 9) + min(context & 511, 128)
    if half_count <= 1024:
        scan = (half_count - 1) >> 3
    else:
        half_index = half_count - 65
        low = half_index & 127
        scan = 128 + 8 * (half_index >> 7) + (7 if low >= 63 else ((low >> 3) & 7))
    lmax = 156 + d_qk + scan

    def z_walk(owner):
        x = context - 1 - 128 * owner
        if x < 0:
            return 0
        if x < 127:
            return x >> 3
        low = x & 511
        tail = 15 - ((x >> 3) & 15) if (low >> 3) < 15 else 0
        return 15 * (x >> 9) + 15 - tail + int(low < 120)

    z = lmax + 265 + zb_add + max(z_walk(owner) for owner in range(4))
    p0 = 153 + d_rl + 16 * ((context + 255) >> 8)
    pv_start = z - 64 + max(0, 481 - p0) + start_extra
    return dict(LMAX=lmax, EXP=lmax+15, Z=z, HUB_LMAX=lmax+7, HUB_Z=z+261,
                HUB_RECIP=z+342, HUB_PUB=z+415, PV_START=pv_start,
                P0=p0+result_extra, P1=p0+result_extra)


@contextmanager
def compiler_path(repo):
    before = sys.path[:]
    sys.path.insert(0, str(repo))
    try:
        yield
    finally:
        sys.path[:] = before


def native_link_and_frame(compiler, calendar_path, report_path, rows, f_dly):
    """Run exact native link-window and single-user period arithmetic.

    Uses the selected baseline profile, keeps its link PHY and phase assumptions
    and grows service by the receiver shift plus any underpriced F_DLY.
    KV image regeneration and dynamic finalizer checking follow the fresh bind.
    """
    with compiler_path(compiler):
        from tools.qwen_split import d2d_link_calendar as link
        from tools.qwen_static_schedule import mu_calendar as mu
        from tools.qwen_static_schedule import mu_opcal as opcal

    source = read(calendar_path)
    layout = source["program"]
    report = read(report_path)
    profile = report["profile"]
    token_path = Path(layout["source"])
    retired = layout["retirement"]["status_delay"]
    pad = layout["layer"].get("attn_service_pad", 0)
    service_end = report["attention"]["service_end"]
    face_delta = f_dly - profile["f_dly"]
    native = [
        runtime_ages(context, profile["d_qk"], profile["d_rl"], profile["astk_zb_add"],
                     rows["pv_start_extra"], rows["result_extra_after_pv_start"])
        for context in range(1, 8193)
    ]
    need = max(
        (max(age["PV_START"] + age["P0"], age["HUB_PUB"] + max(2, 3 - (profile["fr_ofs"] or 0))) + 48 + f_dly,
         context)
        for context, age in enumerate(native, 1)
    )
    extra = max(rows["common_result_extra"] + face_delta, need[0] - service_end)
    if extra <= 0:
        raise ValueError("expected a positive service-window repair")
    first_layer = layout["layers"][0]["start"]
    handoff = compiler / layout["result_handoff"]["source"]
    head_prepare = layout["program_records"]["head_descriptor"]["earliest_safe_slot"]
    context_after_result = layout["program_records"].get("context_after_result") or {}

    def rebuild(service_pad):
        _, rebuilt = link.program_profile(
            source["txl"], source["phy_compiled"], str(token_path),
            emb_window=layout["embed"]["cycles"],
            host_stages=layout["host_relay_stages"]["value"],
            handoff=str(handoff), mu=True,
            host_req=context_after_result.get("host_req"),
            emb_fill=context_after_result.get("fill_required_edges"),
            status_delay=retired,
            attn_tx_shift=layout["attn_tx_shift"],
            rope=layout["embed"]["rope"],
            head_prepare_edges=head_prepare,
            attn_service_pad=service_pad,
            emb_stages=layout["emb_relay_stages"]["value"],
        )
        return rebuilt

    baseline = rebuild(pad)
    if (baseline["layers"], baseline["windows"], baseline["token_period"]) != (
        layout["layers"], layout["windows"], layout["token_period_pad"]["unpadded"]
    ):
        raise ValueError("baseline link windows do not reproduce")
    updated = rebuild(pad + extra)
    phase = report["profile"]["phase"]
    phase_clock = report["profile"].get("phase_ticks") or {}
    mu.KV_PHASE.update(
        PH0=phase["PH0"], lo=phase["SAFE_LOW_U"], hi=phase["SAFE_HIGH_U"],
        groups=profile["groups"], core_u=phase_clock["core"], beat_u=phase_clock["controller"],
    )

    def period(link_layout, service_shift=0, v_shift=0):
        mu.KV_ATT_END = report["mu_frame"]["att_end"] + service_shift
        mu.KV_LINK = mu.kv_link_params({"program": link_layout})
        stage = dict(report["layer_relative_roots"])
        stage1 = dict(report["stage1_roots"])
        stages = [stage1] + [dict(stage) for _ in range(35)]
        for i, stage_roots in enumerate(stages):
            stage_roots["stage_end"] = link_layout["layers"][i]["cycles"] + (first_layer if i == 0 else 0)
            stage_roots["expected_quiet"] += service_shift
            stage_roots["vgo"] += v_shift
        params = mu.kv_frame_params(stages)
        return mu.single_user_period(dict(mu.SOURCED, users=mu.KV_USERS, occupancy="measured",
                                          head_chunks=8, head_tok_ofs=opcal.EMB_T, **params))

    before = period(baseline)
    if before != report["mu_frame"]["T"]:
        raise ValueError(f"baseline frame T does not reproduce: {before}")
    latest_native_pv_start = native[-1]["PV_START"]
    old_modeled_pv_start = report["attention"]["samples"]["8192"]["fields"]["PV_START"]
    v_go_extra = latest_native_pv_start - old_modeled_pv_start + rows["v_issue_extra"]
    after = period(updated, extra, v_go_extra)
    return dict(
        native_service_need=dict(edges=need[0], worst_context=need[1], v_go_extra=v_go_extra),
        qualification="native link and single-user period calculation; new bind/recompile/co-sim pending",
        clock_ps=833,
        actual_f_dly=f_dly,
        old_model_f_dly=profile["f_dly"],
        link_inputs=dict(calendar_sha256=digest(calendar_path), report_sha256=digest(report_path),
                         link_source_sha256=digest(Path(link.__file__)), frame_source_sha256=digest(Path(mu.__file__)),
                         token_path_sha256=digest(token_path), link_phy=source["phy"], cal_ofs=source["ofs"]),
        base=dict(pad=pad, service_end=service_end, raw_link_period=baseline["token_period"],
                  frame_period=before, tok_s=1.2e9 / before),
        candidate=dict(pad=pad + extra, service_end=service_end + extra,
                       raw_link_period=updated["token_period"], frame_period=after,
                       tok_s=1.2e9 / after),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for file in ("halves", "e-phase", "boot-ages", "bind-groups", "calendar", "report", "compiler", "out"):
        parser.add_argument("--" + file, type=Path, required=True)
    parser.add_argument("--common-result-extra", type=int, required=True)
    parser.add_argument("--v-request-delay", type=int)
    parser.add_argument("--calendar-hex", type=Path, help="native r17 positive-control words for all 8,192 contexts")
    args = parser.parse_args()
    ages = read(args.boot_ages)["ages"]
    rows = receiver_rows(read(args.halves), read(args.e_phase), ages, args.common_result_extra, args.v_request_delay)
    preview = native_link_and_frame(args.compiler.resolve(), args.calendar, args.report, rows, ages["attn"]["F_DLY"])
    answer = dict(
        schema="opentallas.kv.pv_receiver_compile.v1",
        input_sha256={name: digest(getattr(args, name)) for name in ("halves", "e_phase", "boot_ages", "bind_groups")},
        receiver=rows,
        price=preview,
        attention_parameters=dict(PV_START_EXTRA=rows["pv_start_extra"], PV_RESULT_EXTRA=rows["result_extra_after_pv_start"],
                                  SERVICE_END_OVERRIDE=preview["candidate"]["service_end"]),
        controller_parameters=dict(FIA_BIAS=rows["v_issue_extra"]),
        pair_regen_env=dict(OT_KV_ATTN_SERVICE_PAD=preview["candidate"]["pad"],
                            OT_KV_TOKEN_PERIOD=preview["candidate"]["frame_period"]),
    )
    args.out.write_text(json.dumps(answer, indent=2) + "\n")
    if args.calendar_hex:
        profile = read(args.report)["profile"]
        fields = ("R", "P1", "P0", "PV_START", "HUB_PUB", "HUB_RECIP", "HUB_Z", "HUB_LMAX", "Z", "LMAX", "EXP")
        with args.calendar_hex.open("w") as out:
            for context in range(1, 8193):
                cal = runtime_ages(context, profile["d_qk"], profile["d_rl"], profile["astk_zb_add"],
                                   rows["pv_start_extra"], rows["result_extra_after_pv_start"])
                cal["R"] = preview["candidate"]["service_end"] - 48 - ages["attn"]["F_DLY"] - cal["PV_START"]
                print("".join(f"{cal[field]:04x}" for field in fields), file=out)


if __name__ == "__main__":
    main()
