"""Optional proof chains for the two column views with access transformations.

For BFP, supply 6_final.odb and two exports from those exact bytes. Use
write_abstract_lef -bloat_factor 0 for b0.lef and abstract_exact.py with
AE_CUTS_ODB / AE_CUTS_OUT for cuts.json. The signed child exported both
pinned files in a private OpenROAD 26Q3-1510-g6cb3f2b704 replay.

For CFIFO, supply the original OBS-only dsfd_cfifo_crs4.lef and the
macros_only_42.gds witness from the CL574 pilot. Requires KLayout Python.
"""
import hashlib
import json
from pathlib import Path
import tempfile

HERE = Path(__file__).resolve().parent
BFP = "ot_s81_cfg7_seq_bfp"
BFP_DB = "ba6f142adeaaa0e64e5348c8551aefbe4ecfdd51600d1c3e93ae00736ba2bfa1"
BFP_CUTS = "d84b2224e3c688eb05a804fdd732a5918c64b036d604ae5084ccd6451810882e"
BFP_LEF = "cb43993ceb3d602c2b55ca17c54b85518799a408bf2eee2302a6b19ee7b4f920"
BFP_TT = "c5930d97639059a9a888480a5a82fa07fda9c68165ffb5c00b0b6bccf1ad419a"
BFP_FF = "d04f935827174ebfbfaa7a451e03259b6a3a0fb610fb7c0b664ba4caf4418e4a"


def checked(data, expected, name):
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"{name} SHA-256 mismatch")
    return data


def verify_bfp(evidence, candidate, restore_base):
    from abstract_exact import add_cut_obs
    from clock_pin_access import ensure_net1454_obs
    from view_lef import repair_cfg7_clock_port

    receipt = json.loads((HERE / "column_cut_receipts" / (BFP + ".json")).read_text())
    if receipt["schema"] != "opentallas.abstract_exact.v4" or receipt["verdict"] != "OK":
        raise ValueError("unexpected BFP producer receipt")
    archive = HERE / "porous_views_data" / "ot_s81_cfg7_seq_bfp.lef.d8b84d75e497.receipt.json"
    if json.loads(archive.read_text())["source"]["odb_sha256"] != BFP_DB:
        raise ValueError("BFP signed archive disagrees with the expected database")
    checked((evidence / "6_final.odb").read_bytes(), BFP_DB, "6_final.odb")
    checked((evidence / "b0.lef").read_bytes(), receipt["detail_sha256"], "b0.lef")
    cuts = json.loads(checked((evidence / "cuts.json").read_bytes(), BFP_CUTS, "cuts.json"))

    # Reconstruct the producer's erroneous clock port in memory only.
    # Require the exact original receipt, then replay the two real repairs.
    data = checked(candidate.read_bytes(), BFP_LEF, BFP)
    covered = restore_base(data).decode()
    guard = "    LAYER M5 ;\n      RECT 4.464 29.365 15.96 30.899 ;\n"
    suffix = "  END\nEND " + BFP + "\nEND LIBRARY\n"
    if not covered.endswith(guard + suffix):
        raise ValueError("missing BFP net1454 obstruction")
    repaired = covered.removesuffix(guard + suffix) + suffix
    invalid = "    PORT\n      LAYER M5 ;\n        RECT  4.464 29.365 15.96 30.899 ;\n    END\n"
    original = repaired.replace("  END clk[0]\n", invalid + "  END clk[0]\n")
    checked(original.encode(), receipt["out_sha256"], "original clock view")
    if repair_cfg7_clock_port(original) != repaired or ensure_net1454_obs(repaired)[0] != covered:
        raise ValueError("clock-port repair replay mismatch")
    with tempfile.TemporaryDirectory() as tmp:
        src, dst = Path(tmp) / "base.lef", Path(tmp) / "overlay.lef"
        src.write_bytes(covered.encode())
        if add_cut_obs(src, dst, cuts) != {"V4": 536} or dst.read_bytes() != data:
            raise ValueError("BFP cut overlay mismatch")
    return dict(odb=BFP_DB, base=hashlib.sha256(covered.encode()).hexdigest(), lef=BFP_LEF,
                tt=BFP_TT, ff=BFP_FF, receipt="column_cut_receipts/" + BFP + ".json",
                detail=receipt["detail_sha256"], cuts=BFP_CUTS, original=receipt["out_sha256"])


def verify_cfifo(evidence, row, restore_base):
    import cfifo_access as cf

    original = evidence / (cf.MASTER + ".lef")
    data = checked(original.read_bytes(), row["lef"], "CFIFO original")
    checked(restore_base(data), row["base"], "CFIFO producer")
    with tempfile.TemporaryDirectory() as tmp:
        result = cf.stage(original, evidence / "macros_only_42.gds", Path(tmp) / "checked")
        checked(result.read_bytes(), cf.EXPECTED, "CFIFO edge replay")
    return dict(row, original=row["lef"], lef=cf.EXPECTED, window=cf.WINDOW)
