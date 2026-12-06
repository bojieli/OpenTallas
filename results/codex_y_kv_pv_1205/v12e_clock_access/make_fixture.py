from pathlib import Path
import json,re,hashlib
base=Path('../generated/kv3_pv_v12e')
budget=json.loads((base/'budget.json').read_bytes())
pins=(base/'io.tcl').read_text()
places=(base/'macro_place.tcl').read_text()
plan=json.loads(Path('../generated_placement_check.json').read_bytes())
data=[]
for tap in budget['clock']['core_taps']:
    if tap['pin']!='s1__clk[0]':continue
    name,port=tap['inst'],tap['port']
    site=re.search(r'place_macro -macro_name \{'+re.escape(name)+r'\} -location \{([\d.]+) ([\d.]+)\} -orientation (\w+)',places)
    pin=re.search(r'place_pin -pin_name '+re.escape(port)+r' -layer (M\d+) -location \{([\d.]+) ([\d.]+)\} -pin_size \{([\d.]+) ([\d.]+)\}',pins)
    assert site and pin and pin[1]=='M7'
    n=lambda v:round(float(v)*1000)
    data.append(dict(name=name,port=port,pin=tap['pin'],master='kv3_pv_pair',x=n(site[1]),y=n(site[2]),orient=site[3],px=n(pin[2]),py=n(pin[3]),w=n(pin[4]),h=n(pin[5])))
assert len(data)==len({r['port'] for r in data})==8
fmt={'R0':'N','MX':'FS','MY':'FN','R180':'S'}
w,h=map(n,plan['outline_um'])
a=['VERSION 5.8 ;','DIVIDERCHAR "/" ;','BUSBITCHARS "[]" ;','DESIGN v12e_clock_eight ;','UNITS DISTANCE MICRONS 1000 ;',f'DIEAREA ( 0 0 ) ( {w} {h} ) ;','COMPONENTS 8 ;']
for r in data:a.append('- {name} {master} + FIXED ( {x} {y} ) '.format(**r)+fmt[r['orient']]+' ;')
a+=['END COMPONENTS','PINS 8 ;']
for r in data:
    port=r['port'];wx=r['w']//2;hy=r['h']//2
    a.append(f"- {port} + NET {port} + DIRECTION INPUT + USE CLOCK + LAYER M7 ( {-wx} {-hy} ) ( {wx} {hy} ) + FIXED ( {r['px']} {r['py']} ) N ;")
a+=['END PINS','NETS 8 ;']
for r in data:a.append('- {port} ( PIN {port} ) ( {name} {pin} ) + USE CLOCK ;'.format(**r))
a+=['END NETS','END DESIGN']
Path('v12e.def').write_text('\n'.join(a)+'\n')
Path('inputs.json').write_text(json.dumps(dict(plan_sha256=plan['plan_sha256'],pins=data,view_sha256=hashlib.sha256((base/'macros/kv3_pv_pair.lef').read_bytes()).hexdigest()),indent=2)+'\n')
