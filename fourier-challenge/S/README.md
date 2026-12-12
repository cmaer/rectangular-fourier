# Reproducing lane S

The research record is in [ledger.md](ledger.md). Use a Bash shell in this directory. Tested with Python 3.12.16, NumPy 2.3.5, mpmath 1.3.0 and GCC 14.2.0 on Linux. C++ requires signed 128-bit integer support. Keep Python assertions and C++ assertions enabled. Comparisons in the integer checks are deterministic. BLAS-dependent ratios, rounding and which representative wins a numerical tie can vary.

## Quick checks

```bash
sha256sum -c prediction.sha256
sha256sum -c prediction2.sha256
export OPENBLAS_NUM_THREADS=1
python3 witness.py
python3 exactside.py
g++ -O3 -std=c++17 orbit.cpp -o orbit_check
python3 orbit_input.py 5 13 17 29 | ./orbit_check
```

Compare to `witness.txt`, `exactside.txt` and the first four rows of `orbit.txt`. The independent enclosures for the 67 counterexample are integer bounds. The accompanying singular-value estimates use mpmath. For a short check without external Python packages run `python3 exactside.py` or the C++ steps.

## Full reproduction

These commands print the outputs without overwriting saved records. The large screens can take minutes. In the same environment run each command separately.

```bash
export OPENBLAS_NUM_THREADS=1
python3 explore.py
python3 holdout.py
python3 holdout.py 29:5 31:5 37:5 41:5 29:6 31:6 23:7 23:8 23:9
g++ -O3 -std=c++17 fast.cpp -o square_check
python3 roots.py 11 199 | ./square_check
python3 side.py
python3 orbit_input.py 5 13 17 29 37 | ./orbit_check
python3 relax.py
python3 cosets.py
```

| File | Contents |
|---|---|
| `explore.txt` | Prime, size, smallest determinant ratio away from one and witness, then analogous smallest singular-value ratio and witness. Numerical ratios within absolute $10^{-8}$ of 1 are omitted in exploration only. |
| `holdout.jsonl`, `extra.jsonl` | One JSON object per prime and size. The script removes only the interval pair to calculate `second`, the best ratio among competitors even if below 1. All ratios below 1.00001 including the reference pair are recorded in `near`. |
| `fast.txt` | Prime, row and column representative counts, best competing ratio, four row indices, four column indices, sufficient certificate flag. A zero flag warrants a tighter calculation. At 67 the reversal is independently certified by `witness.py`. For primes 151 through 199 only screen results are reported. |
| `side.txt` | Exploratory dimension values with 199 terms, partial four-term bounds, and worst normalized overlap **squared** for residues versus a brute-force minimum. |
| `orbit.txt` | Translation-class counts, combinatorial control total, exact ties and unresolved cases. |
| `relax.txt` | Relaxed sign-vector minima and positions with positive sign up to reflection. This search imposes no realizability as a difference vector. |
| `cosets.txt` | Prime, subgroup index, tested tuples, ties, smallest non-tie ratio (or dash if absent), unresolved list. |

## How the checks work

**Fixed-point roots.** The file `roots.py` bounds $\pi$ by 26 alternating terms of each arctangent in Machin's formula and its first omitted term. It checks the rational approximation error is below $2^{-90}$. Reduce the argument to the central arc, then use the degree-47 Taylor polynomial of $\exp(ix)$ in exact rational arithmetic. Its real-variable remainder in complex modulus is bounded by $4^{48}/48!<2^{-100}$. Rounding after multiplying by $2^{56}$ gives error strictly less than one unit per coordinate. The witness expands the determinant as an integer sum of roots. For $k$ rows, increasing or decreasing the rounded norm by $2k!$ covers this uncertainty, and flooring the integer square root requires one extra unit in the upper endpoint.

**Square orbits.** A lexicographically first affine image of a set contains 0 and 1. The first set can be normalized to such an image because the second set admits the inverse dilation. Translation and reflection of the latter then preserve magnitude independently. Exhausting these representatives may retain redundant cases from stabilizers, but cannot miss any pair. The triple-product expansion in `fast.cpp` first removes the common row and column indexed by 0. In each determinant component there are 24 signed terms. Its rounded magnitude per component is at most $24\cdot2^{56}$ with error below 24. The final certificate compares the squared-modulus gap against the sum of both rounding bounds for both components. Stored values fit the declared integer types on the specified ranges.

**Half-set orbits.** Positive cyclic gaps of sum $p$ and length $k$ encode a set up to translation and cyclic rotation. No shorter period can repeat because $p$ is prime. In `orbit.cpp`, the recursion carries the length $d$ of the current primitive prefix. A lexicographically least rotation must follow the periodic prefix or extend it with a larger gap at the first mismatch. A smaller gap would lose to the rotation starting $d$ positions later. The generator uses the classical necklace recursion, resetting $d$ upon a strict increase. It enforces enough remaining total for every later gap to be at least the first. As a check, the exact number of leaves is $\binom pk/p$. At a leaf, Fourier frequencies through $k$ suffice by conjugation. A sum of $k$ rounded roots has Euclidean error below $2k$ units, so any rounded norm exceeding $\lfloor 2^{56}(1+\sqrt p)/2\rfloor+2k+1$ certifies strict excess. The integer implementation compares squares. Every non-rejected set is checked for exact equality of its integer autocorrelation with that of the squares or nonsquares. Any remaining case would print its indices and require follow-up.

**Independent cross-check.** For the small primes the exploratory orbit code uses lexicographically minimal affine sets, direct complex exponentials and NumPy, independent of necklace code and rational rounding. For the 67 witness the direct signed expansion uses all permutations, independently of the optimized expansion, with a separate arbitrary-precision matrix determinant as a second numerical control. The two integer programs share `roots.py`. Bugs there would be common-mode. The rational bounds and short code are supplied to facilitate an independent implementation.

**Output audit.** Run `python3 -B verify.py` and compare with `verify.txt`. It recomputes both freeze hashes, cross-checks every rounded root from primes 5 through 199 against 55-digit trigonometry, independently encloses each stored four-by-four minimizing witness and sums the recorded counts. It does not re-run the full search.
