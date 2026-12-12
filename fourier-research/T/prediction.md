# Frozen T1 prediction

For any field F, finite simple graph G on n >= 2 vertices, let b(G) denote the sum over all dimensions of reduced Betti numbers over F of the clique complex. Write G* for the complement on the same vertex set. The prediction is

    b(G)b(G*) <= max (k-1) product_i(s_i-1),

where the maximum is over integer partitions of n into k >= 1 parts s_i >= 2. Disjoint unions of cliques on s_i vertices and their complements attain the right side for maximizing partitions.

Exploration used n up to 7 in the NetworkX atlas, with F2, and exact cograph recursion to size 35. No graphs at larger sizes outside that class were explicitly tested before this lock.

Planned validation
1. Cover all isomorphism types on n=8,9 by extending an atlas representative on seven vertices, adding each new vertex with minimal degree in the new graph. Compute both F2 homologies by binary Gaussian elimination, checking against the Python implementation for the atlas. Record size, number of labeled extensions, maximum and a witness. No simulation error is involved and duplicates are allowed.
2. Extend cograph recursion to n=60 or beyond. Compare to the balanced-part formula for the RHS. Test seeded stochastic perturbations of extremal graphs and unrelated random graphs on 10 to 18 vertices over F2. Report any violation.
3. A second independent verification is desirable. A finite counterexample in any characteristic refutes the proposed theorem. Code corrections or extra searches will be logged, with no revision of this prediction.
