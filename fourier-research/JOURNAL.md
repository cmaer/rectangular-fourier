# Research journal and selection record

11 December 2026, Chicago time · AI-generated unrefereed work

## Executive finding

The proposed extremum is simultaneous across all orders of a rectangular Fourier restriction. The negative control is particularly instructive. Four carefully placed columns can create a determinant far below the value obtained by clustering. Every possible extra column at the same prime lifts the sum above the rectangular benchmark. This is one observed mechanism, not a proof of a universal threshold. The reason to keep studying it is the combination of a finite falsifier, a continuous consequence, and the possibility of a common extremal law for many-particle statistics.

## How to read this archive

Read the paper first for the actual mathematical argument. Each of A, E, F, S and T has a ledger.md with five entries giving the origin, formulation, consequences, relation to prior work, failure tests and status. L holds the prior-art and proof supplements. R contains hostile checks, partial proofs and a second enumeration. The work was distributed among the lead investigator and six parallel agents. Their roles were discovery in four subjects, directed prior-art review, and hostile mathematical review. Each discovery effort also ran computations and attempted proofs. The reviewers shared findings. Independent implementations within this process are useful cross-checks, not outside peer review.

The entries below reconstruct the order of the research from files and reported findings. The numbered generations group related decisions. Searches and tests overlapped. This is not a claim that all 25 questions were frozen at once, that the five finalists were chosen before seeing data, or that the human-readable files constitute independent timestamps. Only individual predictions and the test ranges in their local lock files were fixed ahead of their designated validation. Code and commentary were completed during and after the tests. There was no external registration.

## Generation 1 · Exploratory questions

The initial shared question was what remains observable after one loses a degree of freedom, a measurement or a witness to structure. The agents did not share a required formula. Each entry below points to its full case in the relevant ledger.

| ID | Question | Disposition |
|---|---|---|
| A1 | Is integer triple-correlation error uniformly quadratic in registration mismatch? | Survives, sparse and Sidon cases proved |
| A2 | Does the sum/difference energy ordering interpolate between exponents two and three? | Refuted by thinning a weighted periodic model |
| A3 | Must Thue–Morse parity escape a progression by the next sampling scale? | Refuted by carries at arbitrarily large scales |
| A4 | Which residue patterns give constant diffraction? | Known Paley case |
| A5 | Is the next visible-point count a perimeter correction? | Prime and power-of-two shell obstruction |
| E1 | Does the conditional rate of deciding a monotone function increase? | Refuted on 27 bits |
| E2 | Can a revealed tree edge only strengthen dependence? | Proved for Rayleigh measures, higher-order variant false |
| E3 | Can linear time evolution recover fresh bits after losing them? | Reduced to linear algebra |
| E4 | Do random cuts give a real-rooted rank polynomial? | Refuted on the five-cycle |
| E5 | Do adjacent Fourier levels bound information after noise? | Survives, equality mechanism and partial bounds |
| F1 | Can adaptive parity questions predict a Boolean spectrum too cheaply? | Open here, no one-shot falsifier for the unspecified constant |
| F2 | Are products of the smallest Galois conjugates extremal at intervals? | Refuted at 13 |
| F3 | Does a finite seed have bounded average effect on log size in Pascal evolution? | Proved by splitting at a zero bit |
| F4 | Do real triple measurements recover rays up to conjugation? | Refuted by disjoint phases on four labels |
| F5 | Is every sum of squared minors of a rectangular Fourier block minimized at intervals? | Selected after the failure of S1 |
| S1 | Is a single square Fourier determinant minimized at intervals? | Certified reversal at 67 |
| S2 | Is the entropy growth dimension of a lattice walk bounded by its continuum value? | Refuted by a finite rational bound |
| S3 | Is a graph with irreducible characteristic polynomial determined by local heat data? | Known spectral reconstruction case |
| S4 | Is the first local magnetic response given by a shortest walk to nontrivial flux? | Solved by the positive walk expansion |
| S5 | Can a half-set have lower peak Fourier magnitude than the squares? | Survives, equality characterized |
| T1 | Do disjoint cliques maximize the product of complementary homology dimensions? | Exact finite claim refuted, asymptotic version retained as T1b |
| T2 | Are all convex moments of percolated independence homology optimized by disjoint cliques? | Proved by adjacent cloning |
| T3 | Does Dowker duality survive a two-witness constraint unchanged? | Refuted on a 5 by 5 incidence matrix |
| T4 | Does fault-tolerant diameter matching force a regular odd polygon? | Graph rigid, realization flexible |
| T5 | Is the probability of three commuting draws at most the two-draw probability squared? | Dihedral counterexamples |

