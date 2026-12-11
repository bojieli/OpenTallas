import json,sys,glob,os,statistics as S,re
MIN_RUN=20.0; CH_MAX=100.0; EPS=0.01; MIN_GAP=1.0
def is_lane(n,m): return 'g_ln' in n or 'lane' in m
def chans(rects, lane_flag):
    """rects: [(x0,y0,x1,y1,name,lane)] -> list of (gap,run,axis,a,b) for adjacent facing pairs (no third rect inside the strip)"""
    out=[]
    for i in range(len(rects)):
        for j in range(i+1,len(rects)):
            a,b=rects[i],rects[j]
            rx=min(a[2],b[2])-max(a[0],b[0]); ry=min(a[3],b[3])-max(a[1],b[1])
            if rx>=MIN_RUN and ry<-EPS: gap=-ry; run=rx; ax='EW-ch(stacked in y)'; lo=max(a[0],b[0]); hi=min(a[2],b[2]); ylo=min(a[3],b[3]); yhi=max(a[1],b[1]); strip=(lo,ylo,hi,yhi)
            elif ry>=MIN_RUN and rx<-EPS: gap=-rx; run=ry; ax='NS-ch(side by side)'; lo=max(a[1],b[1]); hi=min(a[3],b[3]); xlo=min(a[2],b[2]); xhi=max(a[0],b[0]); strip=(xlo,lo,xhi,hi)
            else: continue
            if gap>CH_MAX or gap<MIN_GAP: continue
            blocked=False
            for k,c in enumerate(rects):
                if k in(i,j): continue
                if c[0]<strip[2]-EPS and c[2]>strip[0]+EPS and c[1]<strip[3]-EPS and c[3]>strip[1]+EPS: blocked=True;break
            if blocked: continue
            out.append((round(gap,2),round(run,1),ax,a[4],b[4],(a[5] != b[5]) and 'LM' or (a[5] and 'LL' or 'MM')))
    return out
def row_gaps(rows, idx=(0,1)):
    """rows: [{'b':[x0,y0,x1,y1]}]. Row index = rank of distinct row y (R0 = lowest). Returns [(gap,x_left_end,x_right_start,rank)]
    for consecutive row segments of the same y (horizontal gaps cut by macros)."""
    ys=sorted({round(r['b'][1],4) for r in rows}); out=[]
    for k in idx:
        if k>=len(ys): continue
        seg=sorted((r['b'][0],r['b'][2]) for r in rows if round(r['b'][1],4)==ys[k])
        for (a0,a1),(b0,b1) in zip(seg,seg[1:]):
            g=b0-a1
            if g>=MIN_GAP: out.append((round(g,2),a1,b0,k))
    return out
def stat(v):
    return (min(v),S.median(v)) if v else (None,None)
def analyse(path):
    d=json.load(open(path))
    rects=[(m['b'][0],m['b'][1],m['b'][2],m['b'][3],m['n'].replace('u_bound.',''),is_lane(m['n'],m['m'])) for m in d['macros']]
    return d,rects
if __name__=="__main__":
    for f in sys.argv[1:]:
        d,r=analyse(f); c=chans(r,None)
        print(f,len(r),'macros;',len(c),'channels; min',min([x[0] for x in c] or [None]))
        for x in sorted(c)[:6]: print('  ',x)
