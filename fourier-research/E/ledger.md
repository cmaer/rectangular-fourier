# E. Information, inference and entropy

I used two generation rules. First, ask whether a qualitative theorem about information survives when one resolves time, coordinates, or bipartitions. Second, let observed equality cases determine the next precise conjecture. Each entry distinguishes the proposed assertion from the review outcome. The links are checks for context or overlap. None establishes priority.

## E1. When does a random reveal settle a decision?

**Object and prediction.** On a uniform binary string, reveal positions in an independent uniform random order. For a balanced monotone Boolean decision, let τ be the earliest time its value is forced by the partial assignment. Define the profile of conditional completion probabilities qₖ = Pr(τ=k+1 | τ>k). The candidate predicted nondecreasing qₖ. This would give a shape restriction on the running time of a classifier with random feature arrival. More specifically it would let a measured completion rate bound subsequent survival by a geometric tail.

**Stress test.** With pₖ=Pr(τ>k), this asks for pₖ²≥pₖ₋₁pₖ₊₁. Defining τ by logical certainty eliminates ambiguity about a classifier's chosen stopping rule. Constant decisions are excluded and the profile ends at n. A dictator has uniform τ, so passes. Monotonicity of the decision does not exclude heterogeneous certificates. The OSSS framework studies adaptive revealment and influence, a different constraint [1]. Exact enumeration of balanced monotone functions through n=5 found no failure. The obstacle is mixing fast and slow routes to a certificate.

**Counterexample.** Choose x₁ unless the other n−1 bits are unanimous, in which case use their common value. This decision is monotone and self-dual. For 1≤k≤n−2 the absence of x₁ leaves the decision open. Seeing x₁ settles it unless all other revealed bits oppose it. Thus pₖ=1−(k/n)(1−2^(1−k)). At n=27, k=5, the three successive probabilities are 47/54, 119/144 and 113/144. The middle square is strictly smaller than the outside product, and the violation persists as n grows by comparing the coefficients of 1/n. Reject. See triage.py.

## E2. Revealing a tree edge strengthens dependence

**Assertion.** Draw a uniform spanning tree of a finite connected graph. Index the edge indicators by X. For disjoint A,B,S and another edge z, predict

    I(X_A ; X_B | X_S, X_z) ≥ I(X_A ; X_B | X_S).

It says that excluding or forcing one more choice on average makes the surviving choices more informative about each other. This joins network probability, stable polynomials and entropy. The ordinary chain rule allows both signs, and negative covariance alone does not settle the claim by inspection. A priori, competing cycles with unequal edge frequencies are plausible exceptions. Trees with no cycles are degenerate equalities. The atlas scan of every connected simple graph through six vertices found no positive triple interaction above 10^−9 bits (exploratory floating point, single edges, S empty).

**Proof for a larger class.** For a finite binary law call the external-field property the nonpositivity of all pairwise covariances after weighting by any positive product of coordinate weights. It holds for spanning trees by the Rayleigh property [2]. It persists under marginalization and conditioning on positive-probability assignments by restricting or taking limits of the fields. It suffices to prove the assertion for scalar X,Y,Z after fixing the conditioning variables. Apply the chain rule twice to expand block mutual information into scalar terms with the same earlier variables conditioned on both sides.

Take Z nonconstant. For 0<t<1 write Pₜ=(1−t)P₀+tP₁, with Pᵢ the conditional law of (X,Y) given Z=i. These mixtures are obtained by an external field on Z, so Covₜ(X,Y)≤0 throughout. Write a=EₜX, b=EₜY, vₓ=VarₜX, vᵧ=VarₜY. Both a′ and b′ are nonpositive by the original covariances with Z. Omit constant coordinates, where the result is trivial. The score L=(P₁−P₀)/Pₜ on the common mixture support satisfies EₜL=0, Eₜ(LX)=a′ and Eₜ(LY)=b′. Direct differentiation in nats gives

    I″(t) = Eₜ L² − a′²/vₓ − b′²/vᵧ.

Expanding the nonnegative expectation of [L−a′(X−a)/vₓ−b′(Y−b)/vᵧ]² gives I″(t) ≥ −2a′b′Covₜ(X,Y)/(vₓvᵧ) ≥ 0. Continuity handles endpoint zeros. Convexity at t=Pr(Z=1) proves the assertion. This argument is dimension independent. It says the **averaged** conditional information increases, with no assertion about individual assignments. I found no exact match in a targeted search for Rayleigh interaction information, which is insufficient to infer novelty.

**Stronger generation, rejected.** The result says third mixed differences of Shannon entropy are nonpositive. Could all higher differences be nonpositive too? For the wheel with rim 0–1–2–3–0 and hub 4, take edges 01,03,04,24. With H(J) the joint entropy in bits of a subset of these four indicators, Σ_J (−1)^|J| H(J) ≈ +0.00013339965912. The program higher.py certifies the sign by computing 2 raised to 45 times this sum as an exact rational greater than one, via enumeration of all 45 trees. This prevents an extension of the third-order statement by a simple sign induction.

