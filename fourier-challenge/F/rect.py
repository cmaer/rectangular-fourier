import numpy as np
from itertools import combinations
from math import comb
from orbit import reps
def cyc(p,k):
    return [(0,)+b for b in combinations(range(1,p),k-1) if all((0,)+b<=tuple(sorted((x-y)*sgn%p for x in (0,)+b)) for y in b for sgn in [-1,1]) and (0,)+b<=tuple(sorted(-x%p for x in (0,)+b))]
def run(p,r,s):
    ar=list(reps(p,r)); bs=np.array(cyc(p,s))
    z=np.exp(2j*np.pi/p*np.arange(p))
    assert len(bs)==(comb(p,s)//p+comb(p//2,s//2))//2
    lo=np.ones(r-1)*np.inf; wh=[None]*(r-1)
    for i,a in enumerate(ar):
        ft=z[np.outer(a,range(p))%p]
        mats=ft[:,bs].transpose(1,0,2)
        w=np.linalg.svd(mats,compute_uv=False)**2
        out=np.zeros((len(w),r+1));out[:,0]=1
        for v in w.T: out[:,1:]+=out[:,:-1]*v[:,None]
        if i==0: ref=out[0,2:].copy(); out[0]=np.inf
        rat=out[:,2:]/ref
        vals=rat.min(0)
        for l in np.where(vals<lo)[0]: wh[l]=(a,bs[rat[:,l].argmin()].tolist())
        lo=np.minimum(lo,vals)
    print(p,r,s,len(ar)*len(bs),lo.round(6),[wh[l] for l in np.where(lo<1.0000001)[0]],flush=True)
if __name__=='__main__':
    for p in [7,11,13,17,19,23,29,31]:
        for r in range(2,min(7,p//2)+1):
            for s in range(r+1,min(p-r,p//2+1)+1):
                if comb(p,r)*comb(p,s)/p**3<3e5:run(p,r,s)
