from itertools import combinations
def edges(X):
    return [(i,j) for i,j in combinations(X,2) if (i&j).bit_count()>=2]
def components(X):
    c={i:i for i in X}
    for i,j in edges(X):
        a,b=c[i],c[j]
        c={k:(b if x==a else x) for k,x in c.items()}
    return len(set(c.values()))
for n in range(3,6):
    for x in combinations([u for u in range(2**n) if u.bit_count()>=2],n):
        y=[sum(((r>>j)&1)<<i for i,r in enumerate(x)) for j in range(n)]
        if min(t.bit_count() for t in y)>=2 and len(set(y))==n and components(x)!=components(y):
            print(x,y,components(x),components(y),edges(x),edges(y))
            raise SystemExit
