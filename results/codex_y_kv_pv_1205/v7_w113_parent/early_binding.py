from pathlib import Path
def add_after(text,fragment):
    old,=[line for line in text.splitlines(keepends=True) if fragment in line]
    assert 'clk_c14' not in text
    return text.replace(old,old+old.replace('clk_c13','clk_c14'))
def top(text):
    old,=[line for line in text.splitlines(keepends=True) if '.clk_c13(clk_c13),' in line]
    return add_after(text,'input  wire clk_c13,').replace(old,old+old.replace('clk_c13','clk_c14'))
def bind(text):
    text=add_after(text,'input wire clk_c13,')
    p=text.index('kv_cland_w113_ns_541f9_f17280 u_cland_i_pvw__u_ctl_req_t (')
    e=text.index(');',p)
    part=text[p:e];assert part.count('.clk(clk)')==1
    return text[:p]+part.replace('.clk(clk)','.clk(clk_c14)')+text[e:]
if __name__=='__main__':
    orig=Path('rtl');out=Path('rtl-early');out.mkdir(exist_ok=True)
    for f in orig.iterdir():
        dest=out/f.name
        if f.name=='filelist.f':dest.write_text(f.read_text().replace(str(orig.resolve())+'/',str(out.resolve())+'/'))
        elif f.name=='kv3_pv_v7_part.sv':dest.write_text(top(f.read_text()))
        elif f.name=='kv3_pv_v7_part_bound.sv':dest.write_text(bind(f.read_text()))
        elif not dest.exists():dest.symlink_to(f.resolve())
