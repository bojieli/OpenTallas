"""Exercise exact VNI station storage and keep the full SU consumer verdict distinct."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--slice-source", type=Path, required=True)
parser.add_argument("--vp-source", type=Path, required=True)
parser.add_argument("--out", type=Path, required=True)
args = parser.parse_args()
directory = args.out.resolve()
directory.mkdir(parents=True, exist_ok=True)
slice_source = args.slice_source
vp_source = args.vp_source
slice_text = slice_source.read_text()
vp_text = vp_source.read_text()
seam = re.search(r"ot_s81sl_cst #\(\.W\(([\d +]+)\), \.V\((\d+)\), \.D\(CS_VNI_D\)\) u_cst_vni .*?;", slice_text, re.S)
assert seam
width = sum(int(word.strip()) for word in seam[1].split("+"))
valid = int(seam[2])
assert (width, valid) == (651, 4)
modules = [re.search(rf"(?ms)^module {module}\b.*?^endmodule", vp_text)[0] for module in ("ot_s81sl_cst1", "ot_s81sl_cst")]
dut = directory / "vni_transport_dut.sv"
dut.write_text("\n\n".join(modules) + "\n")
tb = directory / "tb_vni_transport.sv"
tb.write_text(f"""
module tb_vni_transport #(parameter integer D=0);
  localparam integer W={width}, V={valid};
  reg clk=0, rst_n=1;
  reg [W-1:0] d=0, held_data=0;
  reg [V-1:0] dv=0, held_valid=0;
  wire [W-1:0] q;
  wire [V-1:0] qv;
  ot_s81sl_cst #(.W(W),.V(V),.D(D)) dut (.clk(clk),.rst_n(rst_n),.d(d),.dv(dv),.q(q),.qv(qv));
  initial begin
    #1; rst_n=0; #1;
    if (qv !== 0) $fatal(1,"reset did not clear VNI valid");
    rst_n=1;
    for (integer bit_no=0; bit_no<W+2; bit_no=bit_no+1) begin
      d=0;
      if (bit_no<W) d[bit_no]=1;
      // Alternate independent valid bits. An extra valid stage must disagree.
      dv=1 << (bit_no%V);
      #1;
      if (D==0 && (q!==d || qv!==dv)) $fatal(1,"D0 direct transport bit %0d",bit_no);
      if (D==1 && bit_no>0 && (q!==held_data || qv!==held_valid))
        $fatal(1,"D1 pre-edge capture bit %0d",bit_no);
      clk=1; #1;
      if (q!==d) $fatal(1,"VNI payload mismatch bit %0d",bit_no);
      if (qv!==dv) $fatal(1,"VNI valid skew bit %0d expected %h actual %h",bit_no,dv,qv);
      held_data=d; held_valid=dv;
      clk=0; #1;
    end
    rst_n=0; dv=0; #1;
    if (qv !== 0) $fatal(1,"reset failed after traffic");
    $display("PASS VNI transport width %0d valid %0d depth %0d",W,V,D);
  end
endmodule
""")
result = {}
for key, depth, mutation in (("off", 0, []), ("on", 1, []),
                            ("late_valid", 1, ["-DOT_S81SL_CST_MUT_LATEV"])):
    binary = directory / f"vni_transport_{key}.vvp"
    subprocess.run(["iverilog", "-g2012", "-s", "tb_vni_transport", f"-Ptb_vni_transport.D={depth}",
                    *mutation, "-o", binary, dut, tb], check=True)
    run = subprocess.run(["vvp", binary], text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    log = run.stdout.replace(str(directory) + "/", "")
    (directory / f"vni_transport_{key}.log").write_text(log)
    result[key] = dict(exit_code=run.returncode, log=log.strip())
assert result["off"]["exit_code"] == result["on"]["exit_code"] == 0
assert result["late_valid"]["exit_code"] == 1 and "VNI valid skew" in result["late_valid"]["log"]
receipt = dict(scope="production VNI transport primitive at exact width, with every data bit driven; full SU consumer remains unobserved",
               width=width, valid=valid, source={p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (slice_source,vp_source)},
               result=result)
(directory / "vni_transport_receipt.json").write_text(json.dumps(receipt, indent=2)+"\n")
print(json.dumps(receipt,indent=2))