Examples of working constructions include the lower separation envelope A1, random-reveal profile E1, parity-tree mistake cost F1, ordered conjugate products F2, magnetic response order S4 and normalized overlap functional T1. They answer different measurement questions. Their introduction here carries no claim to being the first definitions in print. In particular the standard symmetric functions behind F5 predate this project.

Three-field connections include diffraction, inverse problems and additive combinatorics in A1, Boolean analysis, information and probability in E5, computational learning, coding and harmonic analysis in F1, spectral theory, number theory and statistical mechanics in F5, design theory, frame theory and quantum evolution in S5, and combinatorics, homology and statistical mechanics in T1. Numerical leads included the quadratic lower envelope in A1, equality on selectors in E5, seed discrepancies in F3, rectangular minima in F5, the Paley comparison in S5 and the early false exact law in T1. Some computations were developed simultaneously with the mathematical models. The ledgers distinguish the pilots from the tests.

## Generation 2 · Failures with useful structure

The computational search was deliberately expanded after seemingly favorable results. T1 passed the seven-vertex atlas, then failed on a crown graph at eight vertices. The replacement n/4 bound failed at ten. The arithmetic team independently found violations with weighted graph substitutions. The proof effort moved to the exponential rate, obtaining the correct order including the linear factor. See T/proof.md and A/attackT.py. The finite failures are negative evidence against a naïve extrapolation.

The pilot arithmetic inequality with extra size dependence failed under reflection. A1 survived a cubic-energy reformulation. A filtration of finite sets gives bounded deck error at fixed mismatch. Repeated copies of classical cyclic twins show why one cannot expect a superquadratic exponent. The entropy effort discarded a full Fourier average after majority on three bits and followed the unexpected equalities of the adjacent-level interpolation. A parity split explains them, but the necessary induction through general noise is unresolved. R/attack.md tests both this and an adaptive prediction proposal.

S1 passed the designated ranges. The wider fixed-point scan of fourth-order minors was chosen because suspicious close competitors occurred away from intervals. Prime 67 destroyed the all-prime square statement. Its unconstrained singular-value analogue had already failed at 11. F2 failed even with one interval, so the norm argument did not repair S1. The projection from an entire matrix to a single determinant had thrown away the redundancy of the data.

## Generation 3 · Five finalists and frozen predictions

| ID | Lock files | Validation and challenge | Proof pressure |
|---|---|---|---|
| A1 | A/freeze.md | 19,958,242 fresh pairs and 8,361,600 reflection orbits, with 259,826 directly checked pairs | Cubic energy, repeated cyclic twins, thin and thick sets |
| E5 | E/frozen.md | 2,149,793 representatives covering the balanced five-bit functions at six correlations, plus a separate adaptive study | Adjacent-level rigidity, low correlation, majority, resilient pullbacks |
| F5 | F/freeze.md | Five held-out triples, every extension of the 67 witness, then more prime orders and structured tests | Geometric compression, low-density inverse theorem, modular lifting, complementary spectra |
| S5 | S/prediction2.md | Fresh exhaustive translation classes at primes 29 and 37, then coset unions | Squared spectral deviations, Galois equality, false relaxation and negative cubic trace |
| T1b | T/second.md and T/third.md | Finite surrogate refuted, cographs through 90, fixed-hub models and stochastic searches | Overlap recursion, star penalties, sharp fixed-hub limit |

