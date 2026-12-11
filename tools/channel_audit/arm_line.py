"""CHANNEL-AUDIT arm line. Every number is labelled EXTRACTED (read from the placed odb dump)
or ESTIMATE (derived from a plan or kit script, odb macros unplaced). usage:
arm_line.py ARM JSON CLAIMED MODE ODB [ROOT]   MODE: leaf | svc"""
import json, sys, os, re, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analyze import chans, is_lane, row_gaps
ROT = ('R90', 'R270', 'MXR90', 'MYR90')
PLACED_NONE = 'NONE'

def apply_macro_place(macros, text):
    """overwrite bboxes from a kit macro_place.tcl (ESTIMATE source); returns count"""
    loc = {m[0]: (float(m[1]), float(m[2]), m[3]) for m in re.findall(
        r'-macro_name \{([^}]+)\} -location \{([\d.]+) ([\d.]+)\} -orientation (\w+)', text)}
    n = 0
    for m in macros:
        if m['n'] in loc:
            x, y, o = loc[m['n']]; w = m['b'][2]-m['b'][0]; h = m['b'][3]-m['b'][1]
            if (o in ROT) != (m['o'] in ROT): w, h = h, w
            m['b'] = [x, y, x+w, y+h]; n += 1
    return n

def render(arm, d, claimed, mode, odb, root='', macro_place_text=None):
    bn = os.path.basename(odb); tag = 'EXTRACTED'; src = ''
    macros = d['macros']
    if macros and all(m['st'] == PLACED_NONE for m in macros):
        if macro_place_text is None:
            return f"| {arm} | {claimed:g} | NOT MEASURED: macros unplaced in odb, no macro_place.tcl | - | {bn} |"
        n = apply_macro_place(macros, macro_place_text); tag = 'ESTIMATE'
        src = f' [kit macro_place.tcl, {n}/{len(macros)} macros, odb unplaced]'
    if not macros:
        return f"| {arm} | {claimed:g} | NOT MEASURED: odb has no macros | - | {bn} |"
    if 'R0/R1' in arm:   # claim is about placement rows R0/R1: only the row dump can answer it
        rows = d.get('rows')
        if not rows:
            return f"| {arm} | {claimed:g} | NOT MEASURED: json has no rows (dump_macros_rows.py not used); macro-bbox min is a different quantity | - | {bn} |"
        g = row_gaps(rows, (0, 1))
        if not g:
            return f"| {arm} | {claimed:g} | NOT MEASURED: no horizontal gap in R0/R1 ({len(rows)} rows) | - | {bn} |"
        w = min(x[0] for x in g)
        v = 'PASS' if w >= claimed-0.05 else 'MISS'
        return f"| {arm} | {claimed:g} | {w} ({tag}: min R0/R1 row-segment gap, {len(g)} gaps, rows are cut by macro+halo) | {v if tag=='EXTRACTED' else v+'-ESTIMATE'} | {bn}{src} |"
    r = [(m['b'][0], m['b'][1], m['b'][2], m['b'][3], m['n'].replace('u_bound.', ''), is_lane(m['n'], m['m'])) for m in macros]
    c = chans(r, None)
    par = lambda n: n.split('.')[0] if '.' in n else n.rsplit('_u_', 1)[0]
    xw = []; allm = None
    if mode == 'leaf':
        s = [x for x in c if x[5] == 'LM']; lab = 'lane-macro min'
    else:
        c = [x for x in c if par(x[3]) != par(x[4])]
        pos = {x[4]: x for x in r}
        s = [x for x in c if pos[x[3]][3] < 197 and pos[x[4]][3] < 197]; lab = 'south macro rows (y<197, die-specific constant) inter-block min'
        xw = [x[0] for x in s if min(pos[x[3]][0], pos[x[4]][0]) < 260]
        allm = min([x[0] for x in c] or [None]) if c else None
    if not s:
        return f"| {arm} | {claimed:g} | NOT MEASURED: no channel <100um found ({lab}) | NO-DATA | {bn}{src} |"
    w = min(s)
    extra = '' if mode == 'leaf' else f"; x<260 part min {min(xw) if xw else None}; whole-die inter-block min {allm}"
    v = 'PASS' if w[0] >= claimed-0.05 else 'MISS'
    return f"| {arm} | {claimed:g} | {w[0]} ({tag}: {lab}; {w[3][-28:]}|{w[4][-28:]}{extra}) | {v if tag=='EXTRACTED' else v+'-ESTIMATE'} | {bn}{src} {len(s)} ch |"

if __name__ == '__main__':
    arm, jf, claimed, mode, odb = sys.argv[1:6]; root = sys.argv[6] if len(sys.argv) > 6 else ''
    d = json.load(open(jf)); mp = None
    if d['macros'] and all(m['st'] == PLACED_NONE for m in d['macros']) and root:
        g = sorted(glob.glob(root+'/**/macro_place.tcl', recursive=True), key=os.path.getmtime)[-1:]
        if g: mp = open(g[0]).read()
    print(render(arm, d, float(claimed), mode, odb, root, mp))
