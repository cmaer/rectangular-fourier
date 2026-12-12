from itertools import combinations
import numpy as np

def reps(p,k):
    seen=set()
    for tail in combinations(range(1,p),k-1):
        a=(0,)+tail
        if a in seen: continue
        for x in a:
            for y in a:
                if x!=y: seen.add(tuple(sorted((z-x)*pow(y-x,-1,p)%p for z in a)))
        if a in seen: yield a
def profile(p,A,B):
    z=np.exp(2j*np.pi/p*np.arange(p))
    ds=np.linalg.slogdet(z[np.arange(1,1+p//2)[:,None,None]*np.outer(A,B)%p])[1]
    return np.cumsum(np.sort(ds))
if __name__=='__main__':
    for p in [7,11,13,17,19,23,29,31,37]:
        for k in range(3,min(7,p//2+1)):
            I=tuple(range(k))
            ref=profile(p,I,I)
            ls=list(reps(p,k))[:150]
            best=0; rec=''
            for i,A in enumerate(ls):
                for B in ls[i:]:
                    delta=profile(p,A,B)-ref
                    if min(delta)<best-1e-6:
                        best=min(delta); rec=(A,B,1+np.argmin(delta),delta.round(3))
            print(p,k,len(ls),rec,flush=True)
