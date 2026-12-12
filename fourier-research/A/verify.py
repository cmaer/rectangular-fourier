"""Check extremal records independently by literal ordered triples and direct translations."""
from collections import Counter
from itertools import product,combinations
from math import comb
import json,csv

def points(mask): return {i for i in range(mask.bit_length()) if (mask>>i)&1}
def deck(a): return Counter((i-k,j-k) for i,j,k in product(a,repeat=3))
def check(a,b):
    best=max(len(a&{x+t for x in b}) for t in range(min(a)-max(b),max(a)-min(b)+1))
    ta,tb=deck(a),deck(b)
    D=sum((ta[t]-tb[t])**2 for t in ta.keys()|tb.keys())
    d=len(a)-best
    assert D%12==0 and D>=12*d*d
    return D,d

def main():
    rows=list(csv.DictReader(open('scan.csv')))
    for r in rows:
        a,b=map(points,map(int,(r['a_bits'],r['b_bits'])))
        D,d=check(a,b)
        assert d==int(r['d']) and D-12*d*d==int(r['min_margin'])
    pairs=(comb(28,14)-2**14-comb(20,10)+2**10)//2
    refs=(2**24-2**16+sum(2**(i//2) for i in range(17,25)))//2
    for mode,total in [('pairs',pairs),('reflection',refs)]:
        rr=[r for r in rows if r['mode']==mode]
        assert sum(int(r['count']) for r in rr)==total
        assert sum(int(r['negative']) for r in rr)==0
        print(mode,total,'minima verified',len(rr))
    # Full direct rerun for the smaller new diameter 11. Cache ordered triple data.
    sets=[points(m) for m in range(1,1<<12,2)]
    decks=[deck(a) for a in sets]
    norms=[sum(t*t for t in q.values()) for q in decks]
    cnt=0; eq=0
    for j,b in enumerate(sets):
        if 11 not in b: continue
        for i in range(j):
            a=sets[i]
            if len(a)!=len(b): continue
            d=len(a)-max(len(a&{x+t for x in b}) for t in range(-max(b),max(a)+1))
            D=norms[i]+norms[j]-2*sum(k*decks[j][t] for t,k in decks[i].items())
            assert D>=12*d*d
            eq+=D==12*d*d; cnt+=1
    print('diameter 11 literal enumeration',cnt,'equality',eq)
    for r in json.load(open('cyclic.json')):
        for m,d,z,_ in r['lifts'][:3]:
            a={k*r['period']+x for k in range(m) for x in r['motif']}
            assert check(a,{-x for x in a})==(2*z,d)
    print('selected periodic lifts verified')
if __name__=='__main__': main()
