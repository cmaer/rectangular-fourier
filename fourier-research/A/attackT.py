"""Independent topological attack via weighted modules. Requires networkx."""
from itertools import product
import networkx as nx

def bf2(g):
    piv={}
    count=1
    for simplex in nx.enumerate_all_cliques(g):
        count+=1
        mask=sum(1<<i for i in simplex)
        bd=sum(1<<(mask^(1<<i)) for i in simplex)
        while bd:
            k=bd.bit_length()
            if k not in piv:
                piv[k]=bd
                break
            bd^=piv[k]
    return count-2*len(piv)

def terms(g):
    out=[]
    for F in [[]]+list(nx.enumerate_all_cliques(g)):
        link=set(g)
        for i in F: link.intersection_update(g.neighbors(i))
        b=bf2(g.subgraph(link))
        if b: out.append((sum(1<<i for i in F),len(F),b))
    return out
def rhs(n):
    return max((k-1)*(n//k-1)**(k-n%k)*(n//k)**(n%k) for k in range(1,n//2+1))
def solve():
    stats={}
    total=0
    for g in nx.graph_atlas_g():
        n=len(g)
        if n<2:continue
        a=terms(g); c=terms(nx.complement(g))
        for E in range(1<<n):
            C=(1<<n)-1-E
            p=[(l,b) for M,l,b in a if M&E==M];q=[(l,b) for M,l,b in c if M&C==M]
            for se,sc in product([1,2,3,4,5,6],repeat=2):
                x=sum((se-1)**l*b for l,b in p); y=sum((sc-1)**l*b for l,b in q)
                N=se*E.bit_count()+sc*C.bit_count()
                total+=1
                if N not in stats or stats[N][0]<x*y:stats[N]=x*y,x,y,n,E,se,sc
    print('total',total)
    print('N max bound x y n E se sc')
    for N,v in sorted(stats.items()):
        print(N,v[0],rhs(N),*v[1:])
        # The original exact claim fails here, so report every order.
if __name__=='__main__':solve()
