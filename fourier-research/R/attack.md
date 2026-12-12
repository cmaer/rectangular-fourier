# Cross-examination and partial theorems

## A. The adaptive spectral prediction proposal

Use natural logarithms unless bits are specified. Let the real function g on the uniform binary cube have E g² = 1. A hidden frequency S has probabilities ĝ(S)². A tree asks parities of S and identifies S on the support. Its cost is the sum over internal nodes of the smaller *unconditional* child probability. Equivalently, this is the expected number of errors on a run predicting the more likely child. Let M(g) be the minimum cost. For a sign f, the proposal is H(ƒ̂²) ≤ C M(f). Reading all coordinates gives M(f) at most total influence. Hence the proposal would imply the Fourier entropy–influence bound.

**Lemma.** For arbitrary g, define D(g) = E g² ln(g²), with zero terms interpreted by continuity. Then D(g) ≤ 2 M(g).

**Proof.** At the first query with direction v, modulate g by a character if necessary so that the minority answer is odd. Modulation just translates all frequency labels, preserving achievable costs and physical squares. Put a(x)=(g(x)+g(x+v))/2 and b(x)=(g(x)−g(x+v))/2. These are the projections onto the two frequency classes. Let r=E b² ≤ 1/2. At each two-point pair, write s=a²+b². The mean of g² ln(g²) on that pair is

    s ln s + s φ(2ab/s),   φ(u)=((1+u)ln(1+u)+(1−u)ln(1−u))/2.

The added term is at most 2b². Indeed φ(u) ≤ 1−√(1−u²) on [−1,1], by comparing derivatives at positive u, so the term is at most 2 min(a²,b²). Jensen for t ln t applied to s=(1−r)a²/(1−r)+r b²/r gives

    D(g) ≤ 2r + (1−r) D(a/√(1−r)) + r D(b/√r).

Omit zero-probability children. Repeat in each subtree, using that an identified frequency has a normalized character for its inverse transform and D=0. This proves the lemma for every tree. ∎

**Corollary.** If g is supported on a physical fraction α, then M(g) ≥ ln(1/α)/2 by Jensen. For a sign at the first split, a and b are ternary and have disjoint supports of fractions 1−r and r. Applying the lemma to the normalized children bounds total cost below by r + h(r)/2 where h is binary entropy in nats. Thus a highly unbalanced *first* question cannot yield arbitrarily many entropy units per total mistake. The corollary does not iterate unchanged. Subsequent projections need not have disjoint supports, and a descendant's potential cannot be spent at every ancestor.

**Sharp obstruction to naive extensions.** The normalized linear form (x₁+⋯+xₙ)/√n on the sign cube has n equiprobable singleton frequencies. Querying each coordinate in turn costs 1−1/n and reveals ln n nats. This disproves the same proposition for unrestricted normalized real g. It also defeats a proof that simply assumes an arbitrary real-valued descendant is equivalent to a Boolean root. Conversely the standard address function f(u,x)=xᵤ on m selector bits and 2^m data bits has uniform spectrum on all (t,eᵤ), with t arbitrary in m dimensions. It has 2m bits of entropy. Querying t and then data coordinates costs m/2+1−2^(−m). For a lower bound, reveal u for free. Inside each resulting affine m-flat every nonconstant query halves the current flat, and m independent queries are necessary. The optimal cost with extra information is m/2, which bounds M from below. Thus this natural sparse construction cannot by itself refute the proposal. Its rare data answers come with expensive selector uncertainty.

## B. A partial result on E5

Use φ above, so all information quantities here are in nats. For a balanced sign f of minimum Fourier degree d, let wₖ be level k squared mass, w=w_d, ε=Σ_{k≥d+2} wₖ, and Tᵣ the noise operator with multiplier r^k on level k. Write a=r^d and b=ra. E5 asks whether E φ(Tᵣ f) ≤ w φ(a)+(1−w) φ(b).

**Proposition.** E5 holds for all d≥2 and 0<r≤3^(−21), with equality exactly when ε=0. The numerical cutoff is a deliberately crude sufficient condition obtained in the proof. It does not enter the conjecture.

**Proof.** Write U(x)=(f(x)+(−1)^d f(−x))/2, V=f−U. At each x exactly one of U,V is nonzero and that value is a sign. Put G=aU+bV, z=Tᵣ f and e=z−G. Orthogonality gives E e² ≤ a² ε and

    w a² + (1−w)b² − E z² ≥ a² r² (1−r²) ε.

