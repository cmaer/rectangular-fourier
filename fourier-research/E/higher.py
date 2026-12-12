from triage import *
def higher():
    for g in nx.graph_atlas_g():
        n=len(g)
        if n<=2 or n>6 or not nx.is_connected(g):continue
        edges=list(g.edges)
        if len(edges)<4 or len(edges)<n:continue
        t=[set(h) for h in combinations(range(len(edges)),n-1) if nx.is_tree(nx.Graph([edges[i] for i in h]))]
        def ent(s):
            probs=Counter(tuple(i in h for i in s) for h in t)
            return sum(x/len(t)*log2(len(t)/x) for x in probs.values())
        for block in combinations(range(len(edges)),4):
            gap=sum((-1)**k*ent(h) for k in (1,2,3,4) for h in combinations(block,k))
            if gap>1.e-9:
                print('trees fourth difference',edges,block,gap,Counter(tuple(int(i in h) for i in block) for h in t))
                ratio=Fraction(1)
                for k in range(1,5):
                    for h in combinations(block,k):
                        counts=Counter(tuple(i in tree for i in h) for tree in t)
                        for x in counts.values():
                            ratio*=Fraction(len(t),x)**(x*(-1)**k)
                assert ratio>1
                print('tree count',len(t),'2^(tree count * gap in bits)',ratio)
                return
    print('no tree counterexample through n6')
if __name__=='__main__':higher()
