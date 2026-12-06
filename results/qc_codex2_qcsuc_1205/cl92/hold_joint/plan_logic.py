from pathlib import Path
import re, sys, math, heapq
paths = []
allpins = set()
for raw in Path('branch_paths.txt').read_text().split('Startpoint: ')[1:]:
    start = raw.split()[0]
    sequence = []
    enabled = False
    for line in raw.split('data arrival time')[0].splitlines():
        m = re.search(r'[\^v] (\S+)/(\S+) \((\S+)\)$',line)
        if not m:
            continue
        inst, pin, master = m.groups()
        if inst == start and pin not in ('CLK', 'ck', 'clk'):
            enabled = True
        if not enabled:
            continue
        if not sequence or sequence[-1][0] != inst:
            sequence.append([inst, pin, pin, master])
        else:
            sequence[-1][2] = pin
    if len(sequence) < 3:
        continue
    paths.append(sequence)
    for inst, pin, pout, _ in sequence:
        allpins.update([(inst,pin),(inst,pout)])
if sys.argv[1]=='pins':
    with open('logic_geom.tcl','w') as f:
        f.write('set blk [ord::get_db_block]\nset sc [$blk getDbUnitsPerMicron]\nset ch [open /work/logic_points.tsv w]\n')
        f.write('foreach inst [$blk getInsts] {if {![[$inst getMaster] isBlock]} continue; set b [$inst getBBox]; puts $ch [join [list macro [$inst getName] [$b xMin] [$b yMin] [$b xMax] [$b yMax]] \\t]}\nputs $ch "units\\t$sc"\n')
        for inst,p in sorted(allpins):
            f.write('set inst [ot_postplace_db_terminal $blk findInst {'+inst+'}]\n')
            f.write('if {$inst ne "NULL"} {set it [ot_postplace_db_terminal $inst findITerm {'+p+'}]; if {$it ne "NULL"} {set b [$it getBBox]; set net [$it getNet]; set n [expr {$net eq "NULL" ? 0 : [llength [$net getITerms]] + [llength [$net getBTerms]]}]; puts $ch [join [list pin {'+inst+'} {'+p+'} [$b xMin] [$b yMin] [$b xMax] [$b yMax] $n [$inst getPlacementStatus] [$inst isDoNotTouch]] \\t]}}\n')
        f.write('close $ch\n')
    sys.exit(0)
rows=[l.split('\t') for l in Path('logic_points.tsv').read_text().splitlines()]
scale=float(next(r[1] for r in rows if r[0]=='units'))
pins={}
macros=[]
for r in rows:
    if r[0]=='pin':
        x,y,X,Y=map(float,r[3:7])
        pins[r[1],r[2]]=((x+X)/(2*scale),(y+Y)/(2*scale),int(r[7]),r[8],r[9])
    elif r[0]=='macro':
        x,y,X,Y=[float(v)/scale for v in r[2:6]]
        macros.append((x-1,y-1,X+1,Y+1))
def legal(p):
    return not any(x<p[0]<X and y<p[1]<Y for x,y,X,Y in macros)
def dist(a,b):
    return abs(a[0]-b[0])+abs(a[1]-b[1])
def places(seq,i,j):
    a=pins[tuple((seq[i-1][0],seq[i-1][2]))][:2]
    b=pins[tuple((seq[j][0],seq[j][1]))][:2]
    existing=[pins[(e[0],e[1])][:2] for e in seq[i:j]]
    old=[a,*existing,b]
    # Minimize squared inter-repeater length. A cell may be placed in any
    # open channel. Seed each interval with its actual placement for rollback.
    n=len(existing)
    points=[a]
    layers=[]
    for t,p in enumerate(existing,1):
        center=[a[k]+(b[k]-a[k])*t/(n+1) for k in (0,1)]
        xs={center[0],p[0],a[0],b[0]}
        ys={center[1],p[1],a[1],b[1]}
        for x,y,X,Y in macros:
            if min(a[0],b[0])-60<X and x<max(a[0],b[0])+60 and min(a[1],b[1])-60<Y and y<max(a[1],b[1])+60:
                xs.update([x,X]); ys.update([y,Y])
        opts={(x,y) for x in xs for y in ys if legal((x,y)) and dist((x,y),center)<200}
        opts.add(p)
        layers.append(sorted(opts))
    layers.append([b])
    states={a:(0, [])}
    # A weak gate pays more delay per unit of wire capacitance than the
    # stronger repeaters on either side of it. Model that linear term
    # alongside the quadratic wire delay when assigning each segment.
    for index,opts in enumerate(layers):
        driver=seq[i-1+index][3]
        strength=re.search(r"x([0-9]+)",driver)
        fan=max(1,int(strength.group(1))) if strength else 1
        penalty=280/fan if driver.startswith(("OR","AND","AO","OA","DFF","NAND","NOR","INV","XOR")) else 100/fan
        nxt={}
        for q in opts:
            score,last=min((cost+dist(prev,q)**2+penalty*dist(prev,q), prev) for prev,(cost,_) in states.items())
            nxt[q]=(score,states[last][1]+[q])
        states=nxt
    cost,chain=states[b]
    orig=sum(dist(a,b)**2 for a,b in zip(old,old[1:]))
    if sum(dist(a,b)**2 for a,b in zip([old[0],*chain],chain))>1.25*orig:
        return []
    return list(zip(seq[i:j],existing,chain))
seen=set()
moves=[]
for seq in sorted(paths,key=lambda q:0 if 'ofbt' in q[0][0] else 1):
    able=[]
    for name,p,q,m in seq:
        data=pins.get((name,q))
        able.append(bool(re.match(r'^(?:BUF|INV|AND|NAND|OR|NOR|AO|OA|XOR|XNOR)',m) and data and data[2]==2 and data[3] not in ('LOCKED','FIRM','COVER') and data[4]=='0' and name not in seen))
    i=1
    while i<len(seq)-1:
        if not able[i]:
            i+=1;continue
        j=i
        while j<len(seq)-1 and able[j]:
            j+=1
        try:
            for (name,*_),p,q in places(seq,i,j):
                if dist(p,q)>1:
                    moves.append((name,q));seen.add(name)
        except KeyError:
            pass
        i=j
with open('logic_moves.tcl','w') as f:
    for name,m in sorted({(name,m) for seq in paths for name,p,q,m in seq if (name,q) in pins and pins[name,q][4]=='0' and re.match(r'^(?:BUF|INV|AND|NAND|OR|NOR|AO|OA|XOR|XNOR)',m) and m.endswith(('_R','_L'))}):
        f.write('set inst [ot_postplace_db_terminal $blk findInst {'+name+'}]\n')
        f.write('set other [[ord::get_db] findMaster {'+m.rsplit('_',1)[0]+'_SL}]\n')
        f.write('if {$other ne "NULL" && [$other getWidth] == [[$inst getMaster] getWidth] && [$other getHeight] == [[$inst getMaster] getHeight]} { $inst swapMaster $other }\n')
    for name,(x,y) in moves:
        f.write('set inst [ot_postplace_db_terminal $blk findInst {'+name+'}]\n')
        f.write(f'$inst setLocation {round(x*scale)} {round(y*scale)}\n')
print(f'CL92 redistribution: {len(moves)} moves across {len(paths)} paths')
