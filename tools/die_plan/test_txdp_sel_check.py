import json, pytest
import txdp_sel_check as C
IMG = "localparam [31:0] D2D_TXDP_C = 32'h15011213;\nlocalparam [31:0] D2D_TXDP_K = 32'h03b2b9be;\n"


def run(tmp_path, qc=0x15011213, kv=0x03b2b9be, qmax=32, kmax=255, drop_port=False, drop_tie=False, inside=False, const=False, ntx=3, dup=False):
    (tmp_path / "i.svh").write_text(IMG)
    port = "" if drop_port else ".txdp_sel(" + ("32'h15011213" if inside else "strap_txdp_sel") + "), "
    if const:
        q = f"module g; qfd_d2d_static_ovl_sf7_obs1 #(.HEAD_CONTEXT(1), .TXDP(32'h{qc:08x})) u (.ck(ck)); endmodule\n"
    else:
        q = f"module g; // old: qfd_d2d_static #(.TXDP(1))\n qfd_d2d_static_ovl_sf7_obs1 #(.TXDP(32'h01010101), .TXDP_MAX({qmax})) u ({port}.x({{a, b}})); endmodule\n"
    (tmp_path / "q.sv").write_text(q * (2 if dup else 1))
    (tmp_path / "k.sv").write_text(f"module s; qkd_d2d_static_sfm #(.NTX({ntx}), .TXDP(32'h01010101), .TXDP_MAX({kmax})) u (.txdp_sel(strap_txdp_sel), .ck(ck)); endmodule\n")
    for n, i, v in (("q", "glue", qc), ("k", "sys_c", kv)):
        d = {i: {} if drop_tie and n == "q" else {"strap_txdp_sel": dict(width=32, value=v)}, "other": {"strap_ca_k_a": dict(width=6, value=1)}}
        (tmp_path / f"{n}.json").write_text(json.dumps(dict(instances=d)))
    p = lambda s: str(tmp_path / s)
    return C.main(["--image", p("i.svh"), "--qc", p("q.sv") + ("" if const else ":" + p("q.json")), "--kv", p("k.sv") + ":" + p("k.json") + ":sys_c"])


def test_good(tmp_path): assert run(tmp_path) == 0
def test_constant_form(tmp_path): assert run(tmp_path, const=True) == 0


@pytest.mark.parametrize("kw,say", [
    (dict(qc=0x15011214), "port 0 is 20, the image says 19"),
    (dict(kv=0x03b2b9bf), "port 0 is 191, the image says 190"),
    (dict(qmax=20), "above the maximum 20"),
    (dict(kmax=184), "above the maximum 184"),
    (dict(qc=0x15001213), "port 2 is 0"),
    (dict(drop_port=True), "not connected"),
    (dict(drop_tie=True), "tied on 0 instances"),
    (dict(inside=True), "inside the block"),
    (dict(qmax=0), "would be ignored"),
    (dict(const=True, qc=0x0a010308), "the image says 19"),
    (dict(dup=True), "2 link masters"),
    (dict(kv=0x04b2b9be, ntx=4), "port 3 is 4"),
])
def test_refused(tmp_path, capsys, kw, say):
    assert run(tmp_path, **kw) == 1
    assert say in capsys.readouterr().out


def test_unbuilt_port_is_not_compared(tmp_path): assert run(tmp_path, kv=0x04b2b9be, ntx=3) == 0


def test_missing_side(tmp_path):
    run(tmp_path); p = lambda s: str(tmp_path / s); a = ["--image", p("i.svh"), "--qc", p("q.sv") + ":" + p("q.json")]
    assert C.main(a) == 1 and C.main(a + ["--one-side"]) == 0 and C.main(a[:2] + ["--one-side"]) == 1


def test_names_as_the_bind_writes_them(tmp_path, capsys):
    """QC trial bind 12-26: port strap_d2d_rom_txdp_sel, connection with the full slice [31:0]"""
    (tmp_path / "i.svh").write_text(IMG)
    def go(net, tie="strap_d2d_rom_txdp_sel"):
        (tmp_path / "q.sv").write_text(f"module g; qfd_d2d_static_ovl_sf7_obs1 #(.HEAD_CONTEXT(1), .TXDP(32'h15011213), .TXDP_MAX(32)) u_d2d_rom (.a(a[0]), .txdp_sel({net}), .b(b)); endmodule\n")
        (tmp_path / "q.json").write_text(json.dumps(dict(instances=dict(glue={tie: dict(width=32, value=0x15011213)}))))
        return C.main(["--image", str(tmp_path / "i.svh"), "--qc", f"{tmp_path}/q.sv:{tmp_path}/q.json", "--one-side"])
    assert go("strap_d2d_rom_txdp_sel[31:0]") == 0
    assert go("strap_d2d_rom_txdp_sel[30:0]") == 1 and "the block selects with" in capsys.readouterr().out
    assert go("strap_d2d_rom_txdp_sel", tie="strap_d2d_rom_txdp_sel_x") == 1
