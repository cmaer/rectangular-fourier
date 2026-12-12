# Arithmetic lane · research journal and candidate register

All execution below was performed locally. A1 is the sole finalist from this lane. The other four ideas are recorded to explain elimination. Searches locate context and priority risks. They cannot certify absence of previous results.

## A1 · Stability of three-point reconstruction

**Question and origin.** How much triple-correlation error is forced by a failure to register two point clouds by translation? Pair correlations lose direction altogether under reflection. A third point can recover it. The bridge joins additive energy, inverse problems in diffraction and the stability of the Fourier bispectrum. A proposed invariant for this investigation is the lower envelope of squared deck separation at prescribed registration distance, over all finite integer clouds of the same size. Its lower growth measures worst-case noise amplification independent of diameter. The underlying correlations and overlap distance are established objects.

**Definition and claim.** For finite nonempty A,B in the integers of size n, write r_AB(t) for the number of ordered a−b=t and put d=n−max r_AB. The deck T_A(u,v) counts x with x,x+u,x+v in A, allowing repeats. Put D=∑(T_A−T_B)² over all ordered shifts. Predict D≥12d². A singleton or any translates have d=D=0. Two distinct two-point spacings give d=1 and D=12. Replacing B by −A gives a symmetry test using just sum and difference representation counts.

**Discovery chronology.** A search at fractional exponents (A2) suggested inspecting integer moments. For reflections, the natural guess of a lower bound proportional to n²d broke down. The minimum positive difference of cubic energies in the pilot appeared stuck at 18 as cardinality increased. The normalized ratio to n²d fell to 18/169. Breaking down by d suggested a square law. The second pilot found the same lower envelope on general pairs at d=1,2. This led to the statement in freeze.md, hash recorded in freeze.sha256 before expanding the search. The pilot already informed the exponent and constant, so its apparent agreement is not fresh evidence. A tempting stronger guess D≥12 binom(d+2,3) also fits the small minima at d=1,2,3,4. The periodic example below rules it out.

