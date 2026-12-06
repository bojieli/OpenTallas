"""Verify the three source DEFs and identify the exact streams used for merged checking."""
import hashlib
import json
from pathlib import Path

expected = {
    "kv3_pv_pair": "789231a52396854123ad47f5b1750db23704025b01fe54065ed7c57ef4020ec5",
    "kv_cland_w259_ns_fce84": "ce321b2224f52a42321f82d924d401d7fbee461db37d4e79cf9ac6eb944628e0",
    "ot_qwen_tp8_pv_join_t": "0d7346fc179b43dd1fe0be3b1eff568081ca63af3855e789954be54db5f3ee8e",
}

def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

base = Path(__file__).resolve().parent
records = {}
for master, archived in expected.items():
    work, = (base / "pack").glob(f"{master}__*.gds.work")
    stream_name = work.name.removesuffix(".work")
    published = work.parent / stream_name
    metadata = published.with_suffix(".gds.json")
    if metadata.is_file():
        rec = json.loads(metadata.read_text())
        gds = published
        state = "native wrapper finalized"
    else:
        if (work / "run.log").read_text().splitlines()[-1] != "OT_CORE_GDS_DONE":
            raise ValueError(f"{master} native writer incomplete")
        rec = json.loads((work / "core.gds.json").read_text())
        gds = published if published.exists() else work / "core.gds"
        lef, = (base.parent / "v2/views").glob(f"{master}_*/{master}.lef")
        rec["view_lef_sha256"] = sha256(lef)
        rec["db_sha256"] = sha256(base / "src" / master / "6_final.odb")
        state = "native writer done; wrapper finalization pending"
    source_def = work / "core.def"
    digest = sha256(source_def)
    if rec["master"] != master or digest != archived:
        raise ValueError(f"{master} source mismatch")
    records[master] = {
        "gds_file": stream_name,
        "capture_state": state,
        "gds_sha256": sha256(gds),
        "gds_size": gds.stat().st_size,
        "def_sha256": digest,
        **{k: rec[k] for k in ["view_lef_sha256", "db_sha256", "empty_cells", "pin_shapes_to_drawing"]},
    }
receipt = {"unit": "oth-ubuntu-881191-1796523548", "host": "epyc13", "streams": records}
(base / "pack_receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