## E3. A trace cannot lose and regain fresh bits in linear evolution

**Assertion.** Evolve a uniform n-bit configuration by a fixed linear cellular automaton M on a finite periodic lattice over F₂. Read a single fixed nonzero linear sensor v each step. Predict the entropy in bits of the first k samples is min(k,m) for some m≤n. Lossy dynamics, repeated large periods and invariant subspaces look like hazards. The point was to infer the whole predictive horizon of a single-site sensor from its first failed innovation.

**Reduction.** The observation matrix has rows v,vM,… . Let m be the first index for which vM^m is a linear combination of earlier rows. Multiplication by M propagates the relation forever. Rank equals entropy for a uniform input by equal fiber sizes. This proves the assertion even for a singular M, with entropy bounded as k→∞. A zero sensor simply gives m=0. A nonlinear rule or a nonuniform initial distribution breaks the rank argument. The apparent difficulty from long orbit lengths disappears under the classical observability/Krylov representation [3]. Retire as elementary.

## E4. Entanglement across random cuts

**Assertion.** For a finite simple connected graph G with adjacency matrix Γ, set

    Z_G(t) = Σ_{A⊆V} t^rank₂ Γ[A,V∖A].

The exponent is the entanglement entropy in bits of the associated graph state across the cut. Negative real zeros only would factor Z_G(t)/Z_G(1) into probability generating functions of independent Bernoulli variables. An interacting quantum system would then admit an independent description for this particular random-cut statistic. This connects graph theory, quantum information and polynomial stability [4]. The one-vertex polynomial is constant, complete graphs give linear polynomials, and disjoint unions multiply. The challenge is the dependence between intersecting cuts, where stable-polynomial closure is unavailable.

**Counterexample.** Screen the graph atlas by Newton inequalities, computing ranks by exact binary row reduction. For the five-cycle each singleton cut has rank one and every pair cut has rank two, including complements. Thus Z=2+10t+20t², with discriminant −60. Repeated disjoint copies also violate real-rootedness if connectedness is dropped. Reject. See triage.py.

## E5. The two adjacent Fourier levels

**Definitions.** Let X be uniform on {−1,1}ⁿ and Yᵢ=XᵢBᵢ, with independent signs Bᵢ of expectation r, independent of X, 0<r<1. For a balanced sign f let fₖ be its orthogonal projection onto products of k distinct coordinates. Write wₖ=E fₖ², d=min{k : wₖ>0}≥1, w=w_d, ε=Σ_{k≥d+2} wₖ. Define P(t)=1−h₂((1−t)/2) in bits. Then z=Tᵣf=Σ r^k fₖ is the posterior mean given Y and I(f(X);Y)=E P(z).

**Conjecture.**

    E P(Tᵣf) ≤ w P(r^d) + (1−w) P(r^(d+1)),

with equality precisely if ε=0. The meaning of d is the first order at which observing a group of coordinates can give any information about f. Indeed conditioning on fewer than d coordinates kills every Fourier character, and conditioning on the support of a nonzero degree-d character leaves that character. Thus the bound addresses privacy against small coalitions and information transmitted by a noisy copy of all coordinates.

**Motivation and new diagnostic.** Squared prediction quality E z² admits the exact spectral upper envelope w a²+(1−w)b² for a=r^d,b=ra by Parseval. Entropy weights rare confident outputs more than a variance comparison suggests. To quantify the worst inflation, for ε>0 define the dimensionless ratio

    R = 2 ln(2) [w P(a)+(1−w)P(b)−E P(z)] / [w a²+(1−w)b²−E z²].

The denominator is strictly positive and measures the deficit for the corresponding quadratic loss. R measures how much of that deficit survives under logarithmic loss. This was designed for comparing nearly extremal functions across dimensions and correlations. Positivity is the claim, not a consequence of monotonicity of entropy. No priority is asserted for this diagnostic.

**Discovery.** A stronger-looking full sum Σ wₖP(r^k) fails already for majority on three bits. Its linear part A=(x₁+x₂+x₃)/2 has E A⁴=21/16>3/4=w₁, so the fourth-order Taylor coefficient on the left is too large. I tested the level-one line w₁P(r)+(1−w₁)P(r²) instead. At each of five r values, n=3 gave 15 non-dictator ties among 35 functions modulo sign, and n=4 gave 66 among 6,435 (explore.py, numerical tie tolerance). Parities alone could not explain this. The three-bit switch f=((1+x₃)x₁+(1−x₃)x₂)/2 has mass 1/2 on both levels. The pointwise structure of the ties led to the arbitrary-d conjecture and equality clause, then a local freeze before testing n=5.

**Exact equality mechanism.** Set U(x)=[f(x)+(−1)^d f(−x)]/2 and V=f−U. The first gathers degrees of parity d and the second gathers the others. Exactly one is a sign and the other zero at each x. If ε=0, then z=aU+bV and Pr(U≠0)=w. Evenness of P proves equality. This includes non-parity extremizers and persists after multiplying the switch by a disjoint parity. Any reduction to a unique parity optimizer would lose valid ties.

