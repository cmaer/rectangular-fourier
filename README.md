# Rectangular Fourier restrictions

This repository contains a research paper and a challenge on a conjecture about interval minimization for rectangular Fourier restrictions. The conjecture remains open. The research archive documents special cases, exact computations, and a counterexample to the related square claim.

- [Read the paper](rectangular-fourier.pdf) for the conjecture, partial results, and computational evidence.
- [Try the blind challenge](fourier-challenge/BRIEF.md). Read the brief alone if you want to attempt the problem before seeing the partial results. The [challenge README](fourier-challenge/README.md) explains how to run the judge.
- [Explore the research archive](fourier-research/README.md) for proofs, experiment code, data, and reproduction instructions.

## Quick check

Run these commands from the repository root with Python 3.10 or later. Both scripts use the standard library.

```sh
cd fourier-challenge
python verify_release.py
python test.py
```

The release verifier checks the packaged files and recorded totals. The test suite exercises the challenge judge.
