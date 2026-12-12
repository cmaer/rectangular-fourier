"""Secondary tests on unions of multiplicative cosets.
Choose all even indices 4..20 dividing p-1, p=41..401, reduce by cycling coset labels.
Floating point search with exact difference-count follow-up on all near minimizers.
"""
from itertools import combinations,islice
from math import sqrt
import numpy as np
def scan(p,h):
    for g in range(2,p):
        if len({pow(g,i,p) for i in range(p-1)})==p-1: break
    C=np.array([[pow(g,i,p) for i in range(j,p-1,h)] for j in range(h)])
    Z=np.exp((2j*np.pi/p)*np.arange(p))
    T=Z[C].sum(axis=1)
    L=T[(np.arange(h)[:,None]+np.arange(h))%h]
    bound=(sqrt(p)+1)/2
    cosets=combinations(range(1,h),h//2-1)
    n=ties=0; sec=1.e20; amb=[]
    χ=np.zeros(p,dtype=int)
    χ[C[::2]]=1; χ[C[1::2]]=-1
    while True:
        chunk=[(0,)+x for x in islice(cosets,4096)]
        if not chunk:break
        n+=len(chunk)
        ratios=np.max(abs(L[np.array(chunk)].sum(axis=1)),axis=1)/bound
        for j in np.where(ratios<1.0000001)[0]:
            A=C[list(chunk[j])].flatten()
            D=2*np.bincount(((A[:,None]-A)%p).flatten(),minlength=p)-(p-3)//2
            D[0]=0
            if np.array_equal(D,χ) or np.array_equal(-D,χ):ties+=1
            else:amb.append((chunk[j],float(ratios[j])))
        sec=min(sec,float(ratios[ratios>=1.0000001].min(initial=1.e20)))
    print(p,h,n,ties,round(sec,10) if sec!=1.e20 else '-',amb,flush=True)
if __name__=='__main__':
    for p in range(41,402,4):
        if all(p%k for k in range(2,p)):
            for h in range(4,21,2):
                if (p-1)%h==0:scan(p,h)
