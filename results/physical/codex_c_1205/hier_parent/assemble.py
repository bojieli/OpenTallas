"""Build the west-fed parent from the R5f oracle and CODEX-C's physical children."""
import hashlib
import shutil
import errno
import os
import re
from pathlib import Path

D = Path("/dev/shm/CODEX-C")
K = D / "hier_parent"
R = K / "rtl"
R.mkdir(parents=True, exist_ok=True)
ORACLE = Path("/srv/opentallas-scratch2/claude/KV-GRID/seed/bind/rtl")
west = D / "west_composite_b"
bc = D / "west_broadcast"
def link(src, dst):
    if not dst.exists():
        try:
            os.link(src, dst)
        except OSError as exc:
            if exc.errno != errno.EXDEV:
                raise
            shutil.copyfile(src, dst)
def emit(name, s):
    (R / name).write_text(s)
def modify_once(s, pattern, out):
    t, n = re.subn(pattern, lambda _:out, s, flags=re.M)
    assert n == 1, (pattern, n)
    return t
for path in (west/"rtl").glob("ot*.sv"):
    link(path, R / path.name)
link(west/"rtl/kv3_hgi_soft_landing.sv", R/"kv3_hgi_soft_landing.sv")
link(ORACLE/"bind_cells.sv", R/"bind_cells.sv")
w = (west/"rtl/kv3_hgland_w.sv").read_text()
w = w.replace("clk, rel_i,", "clk, rr_a, rr_t10, rst_rl_204, rst_n,")
w = re.sub(r'^.* reg rr_a, rr_t10, rst_rl_204, rst_n;\n.*always @\(posedge clk\).*?\n', "", w, flags=re.M)
emit("kv3_hgland_w.sv",w)
cells = (west/"rtl/hgland_cells.sv").read_text()
emit("negative_relays.sv", cells[cells.index("module ot_dp_landing_relay_neg"):])
array = (bc / "kv3_hgi_west_columns.sv").read_text().split("    wire [1:0] a_ft0",1)[1]
array = "    wire [1:0] a_ft0" + array.split("endmodule")[0]
for idx, (letter, kind, head) in enumerate(zip("abcd", ("ea","o","ec","o"),(2,2,3,3))):
    mod = "kv3_hgcol_"+kind
    src = (bc/"gen"/("hgcol_o" if kind=="o" else mod)/"rtl"/(mod+".sv")).read_text()
    param = []
    for e in range(kind=="o",8,2):
        b = f"BSEL{e}"
        param.append((b,f"S_head{head}_e{e}_strap_bsel"))
        src = src.replace("parameter integer MUT", f"parameter [1:0] {b} = 2'd{e//2},\n    parameter integer MUT")
        src = modify_once(src, rf"\.strap_bsel\(2'b{e//2:02b}\)", f".strap_bsel({b})")
        if kind!="o":
            h = f"HID{e}"
            param.append((h,f"S_head{head}_e{e}_strap_hid"))
            src = src.replace("parameter integer MUT", f"parameter [1:0] {h} = 2'd{head},\n    parameter integer MUT")
            # Legacy single HID input feeds only this same group's physical default.
            src = src.replace(".strap_hid(strap_hid)", f".strap_hid({h})", 1)
    emit(mod+".sv",src)
    array = array.replace(f"{mod} u_{letter} (", f"{mod} #("+", ".join(f".{p}({v})" for p,v in param)+f") u_{letter} (")
for s in (bc/"gen/kv3_hgcol_ea/rtl").glob("*.sv"):
    if s.name not in ("hgcol_cells.sv","kv3_hgcol_ea.sv"):
        link(s,R/s.name)
for p in [west/"macros",bc/"kit/macros",bc/"kit_o/macros"]:
    (K/"macros").mkdir(exist_ok=True)
    for s in p.iterdir():
        link(s,K/"macros"/s.name)
s=(ORACLE/"kv3_hgi_part.sv").read_text()
assert hashlib.sha256(s.encode()).hexdigest()=="7d8b4da0ec7d14a7c30e0bcbf7e22a609bb87f5a6d8d7fede0b2de74d86adc10"
pat = re.compile(r'^[ \t]*(?:\(\*[^\n]*?\*\)[ \t]*)?(\w+)[ \t]+(?:#\([^\n;]*\)[ \t]+)?(u_\w+)[ \t]*\([^;]*?\);[^\n]*',re.M)
removed=[]
def cut(m):
    n=m[2]
    if n.startswith(("u_cland_reader_start_","u_cland_rst_","u_cland_ft","u_cland_i_ectl","u_cland_collect_rst_n_t","u_cland_reset_rst_n_t","u_bin_","u_bout_","u_ft_ft","u_head","u_hst","u_lk_nk_","u_lpad_","u_pc_lp_")) or re.match(r"u_rs_ri_head2_u_score_rst_n_r\d+$",n):
        removed.append(n)
        return ""
    return m[0]
