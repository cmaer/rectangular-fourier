import networkx as nx
from itertools import combinations,product
from math import log2,comb
from fractions import Fraction
from collections import Counter
def monotones(n):
    if n==0:
        yield 0;yield 1
        return
    for i,j in product(monotones(n-1),repeat=2):
        if (i&j)==i:yield i+(j<<(1<<(n-1)))
def survival(f,n):
    count=Counter()
    A=[i for i in range(1<<n) if f>>i&1]
    for m in range(1<<n):
        k=m.bit_count()
        count[k]+=sum(0<v<1<<(n-k) for v in Counter(i&m for i in A).values())
    return [Fraction(count[k],comb(n,k)*(1<<k)) for k in range(n+1)]
def clock():
    for n in range(1,6):
        for f in monotones(n):
            if f.bit_count()!=1<<(n-1):continue
            p=survival(f,n)
            if any(p[i]**2<p[i-1]*p[i+1] for i in range(1,n)):
                print('clock',n,hex(f),list(map(str,p)))
                return
    print('no clock counterexample through n5')
def trees():
    for g in nx.graph_atlas_g():
        n=len(g)
        if n<=2 or n>6 or not nx.is_connected(g):continue
        edges=list(g.edges)
        if len(edges)<n:continue
        t=[set(h) for h in combinations(range(len(edges)),n-1) if nx.is_tree(nx.Graph([edges[i] for i in h]))]
        def ent(s):
            probs=Counter(tuple(i in h for i in s) for h in t)
            return sum(x/len(t)*log2(len(t)/x) for x in probs.values())
        for triple in combinations(range(len(edges)),3):
            gap=sum((-1)**(k+1)*ent(h) for k in (1,2,3) for h in combinations(triple,k))
            if gap>1.e-9:
                print('trees',edges,triple,gap,Counter(tuple(int(i in h) for i in triple) for h in t))
                return
    print('no tree counterexample through n6')
def rank(g,A):
    b={}
    for i in A:
        v=sum(1<<j for j in g[i] if j not in A)
        while v and v.bit_length() in b:v^=b[v.bit_length()]
        if v:b[v.bit_length()]=v
    return len(b)
def graphstate():
    for g in nx.graph_atlas_g():
        n=len(g)
        if n<=1 or not nx.is_connected(g):continue
        p=Counter(rank(g,{i for i in g.nodes if x>>i&1}) for x in range(1<<n))
        d=max(p)
        if any(k*(d-k)*p[k]**2<(k+1)*(d-k+1)*p[k-1]*p[k+1] for k in range(1,d)):
            print('graphstate',n,list(g.edges),p)
            return
    print('no graphstate Newton counterexample through n7')
if __name__=='__main__':clock();graphstate();trees()
if __name__=='__main__':
    for n in range(3,51):
        p=[1]+[1-Fraction(k,n)*(1-Fraction(1,2**(k-1))) for k in range(1,n)]+[0]
        for k in range(1,n):
            if p[k]**2<p[k-1]*p[k+1]:
                print('clock family',n,k,list(map(str,p[k-1:k+2])))
                break
        else:continue
        break
