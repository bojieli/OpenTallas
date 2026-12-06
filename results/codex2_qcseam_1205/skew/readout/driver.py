"""Install the per-bit fast data readout in a canonical die_sta TCL generator."""
from pathlib import Path
import argparse

def replace(text, bitfile):
    start = text.index('set ot_cand {}')
    if "set bitfile [open " in text[:start]:
        start = text.index("set bitfile [open ")
    end = text.index('puts "OT_SEAMS',start)
    loop=Path(__file__).with_name('fast_loop.tcl').read_text()
    return text[:start]+f'set qc_bits {{{bitfile}}}\n'+loop+text[end:]

def install(sta):
    generate=sta.sta_tcl
    def updated(*args,**kw):
        report=Path(args[6])
        return replace(generate(*args,**kw),report.with_name(report.stem+'_bits.tsv'))
    sta.sta_tcl=updated

if __name__=='__main__':
    import subprocess,sys
    p=argparse.ArgumentParser()
    p.add_argument("run",type=Path)
    p.add_argument("corner")
    p.add_argument("out",type=Path)
    p.add_argument("--compare",action="store_true")
    a=p.parse_args()
    d=a.out.resolve()
    d.mkdir(parents=True,exist_ok=False)
    native=(a.run/f"sta_ilm_{a.corner}.tcl").read_text()
    oldpath=str((a.run/f'sta_ilm_{a.corner}.txt').resolve())
    if 'open '+oldpath+' w' not in native:raise ValueError("Unrecognized text path")
    text=replace(native.replace(oldpath,str(d/'fast.txt')),d/'fast_bits.tsv')
    if a.compare:
        # Reuse identical linked design, commands, parasitics and state. Independently
        # calculate the canonical minimum over leaves for every bit and both checks.
        compare=Path(__file__).with_name('reference.tcl').read_text()
        text+=f'set ref_file {{{d/"ref.tsv"}}}\n'+compare
    tcl=d/'read.tcl'
    tcl.write_text(text)
    with (d/'sta.log').open('w') as log:
        subprocess.run([str(Path.home()/'.local/opentallas-tools/bin/sta'),'-exit',str(tcl)],stdout=log,stderr=subprocess.STDOUT,check=True)
    if 'QC_DATA_READOUT_MS' not in (d/'sta.log').read_text():raise ValueError("incomplete STA")
