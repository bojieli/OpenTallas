"""Lower the two H8 GO headers from the repository fixture at a declared 3S ring cut."""
import json,os,sys
from pathlib import Path
from hashlib import sha256
os.environ['PYTHONDONTWRITEBYTECODE']='1'
sys.dont_write_bytecode=True
repo=Path('tree').resolve()
sys.path.insert(0,str(repo/'tools/s81_dv/layer_prog'))
import test_lower_svc_h8 as fixture
from lower_vpx import _payload,_vp,send_cfg
job=fixture.synth(8)
schedule=job.schedule(1805,3001,3763,fixture.AG['j_w'],fixture.AG['j_e'])
headers=[(key,*values[0]) for key,values in schedule['frame_words'].items() if key.startswith('GO')]
assert [k for k,_,_ in headers]==['GO','GO.1'] and len({w for _,_,w in headers})==2
def beat(mask,target,body):
    return 1 | (4<<4) | (_payload(mask,target,1,body)<<21)
for mutate in [-1,0,1]:
    ops={}
    def add(cycle,mask,target,body):
        assert cycle not in ops
        ops[cycle]=beat(mask,target,body)
    for i,(name,t,w) in enumerate(headers):
        # Focused calendar, exclusive use of VP leaf0 rows 480..487.
        row=480+4*i
        for k in range(4):
            add(30+4*i+k,0x140,5,(row+k)|(15<<10)|((w>>(128*k)&((1<<128)-1))<<14))
        # Common SEND-B programs both XR; RDOUT triggers have separate destinations.
        add(t-105,0x140,4,send_cfg('B',4,0,0x140,0,row,2))
        add(t-79,1<<8,0,_vp(6,a0=row,n=2))
        add(t-79+14+mutate,1<<6,0,_vp(6,a0=row,n=2))
    Path(f'ctl_{mutate}.hex').write_text(''.join(f'@{t:x} {word:0276x}\n' for t,word in sorted(ops.items())))
Path('fixture-gold.hex').write_text(''.join(f'{w:0128x}\n' for _,_,w in headers))
Path('fixture.json').write_text(json.dumps(dict(compiler='lower_svc.Job.schedule',fixture='test_lower_svc_h8.synth(8)',tag=job.tag,calendar='3S west ring ingress',scope='GO headers only',other_frames=[k for k in schedule['frame_words'] if not k.startswith('GO')],headers=[dict(name=n,cycle=c,word=f'{w:0128x}') for n,c,w in headers],issue_ages={'east':79,'west':65}),indent=2)+'\n')

