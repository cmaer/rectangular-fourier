"""One representative of every joint orbit, with possible duplicates from stabilizers."""
from itertools import combinations
import numpy as np
import json,sys
from math import sin,pi,prod,comb
def reps(p,k,first):
    if first:
        seeds=( (0,1)+z for z in combinations(range(2,p),k-2) )
        for A in seeds:
            # Two distinct chosen vertices must map to 0 and 1 for the lexical minimum.
            if not any(tuple(sorted((x-y)*u%p for x in A))<A for y in A for z in A if z!=y for u in [pow((z-y)%p,-1,p)]):
                yield A
    else:
        # reflection and translation. Distinct rotations of cyclic gap words.
        for z in combinations(range(1,p),k-1):
            A=(0,)+z
            if not any(tuple(sorted((x-y)*u%p for x in A))<A for y in A for u in [1,-1]):
                yield A
def scan(p,k):
    bs=np.array(list(reps(p,k,False)))
    F=np.exp((2j*np.pi/p)*(np.arange(p)[:,None]*np.arange(p)%p))
    base=prod((2*sin(pi*d/p))**(k-d) for d in range(1,k))
    best=1.e99; args=None; ns=0; allnear=[]
    for a in reps(p,k,True):
        ns+=1
        M=F[np.array(a)[:,None],bs[:,None,:]]
        ratio=abs(np.linalg.det(M))/base
        for i in np.where(ratio<1.00001)[0]:
            allnear.append((a,bs[i].tolist(),float(ratio[i])))
        if a==tuple(range(k)):
            assert tuple(bs[0])==a and abs(ratio[0]-1)<1.e-5
            ratio[0]=np.inf
        if ratio.min()<best: best=float(ratio.min()); args=(a,bs[ratio.argmin()].tolist())
    assert len(bs)==(comb(p,k)//p+comb(p//2,k//2))//2
    print(json.dumps(dict(p=p,k=k,rows=ns,cols=len(bs),baseline=base,second=best,witness=args,near=allnear)),flush=True)
if __name__=='__main__':
    for item in sys.argv[1:] or ['23:3','23:4','23:5','23:6']+[str(p)+':4' for p in [29,31,37,41,43,47,53,59]]:
        scan(*map(int,item.split(':')))
