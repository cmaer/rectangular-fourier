"""Test whether the sorted Fourier magnitudes squared of every subset are dominated by intervals, and whether decreasing optimization closes a proof of e2."""
import numpy as np
from itertools import combinations
for p in (7,11,13,17,19):
    for b in range(3,p//2+1):
        samples=np.asarray(list(combinations(range(1,p),b-1)))
        V=abs(np.exp(2j*np.pi*np.outer(samples,range(1,(p+1)//2))/p).reshape(*samples.shape,p//2).sum(axis=1)+1)**2
        S=np.sort(V)[:,::-1].cumsum(axis=1)
        n,m=np.unravel_index((S-S[0]).argmax(),S.shape)
        if S[n,m]-S[0,m]>1e-7:
            print(p,b, [0,*samples[n].tolist()],m+1,round(S[n,m]-S[0,m],6),'exceeds interval for top t terms')
        else:
            print(p,b,'no failure')
