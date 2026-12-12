import numpy as np
import mpmath as m
from holdout import reps

def orbit(p):
    k=(p-1)//2
    def crest(A):
        return np.max(np.abs(F[:,A].sum(axis=1))**2)/k**2
    F=np.exp((2j*np.pi/p)*(np.arange(1,p)[:,None]*np.arange(p)%p))
    Q=sorted({x*x%p for x in range(1,p)})
    print('orbit',p,Q,crest(Q),min((crest(A),A) for A in reps(p,k,True)))

def entropy(t):
    p=[m.exp(-t)*m.besseli(n,t) for n in range(200)]
    vals=[2*t*(x-y)*m.log(x/y) for x,y in zip(p,p[1:])]
    print('d(t)',t,m.nstr(sum(vals),18),'first 4 terms',m.nstr(sum(vals[:4]),18))

m.mp.dps=50
for t in [0.01,0.1,0.5,1,2,3,5,10,20,100]:
    entropy(m.mpf(str(t)))
for p in [5,13,17]:
    orbit(p)