**Proof routes and obstacles.**

1. **Quadratic route.** The deficit in the denominator of R is at least b²(1−r²) ε. The exact expansion ln(2)P(t)=Σ_{j≥1} t^(2j)/(2j(2j−1)) implies P(t)≤t². Hence E z² strictly below the conjectured right side suffices. This can leave a substantial gap for near-extremizers. The Jensen direction is adverse because P(√s) is convex. The three-bit majority test shows why a termwise comparison to the full Fourier distribution fails.
2. **Low correlation.** For d≥2 and fixed ε>0 the quadratic deficit is of order at least r^(2d+2), and the fourth-order error is O_f(r^(4d)). A dimension-independent refinement by the adversarial reviewer establishes the range 0<r≤3^(−21) for d≥2 via parity splitting and hypercontractivity. See the separate cross-review proof. At d=1 the gap in nats is r⁴[ε/2+(w−E f₁⁴)/12]+O_f(r⁶). A strict reversal of E f₁⁴≤w+6ε would give a counterexample. The Taylor expansion has no odd powers because changing r to −r is cube reflection.
3. **Low noise.** Fix f and let p=(1−r)/2 decrease to zero. Conditional on Y=y the probability that f(X) differs from f(y) equals s(y)p+O_f(p²), where s counts single-bit flips changing f. Hence H(f(X)|Y)=E s·p log₂(1/p)+O_f(p), including s=0. Parseval applied to differences gives E s=Σ k wₖ. Similarly the benchmark conditional entropy has leading coefficient d+1−w. Thus the gap is [Σ_{k≥d+2}(k−d−1)wₖ]p log₂(1/p)+O_f(p), strictly positive near r=1 for each fixed ε>0. This says nothing uniform when dimension grows.
4. **Existing theory.** The original dictator comparison [5] and 2026 proofs or claims [6–8] target a single benchmark. Even the balanced dictator bound does not by itself supply the sharp coefficient P(r)−P(r²) multiplying the first-level deficit, much less higher resilience orders. Stability by distance to a signed dictator [7] and symmetric q-stability [8] are close neighbors. I did not verify all recent proofs or exclude an implication from a stronger intermediate lemma. Search terms included “Courtade Kumar first-level weight quantitative stability”, “resilient most informative parity” and “minimum Fourier degree”. The conjecture's priority and intrinsic difficulty remain unresolved.

**If true, if false.** For every balanced sign the d=1 line, interpreted with w₁=0 if d>1, gives the sharp gap (1−w₁)[P(r)−P(r²)] below the dictator ceiling. For d≥2 the ceiling is P(r^d), attained by a parity of d bits. These bounds would translate low-order privacy constraints into sharp limits under global independent noise. A counterexample would exhibit precisely where higher-order concentration gains overwhelm a loss in squared prediction quality. No bound on arbitrary biased functions follows here. The endpoints r=0,1 are excluded since all balanced functions tie there.

**Evidence.** See journal.md for the exhaustive fixed-point check, independent verification, adaptive stress tests and limits. The complete inequality remains a proposal.

## References and overlap checks

1. C. Alves, G. Amir, R. Baldasso and A. Teixeira, [Percolation phase transition on planar spin systems](https://arxiv.org/abs/2105.13314). The OSSS discussion gives related revealment and stopping-time background.
2. J. Borcea, P. Brändén and T. Liggett, [Negative dependence and the geometry of polynomials](https://doi.org/10.1090/S0894-0347-08-00618-8), JAMS 22 (2009), 521–567. See also [arXiv:0707.2340](https://arxiv.org/abs/0707.2340).
3. [Some Control and Observation Issues in Cellular Automata](https://content.wolfram.com/sites/13/2021/09/30-3-7.pdf), Complex Systems 30 (2021), especially pp. 406–407.
4. M. Hein, J. Eisert and H. J. Briegel, [Multi-party entanglement in graph states](https://arxiv.org/abs/quant-ph/0307130).
5. T. Courtade and G. Kumar, [Which Boolean Functions Maximize Mutual Information on Noisy Inputs?](https://people.eecs.berkeley.edu/~courtade/pdfs/CourtadeKumar_TransITAug2014.pdf), IEEE Transactions on Information Theory (2014).
6. Z. Chen et al., [A Proof of the Most Informative Boolean Function Conjecture](https://arxiv.org/abs/2609.24931), 2026 preprint.
7. V. K. Ky and T. Tran, [Stability of the Courtade–Kumar inequality](https://arxiv.org/abs/2609.31797), 2026 preprint, Theorem 1.1. Checked the indexed theorem text and author record. The bound uses probability of disagreement, with a correlation-dependent prefactor.
8. A. Javanmard, V. Mirrokni and D. P. Woodruff, [A Proof of the Symmetric q-Stability Conjecture for Boolean Functions on [1/2,9]](https://arxiv.org/abs/2612.11578), 2026 preprint.