We claim E e⁴ ≤ 3^(8d+16) a⁴ ε. To see this, treat either W=U or V with corresponding j=d or d+1. Let A be its degree j projection, H=W−A, η=E H². Use the classical Bonami–Beckner inequality in the forms ||P||₄ ≤ 3^(k/2)||P||₂ for cube polynomials of degree ≤ k, and ||T_{1/√3} h||₄ ≤ ||h||₂. Interpolation ||P||₂ ≤ ||P||₁^(1/3)||P||₄^(2/3) yields ||P||₂ ≤ 3^k ||P||₁. For Q=A³−A, W³=W gives

    ||Q||₁ ≤ ||H||₂ ||A²+AW+W²−1||₂ ≤ (3^j+3)√η.

On |A|≤2 one has H⁴ ≤ 9H². Else H⁴ ≤ 9 Q². Consequently

    E H⁴ ≤ 9(1+3^(6j)(3^j+3)²)η ≤ 45·3^(8j)η.
    E(Tᵣ H)⁴ ≤ (√3 r)^(4j+8)η² ≤ 3^(8j) a⁴ η.

The latter follows by factoring Tᵣ=T_{1/√3} T_{√3 r}, since H starts at level j+2. Now e is the sum of four terms Tᵣ H and −r^j H for the two choices, so convexity gives the claim by 4³·46 < 3⁸ and the two η summing to ε.

Let ψ(t)=φ(t)−t²/2. For |t|≤1/4, |z|≤1 and e=z−t, one has

    |ψ(z)−ψ(t)−ψ′(t)e| ≤ 1024(t² e²+e⁴).

For |e|≤1/4 use ψ″(s)=s²/(1−s²) on [−1/2,1/2]. Otherwise the left side is at most 3, and 1024e⁴>4. Since ψ′(G)=ψ′(a)U+ψ′(b)V and |ψ′(t)| ≤ 2|t|³ for |t|≤1/4, orthogonality gives |E ψ′(G)e| ≤ 2a⁴ε. Also E ψ(G) differs from w ψ(a)+(1−w)ψ(b) by at most a⁴ε, as E U²−w lies in [0,ε]. Combining the estimates bounds the total error beyond the quadratic comparison by 3^(8d+23) a⁴ ε. Finally

    3^(8d+23) r^(2d−2) ≤ 3^(65−34d) ≤ 1/27 < (1−r²)/2.

This gives strictness if ε>0. Otherwise z=G and E U²=w, giving equality. ∎

**Why this fails at degree one.** The fourth-order Taylor term can compete with the leading quadratic gap. In fact for a fixed f of d=1 and A=f₁, the gap in nats equals

    r⁴ [ ε/2 + (w−E A⁴)/12 ] + O_f(r⁶).

The odd-order term vanishes by cube reflection. Thus a single f with E A⁴>w+6ε would refute E5. The coarse constant in the preceding proof cannot exclude this obstruction. For fixed dimension d≥2 the ordinary Taylor expansion already gives a small-r interval for each f. The point of the estimates above is uniformity over dimension and over arbitrarily small positive ε.

**Independent failed approach.** A global quadratic majorant for φ about G gives coefficient K(a)=ln(2/(1+a))/(1−a)² for the Taylor remainder. This follows by integrating the even, radially increasing second derivative along the segment from G to z, bounded by the segment from a to 1. For same-parity levels escaping to infinity, the resulting sufficient test would require aφ′(a)−K(a)a²−φ(a)+φ(b)≥0. As r→0 the expression is (1/2−ln 2+o(1))a², strictly negative. Loss comes from allowing a large pointwise excursion at full energy weight, not from an exhibited counterexample to E5.

**Reference for the norm inequalities.** R. O’Donnell, *Analysis of Boolean Functions*, Cambridge University Press, 2014, chapter 9. The two-point entropy bound used in part A was derived above.

## C. The rectangular Fourier-minor proposal F5

Here are two deterministic sufficient conditions for the top elementary symmetric polynomial. They bypass the failure of an analogous assertion for arbitrary square minors. These arguments require an interval for one set. Both hold for odd moduli beyond the primes, with invertible dilations where needed.

