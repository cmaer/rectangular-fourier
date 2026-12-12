# Reproduce the interval comparison

Run from this directory in a fresh copy. Python 3.12, NumPy 2.3.5 and mpmath 1.3.0 were used, with GCC 14.2 on Linux. The exact search needs only the Python standard library and a C++17 compiler with signed 128-bit integers. WSL or an equivalent GCC installation works for the compiled steps. Leave assertions enabled. All certified outputs are deterministic. Numerical last digits and tie choices may vary. The code uses the adjacent S directory for root enclosures.

## Short validation

~~~sh
sha256sum -c freeze.sha256
python3 extensions.py > extensions.new
cmp extensions.csv extensions.new
g++ -std=c++17 -O3 -ftrapv cert.cpp -o cert
python3 inputs.py fresh | ./cert > fresh.new
cmp fresh.csv fresh.new
cd ../R
python3 check34.py > new34.csv
cmp check34.csv new34.csv
python3 check3n.py > new3n.csv
cmp check3n.csv new3n.csv
~~~

In a different C++ runtime, compare the integral fields if decimal formatting differs. For the negative control in the square problem, run the challenge verifier or use S/witness.py. For the order-two bound and its constants see L/linear-lemma.md and L/check_constants.py. The direct three-row proofs and branch pruning are in R/peer.md. The two direct enumerators share their arctangent formulas and do not use the general C++ determinant program.

## Full main study

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 inputs.py 5 7 11 13 17 19 | ./cert > small.new
python3 inputs.py more | ./cert > more.new
cmp small.csv small.new
cmp more.csv more.new
python3 stress.py > stress.new
python3 audit.py
~~~

The checked-integer build can take many minutes. The runs are single-threaded. An ordinary optimized build without -ftrapv is substantially faster. Do not use this fixed-width code beyond the supplied suites without rechecking bounds. For k≤m the coefficient of degree k in the determinant has group-ring one-norm at most binom(m,k) k! n^k. Use binom(m−1,k) k! n^k for each adjugate entry. The matrix product and trace need a further factor at most m²n on the previous adjugate entry bound. The signed comparison uses at most twice the determinant bound times 2^56. In the supplied ranges, m≤9, n≤17 when p≤19, m≤5 and n≤7 otherwise, with the tighter actual sizes in the CSV files. These bounds suffice on the actual tuples. The integer test handles the signs. It is not a general-purpose determinant evaluator for unbounded primes.

## Outputs

- small.csv enumerates all m<n with m+n≤p at primes through 19. A complement identity handles larger totals.
- fresh.csv is the fixed holdout from freeze.md. more.csv adds a post-lock suite. Its full job list is in inputs.py. The additional 4 by 5 runs between primes 41 and 67 are especially relevant to the square failure.
- In those tables, j is the order. The two orbit counts multiplied by floor(p/2) give comparisons in a row. These include stabilizer duplicates. Count representative pairs by summing only j=2. Identities counts exact agreement in the cyclic polynomial ring. Unresolved counts nonzero coefficient differences without a separated sign enclosure. Negative counts certified reversals. All final rows have one identity and zero unresolved or negative comparisons.
- Each row ends with the smallest nonidentity ratio estimated using rounded roots, the row and column representatives as lists, and a dilation h. Multiply the column list by h modulo p. In the most ill-conditioned cases the last several digits of the estimated ratio may be wrong. audit.py checks the selected witnesses with a separate 90-digit SVD, and uses direct integer Leibniz enclosures for j≤4 and m≤5. It reports discrepancies above 10^−9 relative error. It does not certify which runner-up is closest if two estimates are extremely close.
- extensions.csv contains rigorous lower and upper bounds for each sum in units of 2^−112. The fixed side A means a column was added, B means a row was added. The ratio is an estimate.
- stress.jsonl gives the seed-dependent exploration for 64 configurations. For each it includes the number of tested and skipped pairs, flags for negative log ratios below −10^−8, minimum log ratios by order and one 90-digit reevaluation printed to 28 significant digits. It does not retain every intermediate candidate. The seed and deterministic proposals are in stress.py. No claims about sampling probabilities follow.

## Discovery and excluded pilot data

~~~sh
python3 orbit.py
python3 rect.py
python3 side.py
~~~

The pilot in rect.py uses SVD, a different orbit scheme and all sizes admitted by its explicit runtime cap. Output in rect.txt can be slow to regenerate because the cyclic representatives are rebuilt. The rows give p,m,n, tested pairs, ratios by order excluding the reference and exceptional witnesses. Labels can wrap. orbit.py includes a 150-type cap for the Galois question. side.py checks its negative result and the two other pilots. These exploratory outputs were not counted as fresh evidence. The study used no external data.
