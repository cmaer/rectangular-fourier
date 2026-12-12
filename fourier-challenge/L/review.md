# Prior art audit and independent technical notes

Research cut-off 11 December 2026. The target moved from a prediction-cost strengthening of Fourier entropy–influence to the smallest square Fourier minor, then to extremal sums of squared minors for a rectangular Fourier submatrix. These notes distinguish papers read at the theorem or section level, abstract-level leads and arguments derived here. This was a targeted web and arXiv search. Omission is possible, particularly for non-indexed notes, other languages, recent preprints and formulations in different disciplines. No claim of priority follows.

## Main finding

I did not locate the specific *rectangular* assertion that all elementary symmetric functions of the squared singular values of a prime DFT submatrix are simultaneously minimized by intervals. The novelty to investigate is the choice of matrix class, the two variable sets and the strict inequality of their cardinalities. The comparison order, the interval optimization motif, the one-progression Vandermonde estimate, the determinantal interpretation and the entropy functional all have precedents.

Search families included quantitative Chebotarev, absolute Fourier minors, minimum Gram determinant, extremal Fourier submatrices, partial DFT singular values and frame potentials, Schur polynomials on roots of unity, WZW modular S matrix, discrete time–band concentration and rearrangement, periodic prolate sequences, elementary symmetric dominance, determinantal hole probabilities and number variance, and free-fermion multiblock entropy. The most probative matches follow.

## Fourier determinants and intervals

