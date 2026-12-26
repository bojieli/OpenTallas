"""TXDP-PAIR: the stop the bind runs on its own emitted files (txdp_pair_bind.py), with planted faults"""
import json, re
from pathlib import Path
import pytest
import txdp_pair_bind as B
IMG = "localparam [31:0] D2D_TXDP_C = 32'h15011213;\nlocalparam [31:0] D2D_TXDP_K = 32'h03b2b9be;\n"
TY = {"glue": {"module": "qfd_qc_glue_part"}}


@pytest.fixture
def d(tmp_path):
    (tmp_path / "out/rtl").mkdir(parents=True)
    (tmp_path / "i.svh").write_text(IMG)
    (tmp_path / "out/rtl/qfd_qc_glue_part.sv").write_text(
        "module g; qfd_d2d_static_ovl_sf7_obs1 #(.TXDP(32'h15011213), .TXDP_MAX(32)) u (.txdp_sel(strap_d2d_rom_txdp_sel[31:0])); endmodule\n")
    own(tmp_path, 0x15011213)
    (tmp_path / "kv.sv").write_text("module s; qkd_d2d_static_sfm #(.NTX(3), .TXDP(32'h03b2b9be)) u (.ck(ck)); endmodule\n")
    return tmp_path


def own(d, v): (d / "out/bind_parent_id_straps.json").write_text(json.dumps(dict(instances=dict(glue=dict(strap_d2d_rom_txdp_sel=dict(width=32, value=v))))))
def row(**k): return dict(dict(die="QC", part_type="glue", image="i.svh", peer=dict(part="kv.sv")), **k)
def mark(d): return (d / "out/DO_NOT_COUNT_TXDP_PEER.json").exists()
def run(d, r, trial=False): return B.errors(r, TY, d, d / "out", trial)


def test_both_dies_good(d, capsys):
    assert run(d, row()) == [] and not mark(d)
    assert len(re.findall(r"TXDP-PAIR TXDP (?:QC|KV) .* OK", capsys.readouterr().out)) == 2


@pytest.mark.parametrize("trial", [False, True])
def test_wrong_value_stops_also_a_trial(d, trial):
    own(d, 0x15011214)
    e = run(d, row(), trial); assert len(e) == 1 and "port 0 is 20, the image says 19" in e[0]


@pytest.mark.parametrize("trial", [False, True])
def test_wrong_peer_stops(d, trial):
    (d / "kv.sv").write_text((d / "kv.sv").read_text().replace("03b2b9be", "039ba2ae"))
    e = run(d, row(), trial); assert len(e) == 1 and "KV" in e[0]


@pytest.mark.parametrize("peer", [None, dict(part="not_there.sv"), dict(part="kv.sv", straps="not_there.json")])
def test_missing_peer(d, peer):
    e = run(d, row(peer=peer)); assert len(e) == 1 and "needs both dies" in e[0] and not mark(d)
    assert run(d, row(peer=peer), trial=True) == [] and mark(d)


def test_missing_peer_does_not_hide_an_own_fault(d):
    own(d, 0x15011214); assert len(run(d, row(peer=None), trial=True)) == 1


@pytest.mark.parametrize("r", [dict(die="S81"), dict(part_type="nope"), dict(image=None), dict(typo=1)])
def test_bad_declaration(d, r): assert "declaration" in run(d, row(**r))[0]
def test_peer_key_must_be_given(d):
    r = row(); del r["peer"]; assert "declaration" in run(d, r)[0]


def test_no_emitted_netlist(d):
    (d / "out/rtl/qfd_qc_glue_part.sv").unlink(); assert "no emitted netlist" in run(d, row())[0]



def test_bind_of_other_types_skips(d, capsys):
    (d / "out/rtl/qfd_qc_glue_part.sv").unlink()
    assert B.errors(row(), TY, d, d / "out", False, {"nk"}) == [] and "SKIP glue" in capsys.readouterr().out
    assert "no emitted netlist" in B.errors(row(), TY, d, d / "out", False, {"glue"})[0]
    assert "declaration" in B.errors(row(die="S81"), TY, d, d / "out", False, {"nk"})[0]


def test_old_mark_goes(d):
    assert run(d, row(peer=None), trial=True) == [] and mark(d)
    assert run(d, row()) == [] and not mark(d)


def test_bind_calls_it():
    s = (Path(__file__).parent / "bind.py").read_text()
    assert re.search(r'if B\.ab\.get\("txdp_pair"\) and files:.*\n\s+import txdp_pair_bind\n\s+B\.errors\.extend\(txdp_pair_bind\.errors\([^\n]*\n\s+only_types_select\(B\.by_type, B\.types\)\)\)', s)
    assert s.index("files = B.emit(out)") < s.index("txdp_pair_bind.errors(") < s.index("undriven_census(getattr(B")
