# S · Spectra, information and interference

Five independent questions are listed by subject. For actual test order see the journal below. A proposed object is an operational definition made for this search. None is claimed to be the first use in the literature.

## S1 · How small can a Fourier minor be? Refuted

**Idea and statement.** If we pick nearly identical signals and sample them at neighboring times we should lose the most volume. Let $p$ be prime, $z=e^{2\pi i/p}$, $I_k=\{0,\ldots,k-1\}$ and $D(A,B)=|\det(z^{ab})_{a\in A,b\in B}|$. For $2\le k\le p/2$ and $|A|=|B|=k$ in $\mathbb F_p$, we predicted

$$D(A,B)\ge D(I_k,I_k)=\prod_{d=1}^{k-1}(2\sin(\pi d/p))^{k-d},$$

with equality precisely for $A=x+uI_k$, $B=y+u^{-1}I_k$ and $u\ne0$. A sharp volume bound would quantify Chebotarev nonvanishing, constrain recovery from erasures and determine the least transition amplitude in the exterior power of the unitary Fourier transform after division by $p^{k/2}$. These are connections between arithmetic, signal processing and fermionic linear algebra. Volume alone can be a poor measure of worst-direction sensitivity.

**Origins and prior work.** The test began by comparing both minimum singular values and determinants over orbit representatives. Numerical separation of the two questions prompted the exclusive equality prediction. Singular values failed already for $p=11,k=4$, $A=(0,1,3,4)$ and $B=(0,1,3,7)$, with smallest singular value ratio about 0.767 despite determinant ratio 1.683. Tao [1] supplies qualitative nonvanishing. Shah and Urschel [2] treat contiguous rows or columns. A nonconstant real Schur factor in absolute value can be very small when both sets vary. Cyclotomic norms control a product over embeddings and do not give a sharp bound in a prescribed embedding.

**Checks and proof attempts.** Translation multiplies rows or columns by phases, simultaneous inverse dilations preserve the entries up to permutation and reflection conjugates. Complementary minors of a unitary matrix have equal magnitude, reducing the size range. Size one is constant. At composite orders a nontrivial annihilating pair produces a zero $2\times2$ minor. At prime order size two follows from the shortest nonzero chord. If one set is an arithmetic progression, scale it to $I_k$. The logarithm of the Vandermonde product is a sum of strictly concave log-sines of sums of consecutive cyclic gaps of the other set. Over gaps $g_i\ge1$, $\sum g_i=p$, the minimum lies at a vertex, so all but one gap are one. Strict concavity follows already from the adjacent terms. For fixed $k$ and bounded integer lifts as $p\to\infty$, Taylor expansion using distinct powers $0,\ldots,k-1$ gives leading magnitude
$$(2\pi/p)^{\binom k2}|V(A)V(B)|/\prod_{j=0}^{k-1}j!,$$
where $V$ is the ordinary Vandermonde product. Integer spacings force the consecutive minimum in that regime. This expansion lacks uniform control when the sets depend on $p$.

**A size-three proof.** If neither triple is a progression, its three absolute pair differences are distinct modulo sign. The $3\times3$ grid of absolute residues of products of the row and column differences has distinct entries in each row and column. Choose one cell at least three and then a cell in a different row and column at least two. The corresponding edges share a vertex in each triangle. Translate those vertices to zero. The determinant is a difference of two products of factors $z^t-1$. Arrange the chosen cells in the first product. Its modulus is at least $4\sin(3x)\sin(2x)$, $x=\pi/p$. The angle between products modulo $\pi$ is $x$ times the product of the two remaining edge differences up to sign, hence has absolute sine at least $\sin x$. Projecting perpendicularly to the second term gives a strict improvement on $8\sin^2 x\sin(2x)$ since $p\ge7$ and $\sin(3x)>2\sin x$. This argument has only two directions to control. It fails when six terms remain.

**Validation and destruction.** The locked primary scan covered 1,897,983 pairs of representatives, with possible stabilizer duplicates, and found no reverse inequality. Extra numerical scans covered 64,454,036 more. Extending size four to primes 11 through 199 with fixed-point arithmetic examined 2,046,166,204 representatives, including overlapping primary cases. At $p=67$,
$$ A=\{0,1,3,53\},\quad B=\{0,6,31,42\} $$
gives a strict reversal. Independent signed expansion bounds $2^{56}D(A,B)$ in $[47672436483,47672436580]$ and $2^{56}D(I_4,I_4)$ in $[583857972245,583857972342]$. Thus the ratio is below $1/12$. Subtract 3 from $B$ to get $\{\pm3,\pm28\}$. Conjugation then permutes columns by two swaps, so the determinant is real. One real cancellation suffices. Symmetry by itself does not explain the magnitude. No further reversal appeared in the other scanned sizes. The failure is retained without imposing an exclusion for $p=67$. The rectangular follow-up asks whether summing over redundant samples removes this cancellation.

