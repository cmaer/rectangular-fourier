"""Enumerate periodic twins on cyclic groups and certify short lifts."""
from itertools import product
from collections import Counter
from fractions import Fraction
import json

def cost(a,b,p=None):
    c=Counter((x-y)%p if p else (x-y) for x in a for y in b)
    return sum(v**3 for v in c.values()),len(a)-max(c.values())

def test(a,p):
    b=[-x for x in a]
    e,_=cost(a,a,p); f,d=cost(a,b,p)
    if e!=f or d==0: return
    z=cost(a,a)[0]-cost(a,b)[0]
    return Fraction(z,6*d*d),d,z,a
def trials(p):
    # Complete binary choices picking one member of each antipodal pair, modulo complement
    h=p//2
    for w in product((0,h),repeat=h-1):
        a=[0]+[j+i for i,j in enumerate(w,1)]
        t=test(a,p)
        if t: yield t
if __name__=='__main__':
    out=[]
    for p in range(4,31,2):
        ts=list(trials(p))
        if not ts:continue
        r,d,z,a=min(ts)
        sample=[]
        for m in (1,2,3,10,40):
            A=[j*p+x for j in range(m) for x in a]; B=[-x for x in A]
            f,dl=cost(A,B); D=(cost(A,A)[0]-f)
            assert D==z*m*m
            sample.append([m,dl,D,D-6*dl*dl])
        out.append(dict(period=p,count=len(ts),ratio=str(r),d=d,z=z,motif=a,lifts=sample))
    print(json.dumps(out,indent=2))
