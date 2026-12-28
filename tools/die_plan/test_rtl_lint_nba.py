import os, shutil, subprocess, tempfile, unittest
from pathlib import Path

import rtl_lint

YOSYS = os.environ.get("YOSYS") or shutil.which("yosys") or next((p for p in ["/OpenROAD-flow-scripts/tools/install/yosys/bin/yosys"] if os.path.isfile(p)), None)

# KV-SIGN's r1.v: q must be pa whenever rst_n is high
R1 = """module r1(input wire ck, input wire rst_n, input wire w, input wire busy, input wire pa, output reg q, output reg f);
 always @(posedge ck or negedge rst_n)
  if(!rst_n) begin q<=0; f<=0; end
  else begin
   if(w)begin
    if(busy) f<=1;
    else begin f<=0; q<=0; end
   end
   q<=pa;
  end
endmodule
"""


def module(body):
    return ("module m(input wire ck, input wire en, input wire w, input wire pa, output reg q, output reg [3:0] v);\n localparam N=4, P=2;\n integer i;\n"
            " always @(posedge ck) begin\n " + body + "\n end\nendmodule\n")


BAD = ["if(en) begin if(w) q<=0; q<=pa; end", "if(en) q<=1; else begin if(w) q<=0; q<=pa; end",
       "case(en) 1'b1: begin if(w) q<=0; q<=pa; end default: ; endcase", "if(en) begin if(w) v<=0; for(i=0;i<2;i=i+1) v[i]<=pa; end",
       "if(en) begin for(i=0;i<2;i=i+1) begin if(w) v[i]<=0; v[i]<=pa; end end",
       # PR-REVIEW-2 on #1977: a loop index against a constant or another loop's index
       "if(en) begin if(w) v[1]<=0; for(i=0;i<2;i=i+1) v[i]<=pa; end", "if(en) begin for(i=0;i<2;i=i+1) if(w) v[i]<=0; v[1]<=pa; end",
       "if(en) begin for(i=0;i<2;i=i+1) if(w) v[i]<=0; for(i=0;i<1;i=i+1) v[i+1]<=pa; end",
       "if(en) begin for(i=0;i<2;i=i+1) begin if(w) v[i+1]<=0; v[i]<=pa; end end",
       "if(en) begin if(w) v[2]<=0; for(i=1;i<N;i=i+1) v[i]<=pa; end"]
GOOD = ["if(w) q<=0; q<=pa;", "if(en) begin q<=pa; if(w) q<=0; end", "if(en) begin if(w) q<=0; if(pa) q<=1; end",
        "if(en) begin if(w) v[0]<=0; v[1]<=pa; end", "if(en) begin if(w) q<=0; v<=0; end",
        # PR-REVIEW-2 on #1981: disjoint bits (shift registers, parameter bounds and indexes) must pass
        "if(en) begin if(w) v[0]<=pa; else v[0]<=0; for(i=1;i<4;i=i+1) v[i]<=v[i-1]; end",
        "if(en) begin if(w) v[0]<=pa; for(i=1;i<N;i=i+1) v[i]<=v[i-1]; end",
        "if(en) begin if(w) v[3]<=pa; for(i=2;i>=0;i=i-1) v[i]<=v[i+1]; end",
        "if(en) begin for(i=0;i<2;i=i+1) if(w) v[i]<=0; for(i=0;i<2;i=i+1) v[2+i]<=pa; end",
        "if(en) begin for(i=0;i<2;i=i+1) if(w) v[i]<=0; v[3]<=pa; end",
        "if(en) begin if(w) v[0]<=0; v[P]<=pa; end",
        "if(en) begin if(w) v<=0; v[pa]<=w; end", "if(en) begin if(w) v[1]<=0; v[pa]<=w; end",
        "if(en) begin for(i=0;i<2;i=i+1) begin v[i*2 +: 2]<={2{pa}}; if(w) v[i*2 +: 2]<=0; end end",
        "if(en) begin for(i=0;i<2;i=i+1) if(w) v[i]<=0; for(i=0;i<$clog2(N);i=i+1) v[2+i]<=pa; end",
        "if(en) begin for(i=0;i<2;i=i+1) begin v[i]<=0; if(w) v[i]<=pa; end end"]


@unittest.skipUnless(YOSYS, "needs yosys")
class NbaOrder(unittest.TestCase):
    def errors(self, text, extra=""):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        kit = Path(d.name)
        top = text.split()[1].split("(")[0]
        (kit / "a.sv").write_text(text)
        (kit / "config.mk").write_text(f"export DESIGN_NAME = {top}\nexport VERILOG_FILES = {kit}/a.sv\n{extra}")
        return rtl_lint.nba_order_errors(kit, YOSYS)

    def same_as_slang(self, text):
        """True when read_verilog and read_slang give equivalent logic (the bug itself, independent of NB1)"""
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        f, top = Path(d.name) / "a.sv", text.split()[1].split("(")[0]
        f.write_text(text)
        cmd = (f"read_slang {f} --top {top}; proc; opt_clean; design -stash g; read_verilog -sv {f}; hierarchy -top {top}; proc; opt_clean; "
               f"design -stash v; design -copy-from g -as gold {top}; design -copy-from v -as gate {top}; miter -equiv -ignore_gold_x "
               "-make_outputs -flatten gold gate miter; hierarchy -top miter; async2sync; sat -seq 5 -set-init-zero -prove trigger 0 -verify miter")
        r = subprocess.run([YOSYS, "-p", cmd], capture_output=True, text=True)
        if r.returncode and "proof did fail" not in r.stdout + r.stderr:
            self.skipTest("this yosys cannot run the comparison: " + (r.stdout + r.stderr)[-200:])
        return not r.returncode

    def test_the_rule_matches_what_yosys_does(self):
        self.assertFalse(self.same_as_slang(R1), "read_verilog now reads r1 correctly: NB1 can be retired for this yosys")
        for body in BAD:
            self.assertFalse(self.same_as_slang(module(body)), body)
        for body in GOOD:
            self.assertTrue(self.same_as_slang(module(body)), body)

    def test_r1_is_refused_on_read_verilog(self):
        got = self.errors(R1)
        self.assertEqual(len(got), 1, got)
        self.assertIn("a.sv:9: ERROR: NB1", got[0])
        self.assertIn(" of q ", got[0])

    def test_r1_passes_with_the_slang_frontend(self):
        self.assertEqual(self.errors(R1, "export SYNTH_HDL_FRONTEND = slang\n"), [])

    def test_forms(self):
        for body in BAD:
            self.assertTrue(self.errors(module(body)), body)
        for body in GOOD:
            self.assertEqual(self.errors(module(body)), [], body)


if __name__ == "__main__":
    unittest.main()
