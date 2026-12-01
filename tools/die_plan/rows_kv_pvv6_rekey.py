#!/usr/bin/env python3
"""rows_kv_pvv6_rekey.py IN OUT REPORT : kv3_pv_v6 piece-3 response-data seats name stage _49, the bound netlist names _50
(gen_lint SEAT-MISS 128 of 424).  Re-key the 128 seats and the dly_latch_sites names
of the same chains; sites, netlist and latency unchanged.  With KV_PV_RX_RTL_ROOT set,
every new key must name an instance of that bound RTL and no old key may."""
import json, os, re, sys
from pathlib import Path

TYPE = "kv3_pv_v6"
REF = re.compile(r"(pd2_i_astk_E_u_strip_g_er_chain_u_er_g_owner_N_u_owner_response_data_p_2_(?:5[1-9]\d|6[0-3]\d)_pvg2_p3_)49(?!\d)")
OLD = re.compile(r"(u_pd2_i_astk_E_u_strip_g_er_chain_u_er_g_owner_N_u_owner_response_data_p_2_(\d+)_pvg2_p3_)49(\.q)")


def rekey(plan):
    sites = plan["partition_types"][TYPE]["relay_sites"]
    old = {k: OLD.fullmatch(k) for k in sites if OLD.fullmatch(k)}
    new = {k: m[1] + "50" + m[3] for k, m in old.items()}
    if sorted(int(m[2]) for m in old.values()) != list(range(512, 640)):
        raise ValueError(f"expected the 128 stale seats 512..639, found {len(old)}")
    if set(new.values()) & set(sites):
        raise ValueError("re-keyed seat already present")
    t = plan["partition_types"][TYPE]
    t["relay_sites"] = {new.get(k, k): v for k, v in sites.items()}
    latches = 0
    for row in t.get("dly_latch_sites") or []:
        for field, text in row.items():
            if isinstance(text, str) and REF.search(text):
                row[field] = REF.sub(r"\g<1>50", text)
                latches += 1
    left = REF.search(json.dumps(t))
    if left:
        raise ValueError(f"stale seat name outside relay_sites and dly_latch_sites: {left[0]}")
    return new


def main(argv):
    src, out, report = map(Path, argv[1:4])
    plan = json.loads(src.read_text())
    new = rekey(plan)
    root = os.environ.get("KV_PV_RX_RTL_ROOT")
    if root:
        ids = set(re.findall(r"\bu_pd\w+", (Path(root) / f"{TYPE}_part.sv").read_text()))
        bad = [k for k, v in new.items() if v.split(".")[0] not in ids or k.split(".")[0] in ids]
        if bad:
            raise ValueError(f"bound RTL disagrees on {len(bad)} seats, first {bad[0]}")
    out.write_text(json.dumps(plan, indent=1) + "\n")
    # the old key names are removed on purpose: declare them for the compose drop guard
    Path(str(out) + ".drop_list").write_text("".join(f"DROP partition_types.{TYPE}.relay_sites.{k}  # intended: re-keyed _49 -> _50\n" for k in sorted(new)))
    report.write_text(json.dumps({"row": "pvv6_rekey", "types": [TYPE], "renamed": len(new), "added_cycles": 0,
                                  "rtl_checked": bool(root)}, indent=1) + "\n")
    print("PVV6_REKEY", len(new))


if __name__ == "__main__":
    main(sys.argv)
