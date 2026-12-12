"""Generator for cert.cpp. Every affine orbit has a member containing 0,1.
The sum of orbit sizes is checked independently. A relative dilation h
accounts for the freedom to normalize the two sets separately."""
import sys
from math import comb
from itertools import combinations
from functools import lru_cache
sys.path.insert(0,'../S')
from roots import cs
@lru_cache(None)
def aff(p,m):
    if m>p//2:
        out=[tuple(sorted(set(range(p))-set(x))) for x in aff(p,p-m)]
        # first complement is translated back to [0,m) for transparency
        out[0]=tuple(range(m))
        return out
    seen=set(); out=[]; ct=0
    for tail in combinations(range(2,p),m-2):
        a=(0,1)+tail
        if a in seen: continue
        orbit={tuple(sorted((x-y)*pow((z-y)%p,-1,p)%p for x in a))
               for y in a for z in a if y!=z}
        assert not seen.intersection(orbit)
        seen.update(orbit); out.append(a)
        assert len(orbit)*p*(p-1)%(m*(m-1))==0
        ct+=len(orbit)*p*(p-1)//(m*(m-1))
    assert ct==comb(p,m)
    return out
def send(p,m,n,aa,bb):
    print(p,m,n,len(aa),len(bb));print(*(next(cs(i,p)) for i in range(p)))
    for a in aa+bb: print(*a)
if __name__=='__main__':
    if sys.argv[1]=='fresh':
        jobs=[(p,3,4) for p in [37,41,43,47]]+[(37,4,5)]
    elif sys.argv[1]=='more':
        jobs=[(p,m,n) for p in [23,29,31] for m in range(3,6) for n in range(m+1,min(m+3,8)) if p==23 or m==3]+[(p,4,5) for p in [41,43,47,53,59,61,67]]
    else: jobs=[(p,m,n) for p in map(int,sys.argv[1:]) for m in range(2,p//2+1) for n in range(m+1,p-m+1)]
    for p,m,n in jobs:send(p,m,n,aff(p,m),aff(p,n))
