"""Exhaustive five-bit proof on a dyadic grid. No floating-point signs."""
import itertools as it
from decimal import Decimal as D, localcontext
from math import comb
from collections import Counter
import json, sys
import numpy as np
from scipy.linalg import hadamard
GRID=[(1,16),(1,4),(1,2),(3,4),(15,16),(63,64)]
Q=10**14
N=32
C=[comb(5,k) for k in range(6)]
def entropy(a,b):
    """P(a/b) in bits, as a fixed-point integer with error < 1 unit.
    a,b integers, |a|<=b<=2^35. Decimal ln is correctly rounded.
    """
    with localcontext() as ctx:
        ctx.prec=60
        assert abs(a)<=b<=2**35
        s=D(0)
        for x in (b+a,b-a):
            if x: s+=x*(D(x).ln()-D(b).ln())
        return int((Q*s/(2*b*D(2).ln())).to_integral_value())
def tables():
    base=np.cumprod([1]+[1+c for c in C])
    multipliers=base[:-1]
    val=np.zeros((len(GRID),base[-1]),dtype=np.int64)
    bound=np.zeros((len(GRID),7),dtype=np.int64)
    for j,(a,b) in enumerate(GRID):
        for d in range(1,7): bound[j,d]=entropy(a**d,b**d) if d<=5 else 0
        # d=5 necessarily has w=1.
        for counts in it.product(*(range(c+1) for c in C)):
            if sum(counts)!=N//2:continue
            z=sum((2*x-c)*(b+a)**(5-k)*(b-a)**k for k,(x,c) in enumerate(zip(counts,C)))
            val[j,counts@multipliers]=entropy(z,(2*b)**5)
    return multipliers,val,bound
def reps(k):
    maps=[]
    for p in it.permutations(range(4)):
        pi=np.array([sum(((i>>s)&1)<<t for t,s in enumerate(p)) for i in range(16)])
        maps.extend(pi^j for j in range(16))
    maps=np.stack(maps)
    coeff=1<<np.arange(16)
    ans=[]; seen=set()
    for subset in it.combinations(range(16),k):
        ind=np.zeros(16,dtype=np.int64)
        ind[list(subset)]=1
        if ind@coeff in seen:continue
        ans.append(ind)
        seen.update(ind[maps]@coeff)
    return ans
def main():
    multipliers,val,bound=tables()
    codes=multipliers[np.array([[(i^j).bit_count() for i in range(N)] for j in range(N)])]
    H=hadamard(N)
    levels=np.eye(6,dtype=int)[[i.bit_count() for i in range(N)]]
    summary=Counter(); tight={}
    for k in range(9):
        left=reps(k)
        right=np.ones((comb(16,k),16),dtype=np.int64)
        for i,s in enumerate(it.combinations(range(16),k)):right[i,list(s)]=0
        print('left weight',k,'orbits',len(left),'tails',len(right),file=sys.stderr,flush=True)
        f=np.empty((len(right),32),dtype=np.int64); f[:,16:]=right
        for row in left:
            f[:,:16]=row
            W=(((2*f-1)@H)**2)@levels
            assert not W[:,0].any() and (W.sum(axis=1)==N*N).all()
            d=(W>0).argmax(axis=1)
            e=5-(W[:,::-1]>0).argmax(axis=1)
            w=W[np.arange(len(d)),d]
            z=f@codes
            summary.update(zip(d.tolist(),e.tolist()))
            for j,(a,b) in enumerate(GRID):
                G=N*(w*bound[j,d]+(N*N-w)*bound[j,d+1])-N*N*val[j,z].sum(axis=1)
                tol=2*N**3
                assert (np.abs(G[e<=d+1])<=tol).all()
                for dd in np.unique(d[e>d+1]):
                    ix=np.flatnonzero((d==dd)&(e>d+1))
                    u=ix[G[ix].argmin()]
                    key=f'{a}/{b}, d={dd}'
                    if key not in tight or G[u]<tight[key]['numerator']:
                        tight[key]=dict(numerator=int(G[u]),positive=np.flatnonzero(f[u]).tolist(),masses=W[u].tolist())
                    if G[u]<=tol:
                        print(key,tight[key],file=sys.stderr)
                        raise ArithmeticError('requires tighter evaluation or is a counterexample')
    print(json.dumps(dict(tested=sum(summary.values()),support_ranges={str(k):v for k,v in sorted(summary.items())},denominator=Q*N**3,error_units=2*N**3,minimum_gap=tight),indent=2))
if __name__=='__main__':main()