## S2 · Entropy growth on a lattice. Refuted

**Idea and statement.** A continuous-time simple symmetric walk on $\mathbb Z$, jumping at total rate one from zero, has entropy $H(t)=-\sum_x p_x(t)\log p_x(t)$ in nats. Does the instantaneous dimension $2tH'(t)$ stay at most one for every $t>0$? The diffusion limit has this value. A positive answer would bound information growth on products of independent lattices by their dimension. The time derivative, unlike a macroscopic entropy limit [3], can amplify lattice errors.

**Attack.** As $t\downarrow0$, $2tH'(t)\sim 2t\log(2/t)$. The atom at zero makes the derivative singular there. At positive times $p_n=e^{-t}I_{|n|}(t)$ by conditioning on independent Poisson right and left jumps. The heat equation and summation by parts, justified by factorial tails locally uniformly for $t>0$, give
$$2tH'(t)=2t\sum_{n\ge0}(p_n-p_{n+1})\log(p_n/p_{n+1}).$$
Every summand is nonnegative. At $t=1$ the first four alone exceed 1.047. The rational check truncates each positive Bessel series with an upper tail twice the next term and bounds $\log(a/b)$ below by 15 positive terms of $2\operatorname{arctanh}((a-b)/(a+b))$. Exploratory values approach one from above at large times. The continuum analogy mispredicts the sign. This finding concerns a finite-time diagnostic and does not challenge the central limit theorem.

## S3 · Graph recovery from local spectra. Known

**Idea and statement.** Can one reconstruct a simple undirected graph from the collection, across vertices, of its local heat responses $t\mapsto(e^{tA})_{vv}$ for adjacency matrix $A$? We proposed sufficiency when the characteristic polynomial is irreducible over $\mathbb Q$. Such recovery would let independent sensors identify the network without cross-correlations. The apparent obstacle is loss of eigenvector signs. Equal diagonal heat responses can be useless on highly symmetric graphs. The Shrikhande and $4\times4$ rook graphs have identical strongly regular parameters $ (16,6,2,2)$, hence identical diagonal responses, but differ in clique number. Irreducibility excludes such repeated spectra. The one-vertex case is trivial.

**Resolution.** Match responses by relabeling. Summation gives spectra including multiplicities, and linear independence of exponentials gives diagonal spectral projectors. The graph must be connected by irreducibility. Its positive unit Perron vector is fixed by the diagonal of its rank-one projector. Every other projector is a Galois conjugate since the characteristic polynomial is irreducible and the projector is a rational function of its eigenvalue and $A$ (use the adjugate divided by the derivative of the characteristic polynomial). Therefore both graphs have identical projectors and adjacency matrices. Equivalently the diagonal resolvent is the ratio of the vertex-deleted characteristic polynomial to the full one. The claim is the irreducible spectral reconstruction case attributed to Tutte in [4]. Discarded as a known result. No stability under noisy measurements follows from this proof.

## S4 · Magnetic response at a single vertex. Solved directly

**Proposed invariant and motivation.** On a finite connected simple graph with positive real edge weights, assign a unit phase $u_{xy}=\bar u_{yx}$ to each directed edge. Let $A$ be weighted adjacency and $A_u$ its entrywise twist. At a probe vertex $v$ define $L_v(u)$ as the order of vanishing at zero of $(e^{tA}-e^{tA_u})_{vv}$, with value infinity for the zero function. This measures the first term at which a local heat signal can detect phase around a loop. The candidate links gauge invariance, graph geometry and the dynamics of a quantum walk continued to imaginary time.

**Statement and resolution.** We predicted
$$L_v(u)=\min_{C:\prod_Cu\ne1}\bigl(2\,d(v,C)+|C|\bigr)$$
over simple cycles and unweighted graph distance, with minimum of the empty set infinity. A shortest path to such a cycle followed by one traversal and the reverse path gives an upper bound. Each walk contributes its positive weight times $1-\Re\prod u$ after pairing reverse orientations, so no cancellation is possible. For the lower bound take a shortest closed detecting walk at $v$. Peel off a simple cycle from a repeated vertex, allowing immediate backtracks as trivial cycles. If the removed cycle has trivial phase, the remaining walk would still detect, contradicting shortest length. Otherwise the prefix and suffix together cost at least twice the distance to the cycle. This proves the formula. Trees, pure gauge twists, and trivial flux give infinite latency. Small nonzero flux changes amplitudes continuously but can change this integer discontinuously at zero. Vanishing or signed reference weights break the argument. The result follows directly from the familiar magnetic walk expansion, cf. [5]. It does not recover the entire flux field and is too elementary to pursue as a main problem.

