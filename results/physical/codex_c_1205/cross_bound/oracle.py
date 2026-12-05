"""Build the unmodified two-input landing subgraph from the pinned parent bind."""
import hashlib
import re
import sys
from pathlib import Path
src = Path(sys.argv[1]).read_text()
assert hashlib.sha256(src.encode()).hexdigest() == "7d8b4da0ec7d14a7c30e0bcbf7e22a609bb87f5a6d8d7fede0b2de74d86adc10"
header = Path(__file__).with_name("crossing.sv").read_text().split(");", 1)[0]
print(header.replace("module kv3_hgland_e", "module reference")+");")
def statement(name):
    pattern = r"^\s*(?:\(\*[^\n]*?\*\)\s*)?\w+\s+(?:#\([^;\n]*\)\s+)?"+name+r"\s*\([^;]+?\);"
    matches = re.findall(pattern, src, re.M)
    assert len(matches) == 1, name
    return matches[0].strip()
print("wire cland_reader_start_ft6_i_1=ft6_reader_start_1;")
for label, ctrl, width in [("eN","e",32),("tN","t",1559)]:
    bus = "i_ectl_Q_N_" + label
    print(f"wire [{width}:0] {bus}=i_ectl_{label}_i; wire [{width}:0] cland_{bus};")
    print(f"wire fclk_in_{bus}=fclk_{ctrl}, cland_fstart_in_{bus}=writer_{ctrl};")
    print(f"wire [5:0] strap_ca_k_{bus}=strap_{ctrl};")
    print(f"wire [{width-1}:0] {bus}_q; wire {bus}_eq, landing_ready_{bus}, landing_fault_{bus};")
    if label=="tN":
        print(f"wire [{width-1}:0] {bus}_b; wire {bus}_eb; wire [50:0] cland_reader_start_{bus}_4_x;")
    for j in range(2 if label=="eN" else 0,5):
        name=f"cland_reader_start_{bus}_{j}"
        print("wire "+name+";")
        print(statement("u_"+name))
    print(statement("u_cland_"+bus))
    print(statement("u_bin_"+bus))
    if label=="tN":
        print(statement("u_lpad_"+bus))
    idx=21 if label=="eN" else 40
    print(f"wire cland_r_rst_n_t{idx}, cland_f_rst_n_t{idx};")
    print(statement(f"u_cland_collect_rst_n_t{idx}"))
    print(f"assign {ctrl}_ready=cland_r_rst_n_t{idx}; assign {ctrl}_fault=cland_f_rst_n_t{idx};")
    print(f"assign {ctrl}_epoch={bus}_eq;")
def port(inst,name):
    return re.search(r"\."+name+r"\(([^)]+)\)",statement(inst))[1]
print("assign a_bt_o="+port("u_hst2_g","ti_a")+";")
print("assign a_be_o={"+port("u_hst3_g","e_a")+","+port("u_hst2_g","e_a")+"};")
print("endmodule")