Let A be a length m interval and let B have size n≥m. Write d(x,y) for the shorter circular distance modulo p, s(t)=2 sin(πt/p) and V(C) for the product of s(d(x,y)) over unordered pairs in C. Set Iₖ={0,…,k−1}. By the Vandermonde formula and Cauchy–Binet the unnormalized top coefficient equals

    Zₘ(B)=Σ_{C⊂B, |C|=m} V(C)².

A translation of the row interval only changes column phases. A common pair of inverse dilations of the two index sets leaves all entries unchanged.

**Lemma C1 (labeling criterion).** Suppose B admits a bijection onto Iₙ such that label differences in absolute value across each adjacent cyclic gap do not exceed its length. Then Zₘ(B)≥Zₘ(Iₙ). In particular the conclusion follows if B has a cyclic gap of length at least n−1, or if all cyclic gaps have length at least 2. The first test always succeeds for p>n(n−2).

**Proof.** By summing differences along each of the two arcs, every direct label distance is at most d(x,y). The chord function is increasing through the half-circle, so each Vandermonde dominates its image. Sum over subsets under the bijection. For the large-gap case start numbering in cyclic order just after such a gap. For the minimum-gap case assign the even labels in increasing order followed by the odd labels in decreasing order. Each adjacent label difference including wraparound is at most 2. The automatic test follows by adding the gaps. ∎

**Lemma C2 (positive density, one extra column).** For n=m+1≥4 and p≥4n, Zₘ(B)≥Zₘ(Iₙ) for every B.

**Proof.** The gap criterion covers sets in a semicircle. In its absence all gaps lie between 1 and h=(p−1)/2. On the continuous polytope of such cyclic gaps summing to p, log V(B) is concave. Indeed every term is log(2 sin(πt/p)) of a positive linear sum of gaps strictly below p. A minimum occurs at a vertex. There all but at most one gap are endpoint values. Two gaps of size h would make the sum at least p−1+n−2>p, while no gap of size h would force the sum at most h+n−1<p. Thus one equals h, a second equals p−h−n+2, and the rest equal 1.

Cut across h. This gives two nonempty consecutive clusters. Distances within each match the corresponding interval distances. A crossing pair whose interval label difference is d has directed distance p−h−n+1+d, so the shorter distance is ≥p/2−n+d. Its chord ratio is at least cos(π(n−d)/p)/sin(πd/p)≥1. There is at least one such pair for every d=1,…,n−1, since the cut between clusters lies inside some length-d segment of labels. Multiplying one factor per d and using convexity of log cot on (0,π/4],

    V(B) ≥ V(Iₙ) ∏_{d=1}^{n−1} cot(πd/p) ≥ V(Iₙ) (1+√2)^(n−1).

The geometric mean over all single deletions of V(C)² is V(B)^{2(n−2)/n}, since each pair survives n−2 times. For Iₙ let cᵢ denote the product of chords incident to i, so V(Iₙ without i)=V(Iₙ)/cᵢ and the geometric mean of the cᵢ is V(Iₙ)^{2/n}. For 0≤i≤(n−1)/2, the quotient c₀/cᵢ equals the product from j=1 to i of s(n−1−i+j)/s(j). Each factor is ≥1 and at most (n−1−i+j)/j by monotonicity of sinc. Reflection therefore gives max cᵢ/min cᵢ ≤ L = binomial(n−1, floor((n−1)/2)). It follows that

    Zₘ(B) ≥ n V(Iₙ)^{2(n−2)/n} (1+√2)^{2(n−1)(n−2)/n},
    Zₘ(Iₙ) ≤ n V(Iₙ)^{2(n−2)/n} L².

Finally L ≤ 2^{n−2}, by Pascal’s recurrence and induction. Thus L^{n/((n−1)(n−2))} ≤ 2^{n/(n−1)} ≤ 2^{5/4} < 1+√2 for n≥5. For n=4 the required comparison is 3^{2/3}<1+√2. ∎

**Scope.** C1 may fail as a labeling test even at low density. A chain of n−1 consecutive sites forces monotone unit differences for its labels. One remaining point with both incident gaps below n−1 then cannot complete a labeling. C2 addresses one aspect of this issue by comparing geometric and arithmetic means. Concavity of log V alone does not imply concavity of the log of a sum of Vandermonde squares. Neither argument implies the assertion for arbitrary row and column sets or for intermediate elementary symmetric functions.
