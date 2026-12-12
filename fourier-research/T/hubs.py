from random import Random
from math import prod
from fractions import Fraction

def pair(r,nb):
    # Base has r cliques of size 5, labeled within 0..4. Each hub row
    # specifies either a label or None for each clique.
    t=len(nb)
    masks=[[0]*r for i in range(1<<t)]
    e=0
    for s in range(1<<t):
        if s:
            i=(s&-s).bit_length()-1
            masks[s]=[u | (0 if v is None else 1<<v)
                      for u,v in zip(masks[s^(1<<i)],nb[i])]
        e+=(-1)**s.bit_count()*prod(z.bit_count()-4 for z in masks[s])
    # Contract every clique, then count edges - vertices + twice the number of components - 1.
    lab=list(range(r+t))
    m=0
    for i,row in enumerate(nb):
        for j,v in enumerate(row):
            if v is not None:
                m+=1
                a,b=lab[r+i],lab[j]
                if a!=b:lab=[b if x==a else x for x in lab]
    return m-r-t+2*len(set(lab))-1, abs(e)

def run():
    R=Random(1189)
    print('r,t,type,n,b,absolute_euler,product_divided_by_n_alpha_to_n')
    for r in [4,10,20,50,100]:
        for t in range(13):
            for mode in ['same','cyclic','full','half']:
                def label(i):
                    if mode=='same':return 0
                    if mode=='cyclic':return i%5
                    if mode=='full':return R.randrange(5)
                    return R.choice([None,R.randrange(5)])
                a,b=pair(r,[[label(i) for _ in range(r)] for i in range(t)])
                n=5*r+t
                print(r,t,mode,n,a,b,format(float(Fraction(a*b,n*4**r))/4**(t/5),'.9f'),sep=',')
if __name__=='__main__':run()
