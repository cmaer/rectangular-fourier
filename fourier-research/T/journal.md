# Research journal and reproducibility

1. Explored expected homology of random induced independence complexes. The initial calculation in explore.py compares expected signed-cycle counts for projective-plane incidence templates with a matching template. For plane order q, n=q²+q+1, the first expression is expected edges minus expected nonisolated vertices plus one on the induced incidence graph. It is a heuristic proxy, including empty realizations, not the expected total Betti number. Non-prime-power orders are formal parameter evaluations only. For a matching, m surviving edges has law Bin(n,1/4), giving E|m−1| with a correction for empty selected sides for the independence complex of the bipartite complement. The cloning argument then disposed of the unrestricted percolation question. No experimental Betti evidence was inferred from these proxies.
2. Tried charging independence-complex homology by the product of d(v)^(1/(d(v)+1)) over vertices. Adding a universal vertex to many disjoint K5 blocks changes their weights from 4^(1/5) to 5^(1/6), strictly smaller, yet the new isolated point of the independence complex increases total Betti number by one. Capping the weights at degree four restores the bound by the minimum-degree induction in proof.md, as the capped weights are nondecreasing and every branch loses at least d+1 of them. This route was retired.
3. Turned to complementary homology. Exploratory dual.py on the atlas and cograph.py suggested T1. For cographs the two coordinates (b,a) combine under disjoint union as (b1+b2+1,a1 a2), with reversed roles under graph join. Coordinatewise dominated pairs can be safely discarded. The right side for k parts is largest when the parts differ by at most one, by moving one unit from the larger to the smaller. Exploratory outputs in dual.txt and cograph.txt.
4. Locked prediction.md and recorded its digest before running the holdout. The initial scan stopped on the first eight-vertex failure. The scanner was changed to continue after reporting record violations. An explicit return was subsequently added so attack.cpp could include the scanner as a helper without compiler warnings. The predictions were unchanged. Every graph of order eight or nine arises up to isomorphism by repeatedly removing a minimum-degree vertex until an atlas representative is reached, then reversing those additions. The scanner checks 29,755 and 1,891,501 extensions respectively, with possible duplicates. It forms the augmented boundary operator over F2 on all cliques including the empty face. Total dimension is number of faces minus twice the rank. C++ uses sorted sparse XOR elimination. Python uses integer masks for the boundary vectors. Both agree on the atlas and independently computed scores for all retained record witnesses. The cograph extension through 65 still attains the partition formula. The scan's 45,000 edited and 45,000 random graphs at orders 10 through 18 produced no new violations. Edits can cancel. Edge probabilities for the independent-edge sampler range from 25 to 50 percent in integer increments, up to modulo bias.
5. Cross-review. The arithmetic lane suggested splitting the overlap, which independently recovers the subexponential estimate, and proposed a blow-up test. Our side reviewed the unique-distance case of arithmetic reconstruction. If a positive separation h has exactly one realizing pair in each set, aligning these pairs shows that the sum over v of squared triple-deck discrepancies at (h,v) is at least twice the translation distance. Repetitive sets have too few such separations for this to settle the proposed inequality.
6. Locked second.md. Local uphill search with occasional random perturbations, 55 restarts and 1,100 proposals per restart per order, revealed much larger products on orders 10 through 15. The record field in attack.cpp tracks proposals, excluding initial seeds. The count includes seeds. This adaptive search is a counterexample finder. It estimates neither maxima nor occurrence rates. The simple rational upper bound failed. The six best values do not test an infinite limit.
7. The asymmetric treatment of vertices belonging to only one factor gave the star penalty and the proof in proof.md. An independent-hub construction suggested a sharp special case. Locked third.md. Ran 260 parameter rows, some intentionally identical, and extended the exact cograph calculation to order 90. hubs.csv reports exact integer factors, the second of which is an absolute alternating face count and only a lower bound on homology. The final column is rounded for presentation. The extremal cograph values matched the partition prediction at every tested size. Neither family inspects arbitrary large graphs. The hub limit is separately proved. The mathematical proofs have not been checked in a proof assistant. No externally timestamped registration was made. Digests support integrity only.

## Reproduction

Use Python 3.11 or newer, NetworkX 3.7 and a C++17 compiler. Run from T. Replace g++ with a local equivalent as needed. The exploratory scripts and full validation use a single CPU thread per process and no web access. Run sequentially. Expected files are supplied.

~~~sh
sha256sum -c prediction.sha256
sha256sum -c second.sha256
sha256sum -c third.sha256
python explore.py > explore.txt
python incidence.py > incidence.txt
python dual.py > dual.txt
python cograph.py > cograph.txt
python atlas.py > atlas.txt
g++ -std=c++17 -O3 scan.cpp -o scan
./scan < atlas.txt > scan.txt 2> violations.txt
python advanced.py > advanced.txt
g++ -std=c++17 -O3 attack.cpp -o attack
./attack > attack.txt
python hubs.py > hubs.csv
python large.py > large.txt
python verify.py > verify.txt
~~~

Run without Python optimization so assertions stay enabled. Adjacency masks are decimal integers with bit j indicating adjacency to vertex j, starting at zero. The scan's displayed Betti pair is sorted by size and may be reversed relative to the witness. The optional scanner argument is intended for reducing the coverage target to 8. Larger targets entail large resource costs. Saved outputs and discovery locks can be copied to a fresh directory before rerunning to compare results.

The arithmetic lane independently tested 5,217,120 weighted module assignments in A/attackT.py. Each base vertex is replaced by a clique or an independent set. The link expansion used there follows by splitting each independent fiber's vector space into the span of a chosen vertex and the kernel of the coordinate-sum map. A clique fiber collapses to a representative because its vertices are true twins. In augmented clique chains, fixing a set of fibers that use the kernel leaves a shifted chain complex of their common link, with multiplicity the product of those kernel dimensions. This set must be a base clique. The boundary deleting any kernel factor vanishes. Summing over kernel subsets gives the displayed computational rule, and complementation interchanges the fiber types. The additional test identified failures of T1 at orders 8, 11, 12, 13 and 14. These assignments include duplicates and do not form a census of graphs on those orders.
