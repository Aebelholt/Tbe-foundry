"""How long 14 Resolve lasts: ten audiences, one a day, against Wary people, holding out for 11 SL.

    python3 sim/resolve_pool.py

Skills 70/60, up to 2 Resolve a roll, always keeping 3 back. The table is in handoff/DUNE_SOLO_LOOP_DRAFT.md.
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import intrigue as I
c=I.tomllib.load(open(I.HERE / 'intrigue.toml', 'rb'))
MAX = 14
def aud(pool,tol,R,rng):
    s,total,n,h=I.Speaker([70,60],R["repeat_max"]),0,0,-(-(tol+2)//2)
    while total<11:
        n+=1; f=min(2,max(0,pool-3)); pool-=f
        total=I.add(total,s.roll(rng,10*f))
        if total<11 and rng.randint(1,10)+h<=n: return total//2,pool
    return total,pool
for name,nightly in (("TBE, 3 a night",3),("once an act",0)):
    rng=random.Random(4); wins=[0]*10; left=0; N=6000
    for _ in range(N):
        p=MAX
        for d in range(10):
            t,p=aud(p,4,c['rules'],rng); wins[d]+=t>=11; p=min(MAX,p+nightly)
        left+=p
    print(name,[f'{w/N:.0%}' for w in wins],'mean left',round(left/N,1))
