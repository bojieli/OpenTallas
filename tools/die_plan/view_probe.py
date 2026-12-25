#!/usr/bin/env python3
"""view-alone DRT probe: one macro at its kit track phase, every signal pin wired to a die-edge port.

  python3 -I view_probe.py LEF OUTDIR ORIGIN_X ORIGIN_Y [R0|MY|MX|R180]   (the macro's place_macro location and orientation in a kit: track phase and pin side)
  cp <kit>/make_tracks.tcl OUTDIR/
  docker run --rm -v OUTDIR:/w <orfs image> openroad -no_splash -exit /w/run.tcl      -> OUTDIR/drc.rpt

Measures abstract pin-access defects (EOL keep-out, shorts) in minutes instead of a full route.  Positive control: run the unfixed LEF
first; it must show the class the kit showed (S81 col_h9_r2 11-29: cfg7_seq 155 EOL in the probe vs the in-kit stall)."""
import re,sys,os
def gen(lef, out, ox, oy, orient="R0"):
    flip_x, flip_y, code = {"R0": (False, False, "N"), "MY": (True, False, "FN"), "MX": (False, True, "FS"), "R180": (True, True, "S")}[orient]
    os.makedirs(out,exist_ok=True)
    t=open(lef).read(); body=t.split('\n  OBS',1)[0]
    name=re.search(r'\nMACRO (\S+)',t).group(1)
    W,H=map(float,re.search(r'SIZE ([\d.]+) BY ([\d.]+)',t).groups())
    n=lambda v:int(round(float(v)*1000))
    W,H=n(W),n(H)
    G=8640
    X=G*2+n(ox)%G; Y=G*2+n(oy)%G
    DW=X+W+G*2+(-(X+W))%G; DH=Y+H+G*2+(-(Y+H))%G
    pins=[]
    for pn,b in re.findall(r'\n  PIN (\S+)\n(.*?)\n  END \1',body,re.S):
        if not re.search(r'USE (SIGNAL|CLOCK)',b): continue
        lay=re.search(r'LAYER (\S+)',b).group(1)
        r=[n(v) for v in re.search(r'RECT\s+(?:MASK \d+\s+)?([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+)',b).groups()]
        d=re.search(r'DIRECTION (\w+)',b).group(1)
        if flip_x: r=[W-r[2],r[1],W-r[0],r[3]]
        if flip_y: r=[r[0],H-r[3],r[2],H-r[1]]
        pins.append((pn,lay,r,d))
    used=set(); P=[]
    for pn,lay,(a,b,c,d),dr in pins:
        horiz=(c-a)>=(d-b)
        if horiz:
            w=d-b; y=Y+(b+d)//2; x=0 if (a+c)//2<W//2 else DW-200
            P.append((pn,lay,(0,-w//2),(200,w//2),x,y,dr))
        else:
            w=c-a; x=X+(a+c)//2; y=0 if (b+d)//2<H//2 else DH-200
            P.append((pn,lay,(-w//2,0),(w//2,200),x,y,dr))
    esc=lambda s:s.replace('[','\\[').replace(']','\\]')
    L=['VERSION 5.8 ;','DIVIDERCHAR "/" ;','BUSBITCHARS "[]" ;','DESIGN vp ;','UNITS DISTANCE MICRONS 1000 ;',f'DIEAREA ( 0 0 ) ( {DW} {DH} ) ;',
       'COMPONENTS 1 ;',f'- u0 {name} + FIXED ( {X} {Y} ) {code} ;','END COMPONENTS',f'PINS {len(P)} ;']
    for i,(pn,lay,p0,p1,x,y,dr) in enumerate(P):
        L.append(f'- p{i} + NET p{i} + DIRECTION {"OUTPUT" if dr=="OUTPUT" else "INPUT"} + USE SIGNAL + LAYER {lay} ( {p0[0]} {p0[1]} ) ( {p1[0]} {p1[1]} ) + PLACED ( {x} {y} ) N ;')
    L+=['END PINS',f'NETS {len(P)} ;']
    for i,(pn,*_) in enumerate(P): L.append(f'- p{i} ( PIN p{i} ) ( u0 {pn} ) + USE SIGNAL ;')
    L+=['END NETS','END DESIGN','']
    open(out+'/vp.def','w').write('\n'.join(L))
    import shutil; shutil.copy(lef,out+'/macro.lef')
    open(out+'/run.tcl','w').write('''set p /OpenROAD-flow-scripts/flow/platforms/asap7
read_lef $p/lef/asap7_tech_1x_201209.lef
read_lef $p/lef/asap7sc7p5t_28_R_1x_220121a.lef
read_lef /w/macro.lef
read_def /w/vp.def
source /w/make_tracks.tcl
set_thread_count 8
set_routing_layers -signal M2-M7
global_route
detailed_route -output_drc /w/drc.rpt -droute_end_iter 12 -verbose 1
''')
    print(name,'pins',len(P),'die',DW/1000,DH/1000,'macro at',X/1000,Y/1000)
    return name, len(P)


if __name__ == "__main__":
    if len(sys.argv) not in (5, 6):
        sys.exit(__doc__)
    gen(sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), *sys.argv[5:6])
