from itertools import combinations
import numpy as np
def reps(p,k,scales):
    for z in combinations(range(1,p),k-1):
        A=(0,)+z
        if not any(tuple(sorted((x-y)*u%p for x in A))<A for y in A for u in scales):
            yield A
def scan(p,k):
    bs=np.array(list(reps(p,k,[1,-1])))
    F=np.exp((2j*np.pi/p)*(np.arange(p)[:,None]*np.arange(p)%p))
    base=abs(np.linalg.det(F[:k,:k]))
    sv=np.linalg.svd(F[:k,:k],compute_uv=False)[-1]
    best=1.e9; args=None; bc=1.e9; argsc=None
    for a in reps(p,k,range(1,p)):
        M=F[np.array(a)[:,None],bs[:,None,:]]
        ratio=abs(np.linalg.det(M))/base
        si=np.linalg.svd(M,compute_uv=False)[:,-1]/sv
        ratio[abs(ratio-1)<1.e-8]=1.e9
        si[abs(si-1)<1.e-8]=1.e9
        if ratio.min()<best: best=ratio.min(); args=(a,bs[ratio.argmin()].tolist())
        if si.min()<bc: bc=si.min(); argsc=(a,bs[si.argmin()].tolist())
    print(p,k,round(float(best),8),args,round(float(bc),8),argsc,flush=True)
if __name__=='__main__':
    for p in [7,11,13,17,19]:
        for k in range(2,p//2+1): scan(p,k)
