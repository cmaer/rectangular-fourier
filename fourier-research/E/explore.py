import numpy as np
from itertools import combinations
from scipy.linalg import hadamard
def phi(t):
    return ((1+t)*np.log1p(t)+(1-t)*np.log1p(-t))/(2*np.log(2))
for n in range(2,5):
    N=1<<n
    h=hadamard(N)
    w=np.array([i.bit_count() for i in range(N)])
    A=np.array([(0,)+v for v in combinations(range(1,N),N//2-1)])
    f=-np.ones((len(A),N))
    f[np.arange(len(f))[:,None],A]=1
    F=f@h/N
    W=(F[:,w==1]**2).sum(axis=1)
    C=(W<.99999)
    for t in (.1,.35,.7,.9,.99):
        g=(F*t**w)@h
        I=phi(g).mean(axis=1)
        score=(I-W*phi(t))/(1-W+1e-20)
        i=score.argmax()
        print(n,t,score[i]/phi(t*t),W[i],A[i],len(np.where(C&(score>phi(t*t)+1e-12))[0]),sum(C&np.isclose(score,phi(t*t),rtol=1.e-11,atol=1.e-13)))