s=pat.sub(cut,s)
assert sum(n.startswith("u_head") and re.match(r"u_head\d_e\d$", n) is not None for n in removed)==16
assert len([n for n in removed if n.startswith("u_ft_ft")])==22
def inst(module, name, ports):
    return f"{module} {name} (\n"+",\n".join(f"    .{k}({v})" for k,v in ports.items())+"\n);\n"
p=dict(clk="clk",rr_a="rst_rl_331",rr_t10="rr_t10",rst_rl_204="rst_rl_204",rst_n="rst_n",cland_tstart_in_w="cland_tstart_in",ft6_i_i="ft6_i",b_ft6_o="ft6_in",a_bt_o="a_bt",a_be_o="a_be")
for n in "fclk_in_ft6_i cland_fstart_in_ft6_i strap_ca_efall strap_ca_pad strap_ca_k_ft6_i rr_t19 rr_t23 rr_t31 rr_t40 rr_t63 rr_t21 rst_n_t21 rst_n_t58".split():
    p[n]=n
for z,idx in (("t",40),("e",21)):
    net="i_ectl_Q_N_"+z+"N"
    p.update({f"fclk_{z}":"fclk_in_"+net, f"writer_{z}":"cland_fstart_in_"+net,"strap_"+z:"strap_ca_k_"+net, "i_ectl_"+z+"N_i":net, z+"_epoch":"",z+"_ready":f"cland_r_rst_n_t{idx}",z+"_fault":f"cland_f_rst_n_t{idx}"})
p.update(cland_up_ready_w="cland_r_rst_n_t15",cland_up_fault_w="cland_f_rst_n_t15")
body = "wire [1558:0] a_bt;\nwire [31:0] a_be;\nwire [34:0] r0_out,r1_out;\n"
for n,width in ((0,2),(2,49),(5,16),(6,1057)):
    body+=f"wire [{width-1}:0] ft{n}_in, ft{n}_out;\n"
body+=inst("kv3_hgland_w","u_west",p)
p = {k:k for k in "clk rr_t13 rr_t14 rr_t6 rr_t12 rr_t2 rst_n".split()}
p.update(start="cland_start", fclk="{fclk_in_ft5_i,fclk_in_ft2_i,fclk_in_ft0_i}",writer_start="{cland_fstart_in_ft5_i,cland_fstart_in_ft2_i,cland_fstart_in_ft0_i}")
for n in (0,2,5):
    p.update({f"k{n}":f"strap_ca_k_ft{n}_i",f"ft{n}_i":f"ft{n}_i",f"a_ft{n}":f"ft{n}_in"})
for k,n in (("ready","r"),("fault","f")):
    for j in (2,12):
        p[f"{k}_t{j}"]=f"cland_{n}_rst_n_t{j}"
body+=inst("kv3_hgi_east_ft_landings","u_east",p)
array=re.sub(r"clocks_[abcd]\[\d\]","clk",array)
array=re.sub(r"rel_i\[\d\]","ri_head2_u_score_rst_n_q",array)
array=array.replace("hid_a","S_head2_e0_strap_hid").replace("hid_c","S_head3_e0_strap_hid")
body+=array
for n,w in ((0,1),(2,48),(5,15),(6,1056)):
    body+=f"reg [3:0] epoch_ft{n};\nalways @(posedge clk or negedge rst_n) if (!rst_n) epoch_ft{n}<=4'b0; else epoch_ft{n} <= {{epoch_ft{n}[2:0], ft{n}_in[{w}]}};\n"
    if n!=6:
        body+=f"assign ft{n}_o={{epoch_ft{n}[3],ft{n}_out[{w-1}:0]}};\n"
    else:
        body+="wire [1056:0] ft6_tail;\n"
        for j,(di,ei,qo) in enumerate((("ft6_out","epoch_ft6[3]","ft6_tail"),("ft6_tail","ft6_tail[1056]","ft6_o"))):
            body+=inst("ot_dp_st #(.W(1056))",f"u_ft6_tail{j}",dict(clk="clk",rst_n="rst_n",d=di+"[1055:0]",ea=ei,q=qo+"[1055:0]",eq=qo+"[1056]"))
body+="reg result_epoch;\nalways @(posedge clk or negedge rst_n) if (!rst_n) result_epoch<=1'b0; else result_epoch<=rst_n;\n"
body+="assign o_hst_Q_N_N_sN_s_b={result_epoch,r0_out[33:0]};\nassign o_head_Q_N_N__u_fts_s_b={result_epoch,r1_out[33:0]};\n"
emit("kv3_hgi_part.sv",s.replace("endmodule",body+"\nendmodule"))
print(f"replaced {len(removed)} instances; sha256 {hashlib.sha256((R/'kv3_hgi_part.sv').read_bytes()).hexdigest()}")
