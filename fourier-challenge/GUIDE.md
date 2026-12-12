# Research guide and benchmark

This package is self-contained. After an unaided attempt, read the paper in paper/ and the notes in L/ and R/. The initial project generated several candidates and selected this one after a related failure. All supplied proofs are unrefereed research arguments. A solver who finds an error should preserve it as a new result.

## Quick verification

From the challenge root run these commands using Python 3.10 or newer. On Windows replace python3 with py -3 if necessary.

~~~sh
python3 test.py
python3 judge.py proposal.json
python3 judge.py equality.json
python3 judge.py --square-demo square.json
~~~

The first input is positive, the second ties and the square is negative but outside the domain. Submit the same four JSON fields as in proposal.json. The output bounds the **difference** of the two unnormalized sums by a numerator interval over the given denominator. The reference comes from the submitted cardinalities. An in-scope negative sign is a candidate refutation. Repeat it independently using a different root enclosure and determinant method before acceptance.

The verifier expands principal Gram determinants by adding permutations one row at a time in the integer ring with z^p=1. It resolves exact equality because the only rational polynomial of degree below p vanishing at a primitive pth root is a multiple of 1+z+…+z^(p−1). Otherwise it doubles precision and encloses each cosine via a Machin bound on π and a Taylor polynomial. Its running time can be exponential in j and polynomial in the numerical value of p. It is meant for finite witnesses. It does not prove universal statements or audit malicious input for resource cost. No numerical library is required.

## What has been established in this investigation

- Section 3 of the paper proves the complement reduction, the two-row case and the full-column-complement case. Translation, reflection, reciprocal dilation and transposition preserve the sums. Reduction to m+n≤p is legitimate for the full claim.
- Theorem 1 gives strict increase of each determinant modulus as a gap opens within a diameter-product constraint. It settles all j when compatible integer lifts have span product ≤p/2. The proof uses a Haar unitary integral and a second moment.
- Theorem 2 proves j=2 for mn/p≤10^−5. L/linear-lemma.md and L/check_constants.py give additional detail. The local argument is inadequate until the sets are forced into small arcs in reciprocal coordinates.
- Theorem 3 proves j=3 for large enough p at any fixed sizes. With the paper's C₃, the sufficient bound is p>6√(C₃/32). R/peer.md discusses refinements. Theorem 4 covers every prime when m=3 and 4≤n≤8. The checkers in R/ run on the Python standard library.
- The general group-ring scan proved the finite ranges in F/small.csv, F/fresh.csv and F/more.csv subject to correctness of the code. Read F/README.md for exact coverage. The random searches and exploratory ratios are numerical observations.
- Section 11 proves conditional consequences for Fourier restrictions on the line and for the entropy of independent fermion occupations. It also gives unconditional continuous results in the two stated regimes. E/renyi.md contains a further conditional entropy argument.

## Ladder of tasks

Each level is assessed on correctness and reproducibility. The ordering is a research judgment. The horizons in the brief identify future readers, not deadlines or a prediction of how long a proof takes.

| Level | Deliverable | Acceptance test |
|---|---|---|
| 0 | Reconstruct the statement without consulting the stored solution notes. | Derive the coefficient identity and explain why comparison at positive t is insufficient. |
| 1 | Reproduce the sign change at 67 and compare all extensions. | Use an implementation independent of the supplied judge and recover 126 positive extensions at each of three orders. |
| 2 | Recover gap monotonicity. | Bound the derivative of the unitary integral uniformly in j, or give a distinct proof with the same domain. |
| 3 | Audit the entire three-row theorem. | Validate all discarded branches without trusting their original program. Alternatively replace the finite check by a proof. |
| 4 | Solve a new infinite family. | Prove order two with mn/p up to 1/10, settle every three-row rectangle, or find a counterexample. Clearly separate any smaller partial range. |
| 5 | Control the first several-term cancellation. | Settle E₄ for four rows and five columns at all primes. Test the auxiliary claim below. |
| 6 | Resolve the rectangular conjecture. | Meet the full standards in BRIEF.md. A certified in-scope reversal suffices. |
| 7 | Diagnose the mechanism. | Derive a stability statement, a classification of extremizers or an independent answer for the continuous analogue. Do not infer all three from a single proof. |

## Specific lemmas to attack

1. **Four by five inverse problem.** For these fixed sizes, does E₄≤E₄(I₄,I₅) force a reciprocal dilation and translations with span product at most p/2 for all sufficiently large primes? This would settle the tail by Theorem 1. Make the cutoff effective. If false, check each exception against the actual statement.
2. **Rigidity in the two-dimensional complement of three rows.** For a normalized three-row matrix, consider the integer points traced out by the two nonzero anchored rows of signed products. Can one force them onto a line or prove a lower bound directly from the triangle counts at all densities? Wrapping around the field invalidates the ordinary area argument without preliminary control.
3. **Two-sided energy.** Show, or refute, that the sum over ordered row pairs of the squared moduli of the Fourier transform of the column indicator at their differences is maximized by intervals. This is precisely j=2. A promising intermediate objective is an inverse statement for distributions close to the interval value at fixed positive mn/p. The deletion argument explains how a bound on every row could lead to such a result.
4. **Continuous track.** Optimize the integral in Section 11 over finite unions of intervals in both variables. A strict reversal with controlled quadrature errors would refute the finite conjecture via fine prime grids. A continuous proof alone leaves the modular problem open.

## Known traps

Individual square determinants fail at 67. The singular-value comparison already fails at 11. Galois order statistics and a sorting argument fail at 13 and 11 respectively. The conjecture is about sums of squared moduli, not the modulus of a sum. The normalization p^−j can be used only on both sides. Nonnegative partial sums justify pruning against the full reference only after accounting for rounding. Orbit duplicates are not independent observations. Complementation needs the full generating polynomial, and applying the conjecture to I−K can require the excluded square case.

A useful future advance would be an inverse theorem for matrices that are close to rank deficient on several overlapping minors. A second would be a way to reason jointly about the modular phases of all Plücker coordinates while retaining exact integer relations. Machine-checked arithmetic could eliminate trust in enumerators. Faster search alone cannot prove a statement with unbounded p.
