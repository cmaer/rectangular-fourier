# Interval minimization for rectangular Fourier restrictions

Research release 1, 11 December 2026. The conjecture remains open in this investigation. The enclosed proofs, code and literature screen have not been independently refereed.

## Reading guide

- [Research paper](paper/rectangular-fourier.pdf) presents the precise claim, counterexample to the square version, special-case proofs, computational methods, consequences and references.
- [Research journal](JOURNAL.md) indexes 25 questions, four research generations and the five finalists. [Scores](scores.csv) are subjective judgments using the requested weights.
- [Arithmetic](A/ledger.md), [information](E/ledger.md), [Fourier analysis and dynamics](F/ledger.md), [spectra](S/ledger.md) and [topology](T/ledger.md) contain the complete candidate records. Each has its own local reproduction notes. The data in different directories include overlapping controls.
- [Literature audit](L/review.md) identifies the closest antecedents and the limits of the priority search. [Hostile review](R/peer.md) derives additional results on local gaps and lifting. [Counterexample attacks](R/attack.md) records failures and special cases in three programs.
- [Blind challenge](challenge/BRIEF.md) gives the target. For the packaged research copy, run the judge from challenge/ and access the evidence one directory above it. The standalone challenge ZIP places the judge and the evidence at the same level.

## Main evidence

Start with [the exact test instructions](F/README.md). For an offline quick check use Python 3.10 or later with its standard library. Run from the extracted root. On Windows with the Python launcher use py -3 in place of python3.

~~~sh
python3 verify_release.py
cd challenge
python3 test.py
python3 judge.py --square-demo square.json
python3 judge.py proposal.json
~~~

The first command checks the manifest, prediction locks, numerical bounds on integer storage and the totals of all three suites. It does not redo the enumeration. The independent three-row finite proof is in R/check34.py and R/check3n.py. The latter uses the former's arctangent enclosures. The main scan is F/cert.cpp with F/inputs.py and S/roots.py. No archived executable is required. Both a regular optimized build and one with -ftrapv produced identical result tables on all three suites. S/verify.py rechecks the old square witnesses. L/check_constants.py checks rational inequalities, not the surrounding mathematics. No online dependency is needed during a run.

## Additional results to examine

- [Complementary flag complexes](T/proof.md) gives a proof that the maximum product of the two total reduced Betti numbers has order n·4^(n/5). The sharp constant remains unsettled. [Topology journal](T/journal.md) contains the counterexamples, coverage and commands.
- [Information journal](E/journal.md) documents the five-variable grid and higher-dimensional attacks. [Entropy supplement](E/renyi.md) proves a conditional implication for fermionic Rényi entropies. [Rayleigh measures](E/ledger.md) include a positive result on conditional dependence and a negative higher-order example.
- [Registration stability](A/ledger.md) includes the rejection of a stronger exponent and a cyclic replication identity. [Spectral verification](S/README.md) includes exact necklace enumeration for a separate minimax problem.
- The entropy and topology calculations are independent of the flagship claim. Treat all collateral results as research drafts to be checked.

## Environment and paper source

Python 3.12.16, GCC 14.2, Linux x86-64. Optional numerical dependencies are pinned in requirements.txt for the complete archive. A clean installation may use an isolated virtual environment and python3 -m pip install -r requirements.txt. The C++ steps need a compiler supporting signed 128-bit integers, for example GCC on Linux or WSL. Python and C++ assertions must be enabled. Floating-point pilots may differ in last digits across BLAS versions. Use a fresh copy for commands that overwrite saved output.

In paper/ run python3 figure.py to regenerate the chart, then pdflatex intervals.tex twice with a standard TeX Live installation. The figure PDF is prebuilt so the plotting step is optional. Typesetting, metadata and dates may change without changing the mathematics. All source code for the reported experiments is supplied. The external literature is referenced rather than redistributed.