## S5 · Can any half-set beat the quadratic residues? Survives

**Observation and precise prediction.** We searched for cyclic orbits of quantum states with low worst-case return. In dimension $k=(p-1)/2$ choose frequencies $A\subset\mathbb F_p$ of size $k$ and take the $p$ unit vectors $(z^{ja}/\sqrt{k})_{a\in A}$ indexed by $j\in\mathbb F_p$. Sequential states are related by a fixed diagonal unitary. Exploratory minimization for $p=5,13,17$ returned the same worst overlap as the nonzero squares in all three cases. Write $\widehat A(j)=\sum_{a\in A}z^{ja}$. For every prime $p\equiv1\pmod4$ we predict
$$\max_{j\ne0}|\widehat A(j)|\ \ge\ (\sqrt p+1)/2.$$
No uniqueness of $A$ was assumed. A disagreement at one prime with all nontrivial frequencies below threshold refutes the prediction. This is a minimax problem for cyclic harmonic frames, equivalent to a sharp peak bound on balanced binary words of prime length at the discrete Fourier frequencies. It does not predict optimality among arbitrary complex frames, or bound a continuous frequency peak from above.

**Previous mathematics and scope.** The quadratic-residue construction and its two angles are known [6]. The literature on almost difference sets [7] controls time-domain autocorrelation. Exact minimization of the largest Fourier amplitude is a separate question. The Welch bound from the second moment gives only $\sqrt{p+1}/2$ for the unnormalized sum. Ordinary difference-set equality would require $(p-3)/4$ ordered differences per nonzero residue, impossible here. For primes $3\pmod4$ the nonzero squares actually meet the lower Welch value. For $p=5$ all pairs are affine equivalents. As $p$ grows, both candidate bounds agree to leading order, so proving only asymptotic equivalence cannot decide the claim. The expected impact is a sharp finite extremal principle for cyclic designs, with limited gain in leading-order performance. A search for the precise minimax assertion under harmonic-frame coherence, Legendre sequences, cyclic power sums and difference sets found no exact match. Priority remains uncertain.

**Equivalent formulation.** Define an even function $D$ by $D(0)=0$ and
$$D(r)=2|A\cap(A+r)|-(p-3)/2\qquad(r\ne0).$$
Its off-zero entries are odd integers with sum zero. Fourier inversion gives $X_0=0$ and
$$X_j=\widehat D(j)=2|\widehat A(j)|^2-(p+1)/2,\qquad j\ne0.$$
Thus the task is a *one-sided* lower bound $M=\max_{j\ne0}X_j\ge\sqrt p$. The sum over nonzero frequencies is zero since $D(0)=0$. Parseval gives $\sigma^2=\operatorname{mean}_{j\ne0} X_j^2=p\sum_r D(r)^2/(p-1)\ge p$.

**Exact equality criterion, independent of the open bound.** With $\chi$ the quadratic character extended by zero, its Gauss sum $\tau=\sum_r\chi(r)z^r$ is real since $\chi(-1)=1$. Its nonzero Fourier conjugates are $\chi(j)\tau$. Parseval gives $\tau^2=p$. For the set $Q$ of nonzero squares, $\widehat Q(j)=(-1+\chi(j)\tau)/2$ at $j\ne0$, giving equality. If even one nonzero frequency of a set $A$ attains the predicted threshold, then $X_j=\sqrt p=\pm\tau$. Applying the Galois substitutions $z\mapsto z^u$ gives $X_{uj}=\chi(u)X_j$ and inversion forces $D=\pm\chi$. Conversely either sign gives the claimed maximum. Thus the ties have precisely the ordered difference counts of the squares or of the nonsquares. Different sets may have identical counts. This argument does not preclude strictly better sets.

**Failed proof routes.**

