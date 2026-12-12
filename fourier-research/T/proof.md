# A linear bound on the joint homology of complementary flag complexes

Fix any field. Let b(G) be the sum of reduced Betti numbers of the clique complex of a finite simple graph G, including degree −1, so b(∅)=1. Write a(G)=b(complement of G), the corresponding invariant of the independence complex. Vertex deletion and link give b(G) ≤ b(G−v)+b(G[N(v)]) by the long exact sequence of the pair. Dually a(G) ≤ a(G−v)+a(G−N[v]). All arguments work with separate fields for the two factors.

**Proposition.** There is an absolute C such that every n-vertex graph satisfies
\[
 b(G)a(G)\le C(n+1)\alpha^n,\qquad \alpha=4^{1/5}.
\]
The order, including the linear factor, is sharp. This argument is a research result offered for independent scrutiny. No claim of priority is intended.

**Single-factor estimate.** We use the bound of Adamaszek (Discrete Appl. Math. 173 (2014), 8–15, [arXiv:1109.4775](https://arxiv.org/abs/1109.4775)). To see it directly, pick a minimum-degree vertex v in a nonempty graph. Delete its d neighbors in sequence in the inequality for a. The final graph has isolated v, hence zero reduced homology. Every link branch removed at least d+1 vertices of the original graph, counting earlier deletions. Induction gives a ≤ d α^(n−d−1) ≤ α^n since d ≤ α^(d+1) for every integer d≥0. The last inequality follows by checking 0 through 4 and then comparing ratios (d+1)/d ≤ 5/4 < α. Apply the same to the complement.

**Overlaps.** For sets X,Y in the same finite graph let
\[
 P(X,Y)=b(G[X])a(G[Y])\alpha^{-|X\cup Y|}.
\]
Let F(t) be the supremum over all such data with |X∩Y|≤t. The single-factor estimate gives F(0)=1 and F(t)≤α^t. Complementing and swapping X,Y preserves the form of the problem. For overlap O of size t≥1 choose a vertex v on the side where its overlap degree d is at most (t−1)/2. Deleting and taking the link in the clique side gives
\[
 F(t)\le F(t-1)+F(\lfloor(t-1)/2\rfloor).
\]
The union cannot grow in a branch. This bound also covers smaller overlaps by monotonicity. Hence F(2^j) ≤ (1+2^j)F(2^{j−1}) for j≥1 by summing differences. In particular F(t)=exp(O(log²(t+2))) as an upper estimate. This preliminary argument was independently found during cross-review.

**Penalty for disjoint stars.** Put ρ=α^(−1)+α^(−6)=5/(4α)<1. If G[Y minus X] contains r vertex-disjoint copies of the star with five leaves, extra edges allowed, then
\[
 P(X,Y)\le \rho^r F(|O|).
\]
Induct on r, splitting at a star center in the independence complex on Y. Deletion loses one unique vertex and keeps r−1 stars. The link loses k≥6 unique vertices and keeps at least max(0,r−k+5) stars because six of those lost belong to one star. The two terms, divided by ρ^r F(|O|), sum to at most
\[
 \alpha^{-1}\rho^{-1}+\alpha^{-k}\rho^{-(k-5)}
 \le (\alpha^{-1}+\alpha^{-6})\rho^{-1}=1,
\]
since αρ>1. Shrinking the overlap is harmless.

**Constant cost of one link.** Now choose v of minimum degree d in G[O], complementing and swapping first if necessary so d≤(t−1)/2. The deletion term is at most F(t−1). In the clique link term the new overlap is D=N(v)∩O. The set U=O minus (D∪{v}), of size at least d, now belongs to Y alone. Normalize by the new union, which only increases this upper bound. Take any maximal packing of r disjoint five-leaf stars in G[U]. If d≤12r the link term is at most ρ^r F(12r), uniformly bounded by the subexponential estimate.

Otherwise remove the 6r packed vertices from consideration, leaving W⊂U of size at least d/2 and maximum internal degree at most four. Each w∈W was nonadjacent to v and had at least d neighbors in O, so it misses at most 6r+4 vertices of D. Double counting missing edges shows that all but at most 12r+8 vertices of D have at least |W|/2 neighbors in W. Apply delete/link in the independence complex on Y to these high-degree vertices in succession, continuing only along deletions. Each of the at most d link terms removes at least d/4 vertices of W from the union and contributes at most α^(−d/4)F(d). The final deletion term still has the r disjoint stars, with overlap at most 12r+8. Thus the entire initial clique link is bounded by
\[
 d\alpha^{-d/4}F(d)+\rho^rF(12r+8)=O(1).
\]
Both suprema are finite since log F(m)=o(m). This proves F(t)≤F(t−1)+O(1) and hence the proposition, taking X=Y=V.

**Sharpness.** A disjoint union of k cliques of sizes s_i≥2 has b=k−1 and a=∏(s_i−1), by the reduced join formula. Taking k copies of K5 gives (k−1)4^k. For every n≥10, take k=floor(n/5) and place all remaining vertices in one of the blocks, giving the same order with absolute constants. For n divisible by five the normalized ratio tends to 1/5.

## A second sharp partial result

Consider r disjoint copies of K5 with t additional independent vertices, called hubs, each joined to at most one vertex of each block. For fixed t and arbitrary attachment patterns as r increases, the upper limit of b(G)a(G)/(nα^n) is at most 1/5.

Pass to a subsequence realizing the upper limit, then to one on which s hub degrees tend to infinity and all other hub degrees remain bounded. Successively split the s large hubs using the independence-complex inequality. Each link contributes o(4^r) by the single-factor estimate and their independent status. Thus a(G)≤α^(t−s)4^r+o(4^r). Contract the clique simplices to points. This preserves homotopy type since each simplex is a contractible subcomplex, and leaves a bipartite graph of r block vertices and t hubs. Deleting bounded-degree hubs changes total reduced Betti number by O(1). If q block vertices meet the remaining s hubs, there are at most sq edges and at most r−q+s connected components. The graph's reduced Betti sum is edges minus vertices plus twice the component count minus one. It is at most r+(s−2)q+O(1) ≤ max(1,s−1)r+O(1). The ratio therefore has upper limit at most max(1,s−1)/(5α^s)≤1/5. Equality in the limit is attained for t=0, and for t=s=5 if all hubs meet every block. In the latter case the bipartite graph is complete, while the reverse triangle inequality from the same long exact sequences gives a(G)≥4^r−o(4^r).

## What remains

The proof for general graphs discards cancellation at every vertex split. The star estimate controls large sparse defects but its constant is too large for the leading coefficient. In addition, a graph can have a growing dense set alongside many disjoint cliques. Deleting a bounded number of hubs cannot capture all such examples. The suggested next lemma is an asymptotic classification of near-optimal overlap pairs including the constants in their joint deletion and link costs.
