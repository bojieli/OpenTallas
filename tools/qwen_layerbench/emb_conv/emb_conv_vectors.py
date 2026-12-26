# rows: every code with extreme and random BF16 scales; reference = numpy float32 product as in the golden model
import numpy as np
rng=np.random.default_rng(3)
sc=[0x3f80,0x0080,0x00ff,0x7f00,0x7f7f,0x7b80,0x3fff,0x3f81,0xbf80,0x0000,0x7f80,0x0001]+[int(x) for x in rng.integers(0x3000,0x4400,36)]
C=len(sc); f=[open(n,'w') for n in('code.hex','scale.hex','ref.hex','sfault.hex')]
for i,s in enumerate(sc):
    c=np.concatenate([rng.permutation(256) for _ in range(16)]).astype(np.uint8)
    v=np.uint32(s<<16).view(np.float32)
    with np.errstate(all='ignore'): x=(c.view(np.int8).astype(np.float32)*v).astype(np.float32)
    e=(s>>7)&255; bad=e in(0,255) or not np.isfinite(x).all()
    b=x.view(np.uint32).copy(); b[c==0]=0
    f[0].writelines(c[64*k:64*k+64][::-1].tobytes().hex()+'\n' for k in range(64)); f[1].write(f'{s:04x}\n')
    f[2].writelines(''.join(f'{w:08x}' for w in b[16*k:16*k+16][::-1])+'\n' for k in range(256)); f[3].write(f'{int(bad)}\n')
print(C)