1. Squared deviations give only $\max |X_j|\ge\sqrt p$. The largest absolute deviation can be negative. Even imposing zero mean and the minimum possible autocorrelation magnitudes does not suffice. At $p=37$ take $D(0)=0$, set $D=1$ on $\pm\{1,4,7,9,10,12,14,15,17\}$ and $-1$ on the remaining nonzero residues. The largest Fourier value is less than 5.735, below $\sqrt{37}$. The full $p=37$ scan proves this particular vector is not realizable by a half-set. A second relaxed failure occurs at 41. Both strict inequalities have integer enclosures in `exactside.py`.
2. For $X$ uniform on the nonzero-frequency list, averaging $(M-X)(X+\sigma)^2\ge0$ gives $M\ge\sigma+\mathbb E X^3/(2\sigma^2)$. This would suffice if the cubic trace were nonnegative. At $p=17$, $A=\{0,1,2,3,4,6,11,13\}$ gives $\sum_{j\ne0}X_j^3=-816$ exactly by the convolution identity $p\sum_{a,b} D(a)D(b)D(-a-b)$. This disproves the sign assumption. It does not refute the bound.
3. Norms in the cyclotomic field see small and large conjugates simultaneously. The equality criterion uses an exact Galois identity that fails for strict inequalities. A promising next step is to test whether $\mathbb E X^3\ge -2\sigma^2(\sigma-\sqrt p)$ holds for actual difference vectors, or to analyze the integral factorization $\widehat A(j)\overline{\widehat A(j)}=(2X_j+p+1)/4$ when it does not. Neither approach has been completed.

**Held-out checks.** The frozen ordinary cases and the additional structured search have different coverage.

| Prime | Half-sets up to translation | Ties up to translation | Status |
|---:|---:|---:|---|
|5|2|2|Exploration rechecked|
|13|132|6|Exploration rechecked|
|17|1,430|2|Exploration rechecked|
|29|2,674,440|6|Fresh|
|37|477,638,700|2|Fresh|

In the fresh rows every class outside the ties had some frequency certified strictly above threshold. The $p=37$ row covers 17,672,631,900 labeled half-sets. The additional search covered 810,816 tuples across 108 pairs $(p,h)$ for primes $41\le p\le401$, even $4\le h\le20$ dividing $p-1$. It tests unions of $h/2$ cosets of the subgroup of index $h$, taking one specified coset by scaling. Counts include multiplicities from symmetry and nested subgroups. There were 118 exact difference-count ties and no further cases within a relative $10^{-7}$ of the threshold or below in floating point. The closest numerical non-tie ratio was about 1.028726 at $(61,12)$. This screen misses most unstructured sets and yields no statistical confidence level.

## Journal and audit trail

1. The initial square-minor comparison ran on primes 7 to 19. We watched partial output and excluded the *entire* running scan from validation before locking `prediction.md`. The size-two normalization and the one-progression restriction were checked algebraically. Reviewing the candidate independently with the main investigator yielded the same size-three pivot proof.
2. The locked ranges passed. The most dangerous size was four, so a larger, fixed-point enumeration followed. It found the counterexample at 67. A separate 80-decimal computation and direct permutation expansion confirmed the witness. The rectangular sequel was proposed by the main investigator, who received the witness before fixing its new test ranges.
3. Independently considered entropy, reconstruction and magnetic response. A numerical overshoot at time one was turned into a rational certificate. The graph recovery idea reduced to a known theorem. The local response invariant admitted a short proof by cutting walks.
4. Looking for a different extremal problem, we inspected normalized return probabilities of cyclic states at 5, 13, 17. We locked `prediction2.md` before the 29 and 37 tests. The cubic sign shortcut and the relaxation to sign vectors both failed. The structured coset search was a later exploratory stress test. File hashes are local integrity records, not third-party timestamps.

## Sources checked

1. T. Tao, [An uncertainty principle for cyclic groups of prime order](https://arxiv.org/abs/math/0308286), especially Lemma 1.3.
2. R. Shah and J. Urschel, [On the exponential rate of the condition number of Fourier submatrices and Vandermonde matrices](https://arxiv.org/abs/2604.15135), v3.
3. L. Gavalakis and I. Kontoyiannis, [Entropy and the discrete central limit theorem](https://arxiv.org/abs/2106.00514). This is background on entropy asymptotics.
4. [The spectral reconstruction problem revisited](https://www.sciencedirect.com/science/article/pii/S0024379525003933). The indexed text attributes the irreducible case to Tutte. The short proof above is self-contained.
5. [Trace formulas for magnetic Schrödinger operators on periodic graphs and their applications](https://www.sciencedirect.com/science/article/pii/S0024379523002914). Context for cycle expansions.
6. P. G. Casazza, A. Farzannia, J. I. Haas and T. T. Tran, [Toward the classification of biangular harmonic frames](https://arxiv.org/abs/1610.03142), Example 4.28 and discussion of Gaussian difference sets.
7. K. T. Arasu, C. Ding, T. Helleseth, P. V. Kumar and H. M. Martinsen, [Almost difference sets and their sequences with optimal autocorrelation](https://cse.hkust.edu.hk/faculty/cding/JOURNALS/it012.pdf), IEEE Transactions on Information Theory 47 (2001).