**Known mathematics and significance.** Radcliffe and Scott, [Reconstructing subsets of reals](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v6i1r20/pdf/), 1999, recall diameter reconstruction. Namely, if L is the largest occupied distance, T_A(L,v) reads off the entire set after translation. Keleti and Kolountzakis, [On the determination of sets by their triple correlation in finite cyclic groups](https://arxiv.org/abs/math/0603415), Theorem 2.22 and (15), supply the cyclic obstruction used below. Higher energies occur throughout additive combinatorics, e.g. [Shkredov](https://arxiv.org/abs/1212.6414). Exact uniqueness for finite subsets of the line is therefore old. The quantitative estimate would give a diameter-independent guarantee under unnormalized Euclidean deck noise, including at Fourier zeros. It would not directly establish statistical recovery from noisy samples, efficient decoding or robustness for arbitrary real weights. The finite cyclic analogue is false. No matching uniform estimate was identified in these sources.

### Proof attempts and results

**Counting.** The identity ⟨T_A,T_B⟩=∑r_AB³ follows by choosing three ordered pairs with a common offset. Thus D is the two self energies minus twice the cross energy. For h_C(t)=r_CC(t) at t>0 and Q_C(i,L)=T_C(i,L) at 0<i<L, permutation of three points gives
     
    D/6 = ‖h_A−h_B‖² + ‖Q_A−Q_B‖².

Each two-point type also occurs six times because either endpoint can be repeated. Equal total counts on each side imply D is divisible by 12. The diameter argument settles d=1 but furnishes only a linear lower bound when the diameters agree.

**Sparse registration.** Let M=n−d. For M≥2, translating unordered triples gives

    ‖Q_C‖² = binom(n,3) + 2∑_{t>0} binom(h_C(t),3),
    ⟨Q_A,Q_B⟩ = ∑ binom(r_AB(t),3) ≤ ((M−2)/3) ⟨h_A,h_B⟩.

The last step uses the same counting identity with pairs. Apply twice-product ≤ sum of squares to the last inner product. Dropping the nonnegative pair term and using

    binom(h,3) − (M−2)h²/6 = h[(h−(M+1)/2)² + 2 − (M+1)²/4]/6

gives D/12 ≥ n(n−1)[n−(M+1)²/4]/6. This loses force once M approaches twice the square root of n. It settles M=3 for n≥6 by comparison with (n−3)², and n=5 by rounding up. For M=2 the cross triple term vanishes and binom(n,3)≥(n−2)² for n≥3. For M=1 no common pair exists, so D/12≥binom(n,2)+binom(n,3)≥(n−1)². Together with d≤1 this settles all n≤5.

**Unique distances.** Suppose all positive differences in A occur once. At each such t the row T_A(t,·) is one translated indicator. If the corresponding B difference is unique, the squared row discrepancy is at least 2d. Otherwise the row sums differ by at least n, hence the squared discrepancy is at least n by integrality. Both signs of t count. Thus D≥n(n−1) min(2d,n). For n≥6 and d≤n/2 this suffices. For d>n/2 and M≥4 use n²(n−1)≥12(n−4)². This proves the claim if either cloud is Sidon. Dense arithmetic progressions have too few unique differences for this argument.

**Periodic attacks.** Suppose A,B lie in [0,p−1], and form m copies at pitch p. Write D_c for squared cyclic error mod p. Then

    D_m = m² D + (m⁴−m²)D_c/2,      m d_c ≤ d_m ≤ m d,

with d_c the cyclic registration distance. For each residue h∈[0,p−1], let x,y denote an overlap sequence at h,h−p and R=x+y. Lifting yields kR+x,kR+y for k=0,…,m−1, up to zeros. Summing cubes gives m²(x³+y³)+(m⁴−m²)R³/2. Apply this to the two self and one cross terms. The lifted peak lies between m times the aperiodic and m times the cyclic peak. A repeating block cannot create a violation if the base passes.

Take X={0,1,3,4,5,8}, Y=8−X, p=12. This is the k=6 motif from Keleti and Kolountzakis up to the allowed conventions. The aperiodic self and cross energies are 414 and 396. Both cyclic energies equal 522. The cross peak in either case is 5. Hence d_m=m and D_m=36m², ruling out any larger exponent with positive uniform coefficient. In particular the cubic guess already fails at m=16. The example does not show that the asymptotic quadratic coefficient 12 is optimal as d tends to infinity.

**Large clouds with fixed error.** The pilot motif X_n=[0,n−1] without 2 and with n+2 added has generating polynomial H(t)(1+…+t^{n−1}), H(t)=1−t²+t³. For n≥6 its reflection can align on n−1 points by reflection about (n+2)/2, which matches both endpoints and the interval [3,n−1] but fails to match 1. Any exact symmetry would have to use this same center. For z=(xy)^{-1}, the Laurent polynomial of the deck is the product of the generating polynomial at x,y,z. By expansion,

    ∏H(u) − ∏H(1/u) = −(1−x)(1−y)(1−z) ∑_{u≠v} u/v,

where u,v range over x,y,z. The reflected difference of decks therefore equals −∏(1−u^n)∑u/v. The first product has six distinct monomials, each translating a six-term support of coordinate width four. They are disjoint when n≥6, so D=36. Thus even at d=1 there is no uniform factor growing with n. The pointwise Fourier phase approach faces the same obstacle, as long progression factors have many spectral zeros.

**What remains.** The hard case combines many repeated differences with a large registration peak. One needs to coordinate discrepancies in rows lacking a unique matching pair. Search beyond periodic lifting by varying the cuts across adjacent blocks or allowing different phase shifts in different layers. A single pair with D<12d² is decisive. Failure of the constant would leave a separate question about any positive uniform constant.

### Validation and reproduction

From this directory run the commands below. Python 3.10+ and a C++17 compiler suffice for A1. The optional flag -mpopcnt accelerates the scan on compatible x86 machines. The C++ bit masks use at most bit 48, cubic sums at most 49×25³, and all arithmetic in the validation is exact.

    sha256sum -c freeze.sha256
    python explore.py
    python explore2.py
    python pair.py
    g++ -O3 -std=c++17 scan.cpp -o scan
    ./scan > scan.csv
    python cyclic.py > cyclic.json
    python verify.py
    python additional.py

Pilot scripts only explore selected cardinalities, as their loops specify. The fresh pair scan fixes both minima at zero and tests all distinct unordered equal-size pairs with maximum diameter 11 through 14. The fresh reflection scan tests one representative per reflection orbit with diameter 17 through 24, including symmetric ones. There were 19,958,242 pairs and 8,361,600 reflection orbits respectively, no failures. The latter include 11,520 symmetric orbits. The binary witness fields encode set membership with bit i representing i. The min_margin column is D−12d². Counts follow also from the binomial identity for sums of squared binomial coefficients and reversal of the free interior bits.

The direct check independently enumerated 259,826 pairs of maximum diameter 11 (210 equalities), every recorded minimum witness, and selected lifts with m≤3. The periodic search took one choice per antipodal pair, with zero fixed, for even periods 4 through 30. It screened cyclic reflection twins that are not translates, reported the smallest base energy ratio per period and checked selected lifts. These are overlapping deterministic checks, with no p-values or estimates of truth probability. They leave unbounded cardinalities, long gaps and more complex adversaries unresolved.

## A2 · Fractional energy ordering

**Claim and motivation.** For each finite integer set S, ∑r_{S−S}^{5/2}≥∑r_{S+S}^{5/2}. At exponent 2 reordering gives equality. At 3 one has a squared deck error. Midway, such an ordering would compare Rényi entropies of the sum and difference of independent uniform draws. The challenge is that interpolation of separate norms need not interpolate their ordering. Symmetric sets give equality automatically. The floating pilot in additional.py found no gap below −0.00001 on the enumerated subsets up to ambient size 12. Its near-zero comparisons are exploratory only.

**Attack and elimination.** Use a phase discrepancy designed to be invisible up to order three, inspired by the general [Hardy–Littlewood majorant problem](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/on-the-hardylittlewood-majorant-problem/1A53FCC83BCAD868825F479D2A0EDF20). On the circle discretized to the 17th roots, let f(t)=1+ε(cos t+sin 3t) for small positive ε. The normalized autocorrelation and self-convolution are respectively 1+δ(cos t+cos 3t) and 1+δ(cos t−cos 3t) with δ=ε²/2. The signed difference of their mean 5/2 powers first appears at fourth order. Indeed for g_±=cos t±cos 3t, the means of g_±^j agree up to j=3, and the mean difference at j=4 equals 1 by the identity for cos³ t. There is no alias up to frequency 12. The fourth binomial coefficient is negative, so the ordering reverses.

To pass to integer sets, include each i from 0 to N−1 independently with probability f(2πi/17)/2. For a sum or difference with w available ordered pairs, its expected count equals w/4 times the corresponding normalized cyclic convolution at that residue, up to bounded error by periodicity and the possible diagonal. Omit the zero difference, contributing only O(N^{5/2}). Counts have variance O(N) uniformly since each indicator occurs in at most two ordered pairs at any fixed offset. The power function on [0,N] has Lipschitz constant O(N^{3/2}), hence replacing all counts by their means incurs O(N³) total expected error. Both triangular weight profiles have ∑w^{5/2} of order N^{7/2}, asymptotically evenly split over residues by grouping in seventeens. The strict cyclic reversal therefore persists in expectation for large N and some deterministic set violates the claim. This is a nonconstructive disproof. The same fourth-order argument works for 2<p<3. No claim of priority for this argument is made.

## A3 · A binary substitution clock

**Claim and motivation.** Write τ(j) for the parity of the number of binary ones. For odd d>1, predict that τ(jd)=1 for some 1≤j≤d+1. This would tie escape from a monochromatic progression through the origin to its sampling scale in the Thue–Morse substitution system. Removing powers of two is necessary since τ(2j)=τ(j). The arithmetic difficulty is that carries couple widely separated digits. For d=2^m+1 and j<2^m the two copies of j do not overlap, suggesting a linear threshold.

**Attack and elimination.** Additional.py returns first odd-parity indices 7 and 19 for d=3 and 15, both exceeding the proposed threshold. This persists at every even m≥2 with d=2^m−1. For 1≤j≤2^m the expansion (j−1)2^m+(2^m−j) has exactly m ones. Thus the conjecture fails at arbitrarily large scales. The literature already studies maximal progressions at these special differences. See [Monochromatic arithmetic progressions in binary Thue–Morse-like words](https://doi.org/10.1016/j.tcs.2022.08.013). The origin restriction matters when comparing to results permitting arbitrary starts. No broad claim on general automatic sequences follows.

## A4 · Flat arithmetic diffraction

**Claim and motivation.** For an odd prime p, let R be the nonzero quadratic residues modulo p. Predict that every nonzero difference occurs equally often among ordered pairs from R exactly when p≡3 mod 4. This would identify a deterministic binary pattern with constant nontrivial Fourier intensity, of interest in design theory and signal analysis. The first task is to count by shift while treating zeros separately. The apparent obstacle is simultaneous quadratic residuosity at two translated points.

**Attack and elimination.** Pilot counts at 3,5,7,11,13,17,19 switch between one and two levels. For p≡1 mod 4, the required multiplicity (p−3)/4 is not integral. For p≡3 mod 4, multiplication by a square preserves counts, and negation, which also preserves counts by swapping the pair, interchanges the two square classes. This is the prime case of the classical [Paley difference set theorem, Theorem 32 here](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v20i1p38/pdf/). The p=3 singleton is consistent with zero multiplicity. Solved and known. Constant pair diffraction alone says little about the three-point problem.

## A5 · A surface correction for visible lattice points

**Claim and motivation.** If V(n) counts coprime pairs in {1,…,n}², predict a constant c with V(n)=6n²/π²+cn+o(n). Such a second term would give a perimeter correction to the density of points visible from the origin. This connects geometry of numbers, arithmetic probability and boundary asymptotics. Axis conventions can change constant terms, so the positive square is fixed. Möbius inversion gives the area term, but summing individual rounding errors absolutely does not isolate the next scale.

**Attack and elimination.** The exact shell count V(n)−V(n−1)=2φ(n) for n≥2 follows by inspecting the top and right edges. See also the [visible lattice point discussion](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1060-25.pdf). The claimed expansion would imply φ(n)/n→6/π². Along powers of two this quotient is 1/2, and along primes it approaches 1. Thus no such constant exists. This elementary obstruction rules out using unsmoothed convergence to diagnose deeper zero statistics. Additional.py supplies a direct small-count check.

## Cross-review of topology lane T

The original exact graph product bound was refuted independently by the T lane. The optional attackT.py uses NetworkX and Python 3.10+ to examine module substitutions on the graph atlas of orders 2 to 7. It tests 5,217,120 assignments including duplicates. On each quotient H split vertices into E and C. Replace each E vertex by an independent set of common size s and each C vertex by a clique of common size t, with all or no edges between modules as prescribed by H. Both sizes range from 1 through 6. The total reduced Betti number over the two-element field equals

    ∑_{F clique of H inside E} (s−1)^|F| b(link_H F).

Include the empty face and set the Betti sum of the empty graph to 1. Indeed clique modules retract to one vertex. For each independent module decompose the free vertex space into a chosen basis point and the augmentation kernel. In the augmented chain complex a kernel factor vanishes under deletion of that coordinate, so fixing the kernel positions gives copies of a shifted augmented link complex. Complementation swaps E,C and s,t. Output attackT.txt lists maxima. The predicted finite bound also fails within this restricted test, for instance at order 12 where product 64 exceeds 54. An explicit graph is the four-vertex path with internal vertices replaced by independent triples and endpoints by triangles. The two internal singleton links are independent pairs and the internal edge has empty link. The quotient path has zero reduced homology, so the sum is 2+2+4=8 on both sides by self-complementarity.

A general upper estimate uses the [single-graph exponential bound](https://arxiv.org/abs/1109.4775) b≤β^n with β=4^{1/5}. Normalize b(G[X]) b(complement(G)[Y]) by β^{|X∪Y|}. For disjoint X,Y the ratio is at most one. When the overlap has size t, choose any common vertex and the side where it has at most (t−1)/2 common-side neighbors. Delete or take its link on that side, using the homology long exact sequence bound. Union size never increases. Thus a majorant is F(0)=1, F(t)=F(t−1)+F(floor((t−1)/2)). In particular F(2^j)≤(1+2^j)F(2^{j−1}), yielding exp(O(log² n)). Disjoint cliques of size five attain the same exponential rate. This does not settle the polynomial prefactor.
