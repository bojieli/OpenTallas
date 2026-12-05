from pathlib import Path
p=Path("tb.sv")
s=p.read_text()
old="    reg [1055:0] da, db, dc;"
inst=s[s.index("    kv3_hgland_w D ("):s.index("    reg [1055:0]")].strip()
inst=inst.replace("kv3_hgland_w D","west_original B").replace(".b_ft6_o(bd)",".b_ft6_o(bbase)").replace("cland_up_ready_w(rd)","cland_up_ready_w(rbase)").replace("cland_up_fault_w(fd)","cland_up_fault_w(fbase)")
s=s.replace(old, "    wire [1056:0] bbase; wire rbase, fbase;\n    "+inst+"\n"+old)
s=s.replace("    integer startup_mismatch", """    reg [1055:0] ba,bb,bc;
    always @(posedge clk) begin ba<=bbase[1055:0];bb<=ba;bc<=bb;end
    integer golden_baseline_payload_mismatches=0, changed_payload_mismatches=0;
    integer startup_mismatch""")
s=s.replace("        if (cyc > 100) begin","""        if (cyc>100 && bbase!==bg) begin
          golden_baseline_payload_mismatches=golden_baseline_payload_mismatches+1;
          $display("baseline vs R5f at %d epochs %b/%b diff-count %d",cyc,bbase[1056],bg[1056],$countones(bbase^bg));
        end
        if (cyc>100 && bc!==bd[1055:0]) begin
          changed_payload_mismatches=changed_payload_mismatches+1;
          $display("modified vs delayed baseline at %d",cyc);
        end
        if (cyc>100 && (ep[2] !== bd[1056] || dc !== bd[1055:0]))
          $display("modified vs delayed R5f at %d epochs %b/%b diff-count %d",cyc,ep[2],bd[1056],$countones(dc^bd[1055:0]));
        if (cyc > 100) begin""")
s=s.replace('            if (bad || startup_mismatch', '''            $display("original vs R5f mismatches=%0d modified vs delayed original mismatches=%0d",golden_baseline_payload_mismatches,changed_payload_mismatches);
            if (changed_payload_mismatches || startup_mismatch''')
p.write_text(s)
