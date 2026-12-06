from pathlib import Path
import json,hashlib,re
base=Path.cwd()
text=(base/'kv3_pv_pair.lef').read_text()
shapes=json.loads((base/'access_raw.json').read_bytes())['V5']
assert len(shapes['rects'])==6 and shapes['nonrect']==0
obs=re.search(r'(?ms)^  OBS\s*$.*?^  END\s*$',text)
assert obs and 'LAYER V5 ;' not in obs[0]
position=text.rfind('  END',obs.start(),obs.end())
assert position>obs.start() and text[position:position+5]=='  END'
extra='    LAYER V5 ;\n'+''.join('      RECT '+' '.join(f'{v:.6f}' for v in box)+' ;\n' for box in shapes['rects'])
new=text[:position]+extra+text[position:]
assert new.replace(extra,'',1)==text
out=base/'via-guard';out.mkdir(exist_ok=True)
(out/'macro.lef').write_text(new)
q=dict(scope='Only six real V5 child cuts within the clock access window are added to the parent routing obstruction inventory. All original pin blocks and original obstructions are byte-identical.',base_sha256=hashlib.sha256(text.encode()).hexdigest(),view_sha256=hashlib.sha256(new.encode()).hexdigest(),child_def_sha256='789231a52396854123ad47f5b1750db23704025b01fe54065ed7c57ef4020ec5',v5_rectangles_um=shapes['rects'])
(out/'view_receipt.json').write_text(json.dumps(q,indent=2)+'\n')
print(q['base_sha256'],q['view_sha256'])
