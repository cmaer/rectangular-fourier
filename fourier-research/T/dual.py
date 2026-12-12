import networkx as nx
def b(g):
 B={}; n=0
 for S in nx.enumerate_all_cliques(g):
  n+=1; r=0
  for x in S:r^=1<<(sum(1<<i for i in S)-(1<<x))
  while r:
   j=r.bit_length()
   if j in B:r^=B[j]
   else:B[j]=r;break
 return n+1-2*len(B)
if __name__=='__main__':
 for n in range(2,8):
  H=[g for g in nx.graph_atlas_g() if len(g)==n]
  vals=[(b(g),b(nx.complement(g))) for g in H]
  print(n, max(x*y for x,y in vals), max(min(x,y) for x,y in vals),sorted({(x,y) for x,y in vals if x>=y and x*y==max(i*j for i,j in vals)}))
