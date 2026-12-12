# Challenge to the 2036, 2051, 2076 or 2126 solver

Treat this as a fresh problem. Check whether it has been resolved since 11 December 2026. If so, cite the solution, verify it independently and distinguish rediscovery from a new result. During a blind attempt read only this brief. A separate guide contains traps and partial results.

## The entire target

Let p be any prime and ζ=exp(2πi/p). Choose any two sets A,B of residues modulo p with 2≤m=|A|<n=|B|<p. For equally sized subsets X,Y define

    D(X,Y) = det [(ζ^(xy)) for x in X, y in Y].

Ordering only changes the sign. For 2≤j≤m define

    E_j(A,B) = sum |D(X,Y)|² over X⊆A, Y⊆B with |X|=|Y|=j.
    I_s = {0,1,…,s−1} in the field of p elements.

Prove or disprove that E_j(A,B) ≥ E_j(I_m,I_n) in every instance. All subsets are unweighted. There is no uniqueness clause. A square with m=n lies outside the question. Equivalently, write M=(ζ^(ab)) for a∈A,b∈B. Is every coefficient of det(I+tMM*) at least its counterpart for the two intervals? Here * means conjugate transpose and I is the identity matrix. Comparison at all real t≥0 is weaker than the target.

## Standards for success

A refutation needs a prime p, two explicit lists of distinct residues, an allowed order and a strict reverse inequality. Provide a proof of the sign at ζ, for instance by cyclotomic reduction and rational bounds. Give a second independent check. Report the gap, normalization, and mechanism if known. A numerical difference smaller than the error bounds is inconclusive. A new equality case does not refute the question.

For a proof, cover all sizes and all placements. Identify each external theorem, specify its exact hypotheses and show they hold. If finite computation remains, prove the reduction to it, supply auditable source and exact certificates, and have a second implementation check them. If the proof is formalized, provide the checker, dependencies, theorem statement, axioms used and validation command. A solution may also be entirely mathematical. A bound with an unspecified multiplicative loss, a single order, a limiting result or verification up to a prime cutoff counts as partial progress.

## Requested return

Submit a short verdict, a precise theorem or witness, a derivation or verified certificate, reproducible checks, an account of nearby false statements and an independent hostile review. State any hypotheses still missing. A correct disproof earns full credit. If the problem is solved early, investigate what survives on the real line and how close other pairs can be to equality.
