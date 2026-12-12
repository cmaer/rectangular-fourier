from dual import nx,b
from cograph import optimum
def graph(a):
 n=len(a);g=nx.Graph();g.add_nodes_from(range(n))
 for i,r in enumerate(a):
  assert 0<=r<1<<n and not (r>>i&1)
  for j in range(n):
   if (r>>j)&1:
    assert a[j]>>i&1;g.add_edge(i,j)
 return g
for name in ('scan.txt','attack.txt'):
 for row in open(name).readlines()[1:]:
  w=row.split(); n=int(w[int(name=='scan.txt')])
  z=int(w[3 if name=='scan.txt' else 2])
  a=list(map(int,w[-n:]));g=graph(a)
  assert b(g)*b(nx.complement(g))==z
  if name=='scan.txt':assert int(w[4])==optimum(n)[0]
 print('verified all witnesses in',name)
for row in open('large.txt'):
 import ast
 n,_,a=row.split(' ',2)
 x,y=a.rstrip().split(') (')
 assert ast.literal_eval(x+')')[0]==ast.literal_eval('('+y)[0]
print('all cograph products through 90 match the partition formula')