1. T. Tao, [An uncertainty principle for cyclic groups of prime order](https://arxiv.org/abs/math/0308286), Math. Res. Lett. 12 (2005), 121–127, Lemma 1.3. Chebotarëv's theorem gives nonvanishing for every square prime-order Fourier minor. It supplies no sharp positive lower bound for the modulus.
2. Matpic, [A prime leaves no room for a comb](https://www.matpic.com/essays/a-prime-leaves-no-room-for-a-comb/), Fig. 6 and last section. An informal numerical precursor, not a reference for a proof. It explicitly studies minima by size for orders 5, 7, 11, mentions the norm bound and asks about decay. I did not see an all-size formula or an AP characterization there.
3. R. Shah and J. Urschel, [On the exponential rate of the condition number of Fourier submatrices and Vandermonde matrices](https://arxiv.org/pdf/2604.15135), arXiv:2604.15135v3, Lemma 2.6, pp. 7–8. The separated-node Vandermonde determinant lower bound at equally spaced nodes includes the square case with one row set an arithmetic progression. The proof already uses concavity of the logarithm of a chord as a function of gaps. Making the gaps part of a circular simplex and using strict concavity gives the equality case. This is a known result in the one-progression setting. For several minors with different subsets of columns the lower bound cannot simply be summed to recover the desired benchmark.
4. A. H. Barnett, [How exponentially ill-conditioned are contiguous submatrices of the Fourier matrix?](https://doi.org/10.1137/20M1336837), abstract. The estimation of the condition number of a contiguous block is different from choosing the worst index sets. A poor smallest singular value need not imply a poor determinant.
5. K. Rietsch, [Quantum cohomology of Grassmannians and total positivity](https://arxiv.org/pdf/math/0112022), Proposition 11.1. Put D(A,B) equal to the unnormalized absolute square minor determinant, with I the interval of the same size. If B is sorted, subtracting the staircase from its descending exponents gives a partition fitting a k by (p−k) rectangle. The alternant formula gives D(A,B)/D(A,I) as the modulus of the corresponding Schur polynomial on the roots indexed by A. The centered shift in Rietsch changes only phase. Her inequality yields
   `D(A,B) D(I,I) ≤ D(A,I) D(I,B)`.
   This is an upper estimate. Taking reciprocals does not give the proposed lower estimate. The square counterexample is compatible with this result. Searches using quantum dimensions, Galois conjugates and Verlinde matrices did not yield the rectangular extremum.

## Prolate concentration, symmetric polynomials and counting

6. D. L. Donoho and P. B. Stark, [Uncertainty principles and signal recovery](https://doi.org/10.1137/0149053), SIAM J. Appl. Math. 49 (1989), §§7.1–7.2, Conjectures 1–2. [Author copy](https://web.stanford.edu/dept/statistics/cgi-bin/donoho/wp-content/uploads/2018/08/UPSR.pdf). In the discrete conjecture they fix one interval, require the product of the two cardinalities to equal the group size, and optimize the largest singular value. For prime order this critical cardinality condition is degenerate. The continuous version is also a one-interval operator norm problem. L. D. Abreu and M. Speckbacher, [Optimal concentration in the Paley–Wiener space](https://arxiv.org/abs/2607.19192), abstract-level lead, reports a continuous result via trigonometric polynomials and a limit. These are distinct from the finite two-set coefficient comparison.
7. Z. Zhu, S. Karnik, M. A. Davenport, J. Romberg and M. B. Wakin, [The eigenvalue distribution of discrete periodic time-frequency limiting operators](https://arxiv.org/pdf/1707.05344), introduction. The periodic prolate operator is the appropriate spectral background for contiguous DFT blocks. Spectral distribution bounds there do not by themselves order arbitrary subsets.
8. I. Klemeš, [Finite Toeplitz matrices and sharp Littlewood conjectures](https://www.mathnet.ru/php/archive.phtml?jrnid=aa&option_lang=eng&paperid=919&wshow=paper), Algebra i Analiz 13 (2001), no. 1, 39–59. [Text](https://www.mathnet.ru/links/106925a96ec05f08946efc3c942c6c86/aa919.pdf), §2, Conjecture 2.4. This is a particularly close conceptual precursor. A comparison of all elementary symmetric functions of Gram eigenvalues can encode minimum sums of squared minors with an interval-like reference. His rows are shifts of coefficient vectors of polynomials and the reference is built from the Dirichlet kernel. They are different from two-sided restrictions of a prime Fourier matrix. In particular the Toeplitz entries are autocorrelations of the coefficients, whereas for an interval row set in our problem the entries sample the Fourier transform of a set indicator.
9. S. Sra, [Logarithmic inequalities under a symmetric polynomial dominance order](https://doi.org/10.1090/proc/14023), Proc. Amer. Math. Soc. 147 (2019). [Preprint](https://arxiv.org/abs/1509.05902), §2, Proposition 2.1 and Theorem 2.3. Distinguish weak elementary symmetric dominance from ordinary majorization. To use a version requiring equal last elementary symmetric functions, append a zero coordinate to each normalized vector. This gives entropy comparison as detailed below.
10. J. B. Hough, M. Krishnapur, Y. Peres and B. Virág, [Determinantal processes and independence](https://arxiv.org/abs/math/0503110), abstract. The number of points observed in a region is distributed as a sum of independent Bernoulli variables whose parameters are eigenvalues of the compressed kernel. This gives interpretation, not the conjectured inequality.
11. J. A. Carrasco, F. Finkel, A. González-López and P. Tempesta, [A duality principle for the multi-block entanglement entropy of free fermion systems](https://doi.org/10.1038/s41598-017-09550-1), Sci. Rep. 7 (2017), 11206, abstract and introduction. Position–momentum symmetry and asymptotics for multiple blocks are established research subjects. The conditional exact inequality for a finite prime cycle two-set problem is a separate question.
12. J. M. Pollard, [A generalisation of the theorem of Cauchy and Davenport](https://doi.org/10.1112/jlms/s2-8.3.460), 1974. A statement and sharpness discussion are available in D. Grynkiewicz, [On extending Pollard's theorem for t-representable sums](https://www.diambri.org/Mathpdfs/pollard--vFIN.pdf), Theorem B. The difference histogram is majorized by that of an interval. This comparison does not order its Fourier transform in the way required in the second-coefficient problem.

## Conditional consequences and independent proofs

Write K = MM*/p for the normalized compression to A of the Fourier projection onto B and K₀ for the interval pair. Let m=|A| < n=|B| < p. If the coefficient comparison holds, then for t≥0

    det(I+tK) ≥ det(I+tK₀).

Since the traces agree, integration of the log difference with weight dt/t² gives

    tr(−K log K) ≥ tr(−K₀ log K₀).

Indeed the integrand is bounded at zero by trace cancellation and integrable at infinity by the logarithmic growth bound. For an eigenvalue x≥0, the integral of [log(1+tx)−x log(1+t)]/t² is −x log x by integration by parts, with 0 log 0=0. Sra's entropy comparison gives the same direction for every Rényi entropy of orders 0 to 2 of the eigenvalues normalized to sum one. This is not a comparison of every Rényi entropy of the many-body state.

When m+n≠p one can also apply the conjecture to B's complement. Transpose if necessary and pad the shorter nonzero spectrum with zeroes. A one-column matrix has a fixed spectrum and needs no conjecture. The complement of an interval is a translated interval, so the same inequality holds for I−K. Adding gives a conditional minimum for the free-fermion von Neumann entropy tr h(K), where h(x)=−x log x−(1−x) log(1−x). The argument deliberately excludes m+n=p, since that step asks for the square case.

For the determinantal process with the Fourier projection kernel, write N for its number of points in A. Its binomial moments E[choose(N,j)] are exactly e_j(K), by expanding inclusion probabilities or the determinant generating function. At j=2 and fixed trace, the conjecture therefore minimizes the number variance. It need not order probabilities of individual counts.

### A sparse two-set result for j=2

This argument was developed during review. Write r(d,e) for the centered representative of de modulo p, d∈A−A, e∈B−B. For the unnormalized sum Q of squared 2-minors put

    D = π² mn (m²−1)(n²−1) / 36.

If p>max{8√D, 8D/(n−2)} then Q is at least the interval value. The hypotheses need no initial progression in either set. Here m≥2 and n>m.

Suppose Q is at most the interval value. Each term is |1−ζ^(de)|² and the interval value is at most mnD/p² by sin x≤x and the identity for the sum of squared pair distances, m²(m²−1)/12. Fix d=a−a′, e=b−b′. For anchors x∈A,y∈B, the identity

    de=(a−x)(b−y)−(a′−x)(b−y)−(a−x)(b′−y)+(a′−x)(b′−y)

bounds the chord for de by the sum of four chords. Square by Cauchy–Schwarz and sum over anchors. Each of the four squared terms sums to at most Q, giving mn |1−ζ^(de)|²≤16Q. Since the chord is at least 4|r|/p, all |r|≤√D.

Fix origins in A and B. The matrix R of centered products relative to the origins has rank one modulo p. If its real rank were at least two, two independent rows would exhibit n distinct noncollinear points in the square [−√D,√D]², with one point the origin. Distinctness follows from a nonzero row modulo p. Triangulate the convex hull using all n points, subdividing collinear edges when necessary. There are at least n−2 nondegenerate triangles. Each has doubled area an integer divisible by p, by reducing differences modulo p. Thus 4D≥(n−2)p/2, a contradiction.

The integer matrix R of rank one factors as u vᵀ over the integers by extracting a primitive generator for the column lattice's rational line. Distinct coordinates in each factor follow by reduction modulo p. All mixed differences of R have absolute value at most 4√D<p/2. Sorted integer factors have gaps at least one. Chord monotonicity below the half-circle now gives the result term by term. Equality forces consecutive integers in each factor, hence reciprocal progressions up to translation. To see reciprocity, fix nonzero coordinates of the two factors and compare R modulo p with the original outer product.

### Failure of a sorting shortcut

For each nonzero d modulo sign let W_B(d)=|Σ_{b∈B}ζ^(db)|². Sorting these energies would lose their alignment with the multiplicities of differences from A. Worse, the sorted vector itself need not be majorized by the interval's sorted vector. At p=11, B={0,1,4,5}, the three largest energies on d=1,…,5 exceed their interval counterparts in sum by approximately 0.152045. The small floating search in `exploratory.py` and its output `exploratory.txt` test this false auxiliary claim only. It is separate from any validation of the main prediction.

## Earlier Fourier entropy–influence search

For sign f on a binary cube, let a tree identify a frequency drawn from its squared Walsh spectrum. The proposed cost was the expected number of wrong conditional majority predictions for the next queried parity, minimized over adaptive parity trees or over fixed ordered linear bases. Asking for entropy at most a universal multiple of either cost implies ordinary Fourier entropy–influence by the fixed coordinate strategy that predicts absence. The converse was not established. The screening below is limited because the investigation switched to Fourier minors.

- M. J. González, P. MacManus and M. C. Pereyra, [Further evidence towards the Fourier Entropy-Influence conjecture](https://arxiv.org/abs/2606.00246), abstract. Their binary stopping tree restricts inputs of a Boolean function. Those restrictions do not in general condition its spectral sample to lie in one side of a parity split.
- [Four equivalent forms of the Fourier entropy-influence conjecture](https://aixiv.online/abs/2611.01208) and [The one-coordinate step in the Fourier entropy-influence conjecture](https://aixiv.online/abs/2611.01079) are leads from an AI-assisted archive, unverified in this audit. Predicting one element with logarithmic loss and erasing one coordinate given the rest differ from sequential conditional classification mistakes. The archive's [general index](https://aixiv.online/problems/fourier-entropy-influence-conjecture) flagged a claimed resolution tied to a percolation-specific statement. This does not demonstrate an unrestricted solution.

No conclusion on priority, truth, or current general FEI status is intended.

## Subsequent checks

The later note [sparse-lemma.md](sparse-lemma.md) improves the sparse second-coefficient threshold using higher-rank divisibility and volumes. Its last section also uses column deletion. The larger proof does not require the weaker planar argument.

For the restricted-diameter proof, the exact oscillatory integral is available in J.-B. Zuber, [Horn's problem and Harish-Chandra's integrals. Probability density functions](https://www.numdam.org/item/10.4171/aihpd/56.pdf), Ann. Inst. H. Poincaré D 5 (2018), 309–338, equations (11) and (12). M. S. Floater, [Bounds on the determinant of an exponential matrix](https://arxiv.org/pdf/2603.19900), version 3, pp. 1–3, discusses the use of Harish-Chandra integrals for determinant bounds, including the work of Bos and de Marchi. The entries there have real exponents. The inequalities for real exponentials do not extend to the oscillatory modulus by analytic continuation. Targeted searches for HCIZ, Fourier kernel determinant, imaginary arguments, clustered nodes and monotonicity under gap enlargement did not locate the same restricted-diameter result. This remains a limited priority search.

A separate deletion and inverse sumset argument in [linear-lemma.md](linear-lemma.md) supersedes the asymptotic size requirement in the volume proof. It includes the equal-size case for the second coefficient only. The last section improves the sufficient hypothesis to p≥100,000 mn by averaging over a longer interval.

The constants invoked in the sparse and linear arguments can be audited by running `python check_constants.py` and comparing the output with `check_constants.txt`. Only the numerical inequalities are checked. The optional `linear.tex` section gives the 100,000 threshold directly and can be included in a LaTeX article with amsmath and amssymb. The analytic gap inequality and the linear theorem are distinct. The former requires small diameters and no modular wrap, whereas the latter starts with small cardinalities and obtains small diameters under a putative extremal comparison.
