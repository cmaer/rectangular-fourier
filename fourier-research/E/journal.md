# E. Experimental record and verification

Entries give the order within each research thread. The side questions were explored while the main validation was running. The discovery file, local prediction and its hash are retained separately. All computations used one numerical thread.

## E5, first generation

I started by testing a line joining a dictator and a two-variable parity, after rejecting the full Fourier-weighted sum by majority. The first line used w₁ regardless of the least occupied degree. The columns of discovery.txt are n, correlation, largest residual ratio after subtracting w₁P(r) and dividing by (1−w₁)P(r²), the winner's w₁, its positive input indices, violation count above 10^−12 bits, and numerical nondictator tie count. The peculiar switch ties prompted the pointwise parity split. This suggested extending by the least occupied degree and predicting the equality class before the holdout. The exploratory ratios are subject to ordinary binary64 errors. The interesting evidence is the tie structure, since the maximum is attained by construction.

## E5, second generation

The file frozen.md and its SHA-256 digest predate the execution of finite.py. The local digest provides an integrity check, not outside authentication. The frozen claim includes equality. The holdout grid was fixed. Adaptive search mechanisms were specified in general terms and then implemented, so search results are exploratory evidence beyond the fixed grid.

### Exhaustive grid check

There are 601,080,390 balanced sign tables on five inputs. Partition each into two four-cubes. Negate the output if needed to make the first half have at most eight positive inputs. Transform the first half by input flips and permutations in the first four coordinates and retain one pattern per orbit. Those transformations also act on the second half, which still runs over every compatible subset. This is a cover, with duplicates allowed. The code checks 2,149,793 representatives, each at six correlations. Of those, 190 have support in adjacent levels and are exact equalities by proof. The count is the sum of entries with maximum level at most minimum plus one in finite.json.

For each y, cⱼ counts positive x at distance j. These six counts are packed in mixed radix with radices binom(5,j)+1. If r=a/b then

    z(y) = Σⱼ [2cⱼ−binom(5,j)] (b+a)^(5−j)(b−a)^j / (2b)^5.

The lookup table maps each valid code to P(z) rounded at scale 10¹⁴. Each needed P(A/B) uses only integer inputs of magnitude at most 2³⁵ and logarithms in Python's 60-digit Decimal context. The identity used is

    P(A/B) = Σ_{x=B±A, x>0} x [ln x − ln B] / (2B ln 2).

The logarithms are correctly rounded in that arithmetic. Their magnitudes are below 26, with absolute errors below 10^−57. After subtraction, multiplication by at most 2³⁶, addition and division by at least 1, an intentionally loose absolute error bound before scaling is 10^−42. Rounding the scaled result therefore costs less than one integer unit. All subsequent accumulations are signed 64-bit integers. The gap denominator is 32·1024·10¹⁴=3,276,800,000,000,000,000, within range. Both terms are between zero and this denominator. The displayed numerator has absolute error below 65,536 units, or 2×10^−14 bits. There is no lookup needed at degree six because d=5 forces w=1.

No strict case fell within the uncertainty interval. The minimum strict gap for each d and r, plus one attaining sign table, is in finite.json. The independent script direct.py re-evaluates these 18 witnesses by explicit coordinate channel products and 80-digit mpmath logarithms. It does not rely on the compressed distance tables or Hadamard matrices. The smallest audited gap, at d=3 and r=1/16, was approximately 4.1823698674×10^−11 bits. This audit is independent at the witness level. It does not independently enumerate the cover. The fixed grid cannot certify other correlations.

### Additional adaptive search

Seed 771274. For each pair (m,n)=(4,8),(5,10),(6,12),(5,24),(6,48),(7,14), make 512 balanced m-bit tables and surjective maps from n input bits to m bits over F₂. Each map starts with identity columns, ensuring uniform projected inputs. Every character pulls back to a character of weight equal to the number of columns on which the corresponding inner product is one. Consequently the posterior mean and all Fourier data can be computed on only 2^m points. Test the initial states and 120 rounds, proposing a positive/negative exchange or a change to one free column. Retain improvements to the minimum R over seven correlations, 0.50, 0.70, 0.85, 0.92, 0.97, 0.99 and 0.997.

Of 2,601,984 function-correlation evaluations including repetitions, 13,258 were adjacent-level equalities and 58,353 further evaluations had half the quadratic deficit at most 10^−9 and were excluded from the floating-point search. All 2,530,373 remaining evaluations were strictly positive. The smallest observed R was about 0.653007 for (m,n)=(4,8) with d=1. Each reported winner was rechecked at 75-digit precision using the small-domain transform. Selection is adaptive, the tested family is low-rank, and the excluded cases are a real coverage gap. There is no frequency-of-failure estimate here.

## Other generations

The parallel triage scan suggested two misleading regularities. The monotone reveal rule held through five bits but a mixed-certificate family refuted it at 27 bits. The third entropy difference of tree indicators survived six vertices and yielded a proof. Its fourth-order extension failed on the five-vertex wheel. Independent exact products of rational probabilities fixed the sign of the wheel example. The cut-rank polynomial failed already on the five-cycle. The linear trace problem reduced directly to linear algebra.

## Reproduction

Run in this directory with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, NetworkX 3.7 and mpmath 1.3.0 as originally used. Do not set PYTHONOPTIMIZE. Assertions are part of the checks. The output may differ slightly in floating-point last digits or in ordering of tied examples across platforms. Shell commands below intentionally replace generated outputs, so work in a copy.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c freeze.sha256
python explore.py > discovery.txt
python finite.py > finite.json
python direct.py > direct.txt
python attack.py > attack.json
python triage.py > triage.txt
python higher.py > higher.txt
```

The programs use no network access. The slow enumeration is the finite grid. The scripts are research checks, with no formal verification of the runtime or numerical libraries.
