from dual import b,nx
for g in nx.graph_atlas_g():
 n=len(g)
 if n<2:continue
 print(n,b(g),b(nx.complement(g)),*(sum(1<<j for j in g[i]) for i in range(n)))
