"""Append exact-through-leaf path witnesses to each armed fast-corner Tcl snapshot."""
from pathlib import Path

HERE = Path(__file__).resolve().parent

def proof_commands(bitfile, proof):
    return ((HERE/"winner.tcl").read_text()+
            f'\nqc_prove_winners {{{Path(bitfile).resolve()}}} {{{Path(proof).resolve()}}}\n')

def install(sta):
    generate=sta.sta_tcl
    def with_winners(*args,**kwargs):
        report=Path(args[6])
        base=generate(*args,**kwargs)
        if "QC_DATA_READOUT_MS" not in base:
            raise ValueError("Winner witnesses require the QC fast readout")
        return base+"\n"+proof_commands(report.with_name(report.stem+"_bits.tsv"),
                                         report.with_name(report.stem+"_winners.tsv"))
    sta.sta_tcl=with_winners

if __name__=="__main__":
    import argparse,subprocess
    p=argparse.ArgumentParser(description="Replay full generated corner initialization and query only recorded winners.")
    p.add_argument("script",type=Path)
    p.add_argument("bits",type=Path)
    p.add_argument("out",type=Path)
    a=p.parse_args()
    out=a.out.resolve();out.mkdir(parents=True,exist_ok=False)
    t=a.script.read_text()
    # Stop before opening the canonical group report: inputs, netlist, clocks,
    # libraries and parasitic state are inherited; no production output is reopened.
    i=t.index("set fh [open ")
    src=[line for line in t.splitlines() if line.startswith("source ") and "_seams.tcl" in line]
    if len(src)!=1:raise ValueError("Could not identify seam inventory")
    replay=out/"winners.tcl"
    replay.write_text(t[:i]+src[0]+"\n"+proof_commands(a.bits,out/"winners.tsv"))
    with (out/"sta.log").open("w") as f:
        subprocess.run([str(Path.home()/".local/opentallas-tools/bin/sta"),"-exit",str(replay)],stdout=f,stderr=subprocess.STDOUT,check=True)
    if 'QC_WINNER_READOUT_MS' not in (out/'sta.log').read_text():raise ValueError('incomplete winner replay')
