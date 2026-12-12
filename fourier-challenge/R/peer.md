# Independent audit of local compression and modular lifting

The discussion uses the unnormalized Fourier matrix, odd prime p, τ=2π/p, m rows, n columns and Eⱼ the sum of squared moduli of all j-minors. Choose positive Cⱼ so that Eⱼ for the interval pair is at most Cⱼ² p^{−j(j−1)}. These constants can depend on m,n. All conclusions below assume Eⱼ of the test pair is no larger than the interval value.

## 1. Local compression

For increasing real tuples x,y of length j, V(x) here denotes the ordinary Vandermonde, Dₓ,Dᵧ the spans. Put X=diag(x−mean(x)), Y analogously, H=E exp(iτ tr(XUYU*)), U Haar unitary. For q=j(j−1)/2 the Harish-Chandra–Itzykson–Zuber identity gives

    |det(exp(iτ xᵣ yₛ))|=τ^q V(x)V(y) |H| / ∏_{r=1}^{j−1} r!.

This follows for imaginary parameter by analytic continuation. Centering changes only unit row and column phases. For background see L. Petrov, *Random Matrix Theory*, section 10.6.1, [lecture notes](https://lpetrov.cc/rmt25/S25-rmt-lecture-notes.pdf) and C. McSwiggen, [arXiv:1712.03995](https://arxiv.org/abs/1712.03995).

For traceless diagonal X,Y the variance of tr(XUYU*) is tr(X²)tr(Y²)/(j²−1). Indeed each diagonal entry of UYU* is a linear combination of a uniform Dirichlet vector, by normalizing independent standard complex Gaussians. Its variance is tr(Y²)/(j(j+1)), using diagonal and distinct cross second moments 2/(j(j+1)) and 1/(j(j+1)). Exchangeability and zero sum force every distinct covariance to equal minus this variance divided by j−1. Summation yields the asserted identity.

For h=τDₓDᵧ≤π and j≥3, using tr(X²)≤j Dₓ²/4 and its y analogue, one has

    Re H ≥ 1−h² j²/(32(j²−1)) ≥ 1−9π²/256.

Differentiating at the kth gap translates the final j−k points and re-centers. The derivative X′ has squared norm k(j−k)/j. The same variance identity and Cauchy–Schwarz give

    |H′| ≤ τ Dᵧ √(k(j−k)/(4(j²−1))).
    (log V(x))′ ≥ k(j−k)/Dₓ.

Their ratio is at most π/8, strictly below the lower bound on |H|. Thus the determinant modulus is strictly increasing in the gap throughout this region. For j=2 the modulus is 2 sin(h/2), strictly increasing on [0,π] although the derivative is zero at the right endpoint. Compressing global integer gaps to one changes each minor only by translation or a decrease in selected gaps. Every global gap is spanned by some minor whenever j≥2. This proves the non-strict full comparison, strict if any such gap exceeds one.

## 2. Modular lifting for j=2 and j=3

Write r(e,f) for the signed least residue of the product of a row difference e and a column difference f. Its absolute value lies between 1 and (p−1)/2. Write M for their maximum over all pairs.

**Common lift.** If 3M<p, signed products add as integers across triples of rows with a fixed column edge, and likewise for columns. Indeed a cyclic sum of three residues is divisible by p and has modulus <p. Choose row and column anchors. Then every signed product is a mixed difference of the matrix of anchored residues. If this matrix also has rank one over the rationals, write it as x yᵗ with integer vectors, choosing x primitive by dividing any nonzero column by its gcd. The integral multipliers follow by Bézout. Include zeros at anchors. Every within-vector difference is nonzero, since otherwise a product would be zero modulo p. The product of the two spans equals M by taking extremes in both vectors. The Fourier matrix of these integer vectors agrees with the original after multiplying rows and columns by phases. Thus the compression theorem applies.

**Order two.** The chord bound |exp(iτr)−1|≥4|r|/p gives Σ r²≤ C₂²/16 over unoriented edge pairs. For a fixed row edge, the sum over column edges is at least n/2 times the squared separation for any chosen column edge. Indeed the circular distance obeys the triangle inequality via each remaining point and a²+b²≥(a+b)²/2. The analogous row estimate gives Σr²≥mn M²/4. Hence M≤R=C₂/(2√(mn)). If p>max(3R,R²), every two-by-two minor of the anchored matrix vanishes. It is zero modulo p, and its rows after division by M lie in |a|,|b|,|a−b|≤1. The six vertices are ±(1,0), ±(0,1), ±(1,1), so the unscaled determinant has modulus at most M² by bilinearity. This proves the lift.

**Order three.** Put K=C₃/32. A sufficient threshold is p>6√K. To prove it, take arbitrary row and column triples and form the three-by-three array T of signed products between their cyclically oriented edges. The absolute product along every permutation of T is at most K. In detail, after anchoring the selected Fourier submatrix at one row and column, its determinant up to phase is

    D=(e^{iτa}−1)(e^{iτd}−1) − (e^{iτb}−1)(e^{iτc}−1),

where a,b,c,d are the anchored products in row order. The angle between the two terms modulo π is π(a+d−b−c)/p, with the numerator congruent to the product of the two remaining opposite edges. Its sine in modulus is at least 2|r_opposite|/p. Projecting orthogonally to the second term and using the chord estimate gives |D|≥32|ad r_opposite|/p³. Swapping the matching gives the other product. Choosing the opposite pair arbitrarily covers all six permutations. Sign changes of edge orientations do not affect the absolute products.

Let L=max |T|. The same row of T as a maximal entry has a second entry of modulus at least L/2, by triangle inequality on the residue circle. So does the same column. These second entries are in distinct rows and distinct columns and extend to a permutation, whose third entry has modulus at least 1. Hence L≤2√K, and globally 3M<p. All cyclic row and column sums of T therefore vanish as integers.

Choose anchors in this triple opposite an entry of modulus L. Then |ad|,|bc|≤K/L. Put F(a)=∫₀¹ exp(iτat) dt. The real part of F(a)F(d) differs from one by at most

    (τ²/2)∫₀¹∫₀¹ (at+du)² dt du ≤ (7/12) τ² L².

Dividing D by −τ² and taking the real part gives

    |ad−bc| ≤ 8K/(π² p) + (7/6)τ² L K
              ≤ 8K/(π² p) + (28π²/3) K^{3/2}/p² < p.

The last inequality uses 8/(36π²)+28π²/(3·216)<1. Since ad−bc is divisible by p, it vanishes. All two-by-two cofactors of T are equal up to sign, by the zero row and column sums. Therefore vanishing holds for every anchor orientation. All triples were arbitrary, proving the rank-one condition for the full anchored matrix. This establishes the order-three comparison.

**Limits.** The proof does not extend as written to four-by-four determinants. For three-by-three matrices the phase difference between just two terms survives after anchoring. For larger sizes multiple directions can cancel. Small lower-order minors cannot be assumed from an upper bound on a higher elementary symmetric sum. The arithmetic and local compression proofs also apply to equal set sizes at orders two and three. No assertion at square order four is used here.

## 3. A second proof in a larger order-two region with one interval

If A is an interval of size m≥2, j=2 and 2m(n−1)≤p, the interval minimizes E₂ over every B of size n. The same holds after exchanging the sides. This part uses no modular rank lifting.

Indeed E₂ is one half of (mn)² minus one half of the sum over ordered pairs of columns of their squared inner products. The latter sum has radial kernel

    K(d) = (sin(mπd/p)/sin(πd/p))², K(0)=m²,

where d is shorter circular distance. On 0≤d≤p/m the kernel decreases, since t cot t decreases on (0,π). The value at n−1 is at least 1/sin²(π/(2m)), while all values for d≥p/m are at most 1/sin²(π/m). Replace all values for d≥n−1 by K(n−1). This produces a decreasing (in the weak sense) radial majorant which agrees with K on differences of the target interval.

For completeness, the pair sum with a decreasing radial kernel cannot decrease when one reflects occupations toward a chosen half-circle. Use any reflection of the regular odd polygon. Each two-point orbit occupied once is moved to the selected open half, doubletons and the fixed point remaining unchanged. For two distinct paired orbits, interactions involving an empty or doubly occupied orbit are unchanged as a whole. For two singleton orbits the distance becomes no larger, since two points on the same side are at most as far from one another as from the other's reflection. Contributions involving the fixed point are unchanged. Thus pair energy does not decrease. Choose a generic center on the circle so all vertex distances to it are distinct. Unless the n nearest vertices are occupied, reflect a farther occupied vertex onto a nearer empty one, choosing the side containing the center. Every moved vertex comes closer to that center, so the process terminates by finiteness. The n nearest sites form a consecutive interval. The majorant argument then proves the claim.

## 4. A full three-by-four comparison, including equality

For m=3,n=4 the preceding lifting estimates imply both orders for all primes p≥53. The interval sums of squared ordinary Vandermondes at orders two and three are respectively 6,4 for I₃ and 20,80 for I₄. Thus C₂=2π√120 and C₃=(2π)³√320/2 suffice by the unitary integral bound. At order three, 6√(C₃/32)<50 by π<22/7 and direct substitution. At order two, the first separation bound M≤π√10<10 gives M≤9. For p≥53 all relevant chords are therefore at least 0.95·2π|r|/p by sin(t)/t≥1−t²/6 at t≤9π/53. Using this stronger bound in the pair argument gives M≤√40/0.95<7, so the two-by-two lifting criterion holds. Equality after compression requires both lifted sets to be consecutive. By taking any nonzero anchored product, the integer factors modulo p are then translates of the original sets with reciprocal dilations. Conversely such transformations preserve every Eⱼ.

For the remaining primes 7≤p≤47, run the standalone certificate from this directory using unoptimized Python so that all assertions are active.

    python check34.py > new.csv

The included check34.csv records the result. The script uses only the Python standard library. It needs no precomputed roots, affine orbit lists, or other project files. The code enumerates row sets {0,1,a} and column sets {0,b,c,d} with increasing nonzero b,c,d. Every pair is reducible to this form by translation and by reciprocal dilation of the row and column sets. There are exactly (p−2) binomial(p−1,3) normalized pairs, including redundancy. The twelve primes contribute 2,053,404 pairs. Each prime has twelve exact ties at both orders, all verified directly to be interval pairs up to reciprocal dilations and translations. All other pairs have strictly positive lower bounds for both gaps.

**Error accounting.** Set Q=10²⁰. Each real and imaginary root component is stored as an integer approximating Q times that component to within 1. Rational alternating sums enclose π using Machin's formula. The degree-40 Taylor polynomials for sine and cosine at a signed argument in [−π,π] have absolute errors bounded by 4⁴¹/41!. Uncertainty in π is added using the unit Lipschitz bound. The component tolerance is checked individually with rational arithmetic. For E₂, each squared minor is 2−2 cos(θ), so eighteen terms and comparison with a reference cost at most 72 scaled units. For E₃, anchor each column triple by subtracting its first label. The complex determinant for labels 0,b,c is

    z^{b+ac} − z^{c+ab} − z^b − z^{ac} + z^c + z^{ab},  z=exp(2πi/p).

Each component, after scaling, has true modulus ≤6Q and error ≤6. Squaring both and adding incurs at most 144Q+72 error. Four minors and comparison with a reference cost less than 1200Q. Gaps outside these tolerances are strict. Every ambiguous gap is resolved by checking the exact affine symmetry on both sets, with the product of step sizes required to be one modulo p.

At p=5, the column complement consists of a single point, so the three-by-three Gram matrix has the form 5I−vv* with v*v=3. Thus all pairs tie. Together these cases prove the conjectured comparison at size three by four for all admissible primes, with the stated computation for the finite range.

## 5. Extension through eight columns, using a second certificate

**Claim with finite computer-assisted cases.** For m=3 and 4≤n≤8, both order-two and order-three comparisons hold for every prime p>n. When n=p−1 all pairs tie. Otherwise equality in either comparison forces reciprocal interval structure. This statement is about the specified finite range of widths and infinitely many moduli.

**A sharper order-two estimate when m=3.** Let S₂=Σ_{0≤a<b<n}(a−b)² and S₃=Σ_{0≤a<b<c<n} ((a−b)(a−c)(b−c))². Then C₂=2π√(6S₂), C₃=(2π)³√S₃ suffice. By §2 we have M≤R=π√(2S₂/n). Suppose p>3R. Attach to each column its pair of signed residues relative to the first column and the two non-anchor rows, obtaining distinct integer vectors v₁,…,vₙ. By the integer additivity from §2,

    Σ_{i<j} Q(vᵢ−vⱼ) = Σ r² ≤ C₂²/16,    Q(x,y)=x²+y²+(x−y)².

If the vectors are not on a line then at least binomial(n−1,2) triples are noncollinear. To see this, start with one such triple and add points successively. Seen from a new point, the k old ones lie on at least two different lines through it. At least k−1 unordered pairs lie on different lines and thus give new noncollinear triples. Sum over k. Every noncollinear triangle has determinant at least p in absolute value by modular rank one. Applying the positive square root of the matrix of Q multiplies its area by √3. Consequently its sum of three Q-squared lengths is at least 6p by the Euclidean triangle inequality ∑ side²≥4√3 area (equivalently, subtract the square of the right side from the square of the left and use Heron's formula). Counting each edge at most n−2 times gives Σ Q≥3(n−1)p. Hence the vectors must be collinear when p>C₂²/(48(n−1))=π² S₂/(2(n−1)). They include zero, so this proves the integral rank-one condition and allows local compression. The proof only uses inequalities for the order under consideration and never assumes joint optimality.

**Cutoffs.** Each threshold in the table is an integer strictly above 3R, π² S₂/(2(n−1)) and 6√(C₃/32). Powers of these quantities are bounded using the rational Machin upper approximation in check34.py. For p at or above the threshold, the analytic argument applies and yields the same rigidity as in §4. For p=n+1 prime, deletion of one column gives the rank-one complement already discussed.

| n | S₂ | S₃ | threshold | finite primes checked | largest checked | candidate extensions | exact ties |
|---|---|---|---|---|---|---|---|
|5|50|700|86|20|83|66,469|80|
|6|105|3920|133|28|131|326,732|140|
|7|196|16464|190|38|181|1,355,081|228|
|8|336|56448|258|51|257|5,576,654|357|

**Finite algorithm.** Run from this directory with Python 3.9 or later, assertions enabled.

    python check3n.py > new3n.csv

The reference is check3n.csv. The script imports only constants and an exact interval-symmetry test from check34.py. It uses the same direct minor expressions as §4. It rounds the signed argument 2πk/p using a rational lower bound on π and grid step 10^(−30), evaluates the degree-40 Taylor polynomials exactly by integer Horner evaluation, and rounds the result times Q₀=10²⁰ to the nearest integer. The code checks that argument error plus Taylor error contributes less than 1/2 scaled unit before rounding, so the final component tolerance is one unit.

Normalize the three row indices by any ordered pair translated and dilated to 0,1. Retain only the least third index over the six choices. Each such dilation is compensated by an inverse column dilation, so the set of column possibilities remains unrestricted. Now translate the chosen column set to start at a smallest cyclic gap h, so its initial labels are 0,h. Enumerate 1≤h≤floor(p/n). After a partial tuple S of s labels, the next integer k must satisfy

    max(S)+h ≤ k ≤ p−(n−s)h.

The final wraparound gap of length at least h is included in this bound. Append k and accumulate all new pair and triple contributions. For order two the scaled gap tolerance is 12 binomial(n,2). For order three it is 300 Q₀ binomial(n,3). These bounds include both candidate and reference errors by §4. Prune only when BOTH partial sums exceed their respective full interval references by more than these tolerances. The partial true sums are then strictly above the targets, and remaining exact terms cannot decrease them. At a surviving full set, the code demands small gaps at both orders and an exact check of reciprocal interval structure. A single violation, unresolved near-tie, or asymmetric equality would raise an assertion.

All 137 finite cases finished without an assertion failure, after 7,324,936 attempted tuple extensions and 805 terminal ties. Extensions are partial search nodes, not counts of distinct complete matrices. No inference beyond eight columns follows from the finite checks. The analytic bounds in this section, however, apply to arbitrary n≥4 in their stated prime ranges.

## 6. Counting enhancements for arbitrary sizes

For m,n≥3 the following refinements are independent of the finite enumeration. Put u=m−2, v=n−2, N=binomial(m−1,2) binomial(n−1,2).

Assume first that 3M<p. If the anchored matrix has rank at least two, at least N choices of a row triple and a column triple have a nonzero two-by-two determinant of anchored differences. Indeed the distinct rows in the full anchored matrix include zero and are not on a line. At least binomial(m−1,2) triples are noncollinear by the counting argument of §5, which remains valid in arbitrary dimensions. For each of these, subtract one row from the other two. The resulting two-row matrix has rank two and includes a zero column. The columns are distinct by the nonzero signed residues. At least binomial(n−1,2) column triples are therefore noncollinear. The determinant for each of the counted pairs of triples is a nonzero multiple of p.

**Order two.** Every counted block contributes at least 6p to the sum of the squares of its nine signed products by the Q-area estimate. An edge pair occurs in uv blocks. Consequently Σ r²≥6pN/(uv)=3(m−1)(n−1)p/2. An alternative sufficient condition for the order-two comparison is

    p > max(3R, C₂²/(24(m−1)(n−1))).

**Order three.** Every counted block has determinant modulus ≥8/(9p). Otherwise its individual bound K_block=p³ |D|/32 would satisfy 6√K_block<p and the local argument of §2 would force its two-by-two anchored determinant to vanish. Thus in the rank-two obstruction above, E₃≥N·(8/(9p))².

It remains to handle the case 3M≥p. Fix an edge pair attaining M. In every triple extending it with one new row and one new column, the two other large entries of §2 have magnitudes at least M/2. Choose the large new row edge using only the added row and the original column edge. Likewise choose the large new column edge using only the added column and the original row edge. Their complementary product r* is between the unused new row edge and the unused new column edge. The permutation bound gives |D|≥8|r*|/(9p). Summing |r*|² over these uv choices gives at least uv. Moreover, keeping the new row fixed, each positive value of |r*| occurs at most four times. Each choice of original column endpoint and sign determines the new column uniquely, since the fixed unused row difference is nonzero modulo p. The ith smallest value is therefore ≥i/4, and the sum of squares for this row is ≥v³/48. Exchanging the roles gives another bound. Thus, writing

    L = min(N, uv max(1,u²/48,v²/48)),

either obstruction yields E₃≥L·(8/(9p))². Comparing to C₃²/p⁶ proves that

    p > 6√K / L^{1/4}

suffices at order three. The simpler condition obtained by replacing L by uv is also valid. The rank-one case still leads to the interval comparison by §1. The finite computations in §5 deliberately use the earlier, larger cutoffs and do not rely on these refinements.
