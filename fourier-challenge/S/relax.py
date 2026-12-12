from itertools import combinations
import numpy as np
for p in (5,13,17,29,37,41):
    k=p//2
    # cos(2pi ab/p)
    T=4*np.cos(2*np.pi*(np.arange(1,k+1)[:,None]*np.arange(1,k+1)%p)/p)
    good=[]
    best=1.e20
    for A in combinations(range(k),k//2):
        v=1+T[:,A].sum(axis=1)
        if v.max()<best:
            best=v.max(); arg=tuple(a+1 for a in A)
    print(p,best,np.sqrt(p),arg)