All five received multiple proof or disproof attempts. T1b is explicitly a limit claim. No finite pass alone validates it. A one-parameter family exceeding the target limit by a fixed positive margin would be decisive. Two earlier locks, S/prediction.md and T/prediction.md, retain the failed predictions. Each hash file is in the same directory as its statement. Exploratory, fixed and follow-up runs may overlap in mathematical content. Do not add test counts from different implementations as independent examples.

## Generation 4 · Review of F5

The strongest formulation kept strict rectangularity and asked for all orders at once. The second reviewer separated the role of a circular gap from that of sample size. A one-sided progression result survives even in some nonlocal regimes. The lead proof used the Harish-Chandra–Itzykson–Zuber identity to establish monotonicity for constrained spans. Two reviews checked centering, variance and the derivative constant. A proposed sorting inequality failed at 11. The first lifting proof used large primes relative to a power of mn. The inverse-sumset argument then obtained a threshold linear in mn at order two. The successive arguments are preserved in L/sparse-lemma.md, L/linear-lemma.md and R/peer.md.

At order three a two-term pivot controls signed residues. A further comparison of real parts controls integer cofactors. Combining this with triangle counting and the independent enumeration in R proves all rectangles of height three and width four through eight. The general proof still lacks a way to control several interfering minors at once. In particular a small order-four sum alone has not been shown to imply the hypotheses of the lower-order results. Increasing the range of an exhaustive search would provide more evidence, without addressing this obstruction.

A bookkeeping guard first rejected a planned five-row job at prime 23 because its compiled size check was narrower than the requested suite. The guard was expanded after checking the integer bounds and the suite was rerun. A separate witness audit revealed sensitivity of the printed ratios to cancellation. The code preserves the original estimates, reports affected rows in F/audit.txt, and uses integer error bounds to decide signs. The comparison report contains 493 order-specific rows over 181 distinct size triples. No statistical inference is made. Host/compiler, high-precision library and program errors remain possible. No formal proof assistant was used. Full all-prime enumeration, experimental physical tests and exhaustive novelty verification were not attempted.

## Selection

Scores are judgments on a 0–10 scale. The weighted total is the sum of score times percentage weight divided by 10, out of 100. O is originality, D depth, C potential consequences, E elegance, B breadth across fields, X computation, R resistance to disproof, P future potential and F falsifiability.

| Candidate | O 15 | D 15 | C 15 | E 10 | B 10 | X 10 | R 10 | P 10 | F 5 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| F5 | 7 | 8 | 8 | 9 | 9 | 9 | 8 | 9 | 10 | **83.5** |
| E5 | 6 | 8 | 8 | 8 | 9 | 8 | 7 | 9 | 10 | 79.0 |
| S5 | 6 | 7 | 6 | 9 | 8 | 9 | 7 | 8 | 10 | 74.5 |
| A1 | 6 | 7 | 6 | 9 | 8 | 8 | 7 | 8 | 10 | 73.5 |
| T1b | 6 | 8 | 6 | 8 | 8 | 5 | 5 | 8 | 4 | 66.0 |

The credibility standard was a precise target, identifiable failure mechanism, an actual partial theorem, separate validation and a substantive mathematical consequence beyond its definition. F5 met it. It has two independent routes into the mathematics, a nearby false strengthening, and a nontrivial continuous implication. Its advantage over E5 is modest. E5 has recent close antecedents and more risk that stronger results in that literature already imply it. S5 has very large exact tests on a small number of primes. A1 has compelling bounds but its test ranges cover small mismatches. T1b has an attractive proof of the right order and the least direct validation of its exact claim. The score gaps are too small to establish a unique objective winner. The matrix is supplied as scores.csv for reweighting.

The study found a question beyond this investigation's ability to resolve. The genuine obstacle identified here is cancellation outside the region in which gaps can be shrunk monotonically. No evidence establishes that a solution requires a new branch of mathematics or that this is a problem of historic stature. A future disproof or a discovery that an existing theorem implies the conjecture would be valuable and should supersede the present assessment.
