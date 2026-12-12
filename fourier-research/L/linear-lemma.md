# An interval theorem for the second coefficient at small time–bandwidth product

This note is independent of the earlier [volume argument](sparse-lemma.md). Here the threshold is linear in the product of the cardinalities. The constant is deliberately loose. The proof uses a classical inverse sumset theorem.

**Theorem.** Let p be prime, 2 ≤ m ≤ n and mn/p ≤ 10⁻⁹. Write ζ = exp(2πi/p), Iₛ={0,…,s−1}. For A,B in the prime field with |A|=m, |B|=n, put M=(ζ^(ab)) and Q(A,B)=e₂(MM*), the sum of the squared moduli of all 2 by 2 minors. Then

    Q(A,B) ≥ Q(Iₘ,Iₙ).

Equality holds exactly for A=x+u Iₘ, B=y+u⁻¹ Iₙ with u≠0. For m=n the statement still compares only order two.

**External results used.** The Cauchy–Davenport inequality gives |X+Y|≥min(p,|X|+|Y|−1) for nonempty subsets of the prime field. The 2.4 theorem of Freiman states that if |X|≤p/35 and |2X|≤2.4|X|−3, then X lies in an arithmetic progression of |2X|−|X|+1 terms. See T. Tao, [An uncertainty principle for cyclic groups of prime order](https://arxiv.org/abs/math/0308286), and T. Schoen, [Multiple set addition in Zp](https://www2.math.ethz.ch/EMIS/journals/INTEGERS/papers/d17/d17.pdf), *Integers* 3 (2003), A17, Theorem 1, respectively. Here kX is the k-fold sumset, distinct from dilation by a scalar.

## 1. Reduction to uniform small chord distances

Put δ=mn/p and c(t)=|1−ζ^t|. Write |t|ₚ for distance to zero in the prime field, in integer units. By expansion,

    Q(A,B) = Σ_{unordered a,a′} Σ_{unordered b,b′} c((a−a′)(b−b′))².

Translations of either set and reciprocal dilations preserve Q. When m=2, normalize A to {0,1}. The formula becomes Q=n²−|Σ_{b∈B} ζ^b|². The maximum modulus is positive, as seen by testing the interval. Project a maximizing sum onto its own direction. Its n summands must have the n largest projections, or a swap would increase the modulus. On a regular p-gon these form consecutive vertices, with a possible tie of the two endpoints resolved by either consecutive choice. This proves the base case with equality.

Induct on m+n from here, allowing equal sizes and transposing if necessary. Suppose m≥3 and Q(A,B)≤Q(Iₘ,Iₙ). The parameter δ decreases under every deletion. By the induction hypothesis, for any fixed a∈A the contribution Qₐ of all terms involving a satisfies

    Qₐ = Q(A,B)−Q(A∖{a},B)
       ≤ Q(Iₘ,Iₙ)−Q(Iₘ₋₁,Iₙ)
       ≤ (4π²/p²) [(m−1)m(2m−1)/6] [n²(n²−1)/12]
       ≤ π² m³ n⁴ /(9p²).

The comparator deletes the last point of the interval. We used c(t)≤2π|t|/p for integer t and Sₛ=Σ_{0≤i<j<s}(i−j)²=s²(s²−1)/12. There is a symmetric column estimate with m,n exchanged.

Define
       
    L_B(d)² = 1 − |Σ_{b∈B} ζ^(db) / n|²
             = (1/(2n²)) Σ_{b,b′∈B} c(d(b−b′))².

It is the squared distance from zero for a translation-invariant pseudometric, since the chord is subadditive and the ℓ² norm obeys the triangle inequality. In particular L_B itself is subadditive and even. The row estimate gives

    Σ_{x∈A} L_B(a−x)² = Qₐ/n² ≤ (π²/9) m δ².

For any a,a′ average L_B(a−a′)≤L_B(a−x)+L_B(a′−x) over x and use Cauchy–Schwarz. The same argument applies to B. Thus

    L_B(d) ≤ 2πδ/3 on D=A−A,     L_A(e) ≤ 2πδ/3 on B−B.               (1)

## 2. A short arithmetic progression for A

For every integer 1≤j≤1024 take h=j floor(1/(4δj)). Then .249≤hδ≤.25. By (1), L_B(d)≤π/6 on hD. Parseval gives Σ_d (1−L_B(d)²)=p/n, so

    |hD| ≤ p / (n(1−π²/36)) < p,

using n≥3. Iterated Cauchy–Davenport on h/j copies of jD now gives

    |jD| ≤ 1 + j |hD| / h ≤ 1 + jm / [.249(1−π²/36)] < 1 + 5.54 jm.     (2)

Some k in {2,4,…,512}, powers of two, satisfies |2kD|≤2.4 |kD|−3. Otherwise, subtracting the fixed point 15/7 of x ↦ 2.4x−3 and iterating nine times gives

    |1024D|−15/7 > 2.4⁹ (|2D|−15/7)
                  ≥ 2.4⁹ (4m−3−15/7)
                  > 5.89·1024m,

by Cauchy–Davenport and m≥3. This contradicts (2). Also |kD|<p/35, since |kD|<1+5.54·512m and p≥10⁹ mn. Apply Freiman to X=kD, obtaining an arithmetic progression of length

    ℓ ≤ 1.4 |X|−2 < 9km.

Normalize the progression to step one by dilating A and reciprocally dilating B. All previous estimates still hold in the normalized coordinates, since they use only differences and products. The interval containing X contains 0. Therefore every element has centered representative of size at most ℓ−1. For any d∈D, all the multiples 0,d,…,kd belong to X since 0∈D. Successive centered representatives differ by exactly the centered representative of d, because 2ℓ < p/2. Thus |d|ₚ≤(ℓ−1)/k <9m. Fixing an origin in A and lifting by centered differences gives an integer realization of A of diameter <9m, since the differences between these lifts have size <18m<p/2.

Further, every integer 1≤s≤m belongs modulo p to X−X=2kD. Indeed, X and X+s lie in a common interval of length ℓ+s, and 2|X|−ℓ≥0.6|X|+2>m since |X|≥k(2m−2)+1. They intersect. It follows from (1) that

    L_B(s) ≤ (4π/3)kδ < 5kδ      for 1≤s≤m.                          (3)

## 3. Almost all of B lies in a short interval

For t≥1 and y in the unit circle written as a real number modulo one, write ‖y‖ for distance to the nearest integer. The elementary estimate

    Jₜ(y) := (1/t) Σ_{s=1}^t sin²(πsy) ≥ (4/81) min(1,t²‖y‖²)         (4)

holds for t=1 by the chord inequality. For t≥2 and ‖y‖≤1/t, retain the first floor(t/2) ≥ t/3 terms, use |sin(πsy)|≥2s‖y‖ there, and sum the squares. For ‖y‖≥1/t, the geometric sum gives |Σ_{s=1}^t exp(2πisy)|≤1/(2‖y‖)≤t/2, so Jₜ≥1/4.

For uniform independent b,b′ in B, (3) gives

    E Jₘ((b−b′)/p) = (1/(2m)) Σ_{s=1}^m L_B(s)² ≤ (25/2) k²δ².

By (4), the probability that |b−b′|ₚ exceeds 2000kn is at most

    (25/2) · (81/4) / 2000² < 10⁻⁴,

because 2000kδ<1. Some fixed anchor b′ therefore gives B₀⊂B of size n₀≥.9999 n in a lifted interval of diameter ≤4000kn.

## 4. The core forces a dense interval in A

For any lifted integer set U write S(U)=Σ_{unordered u,v∈U}(u−v)², so S(Iₛ)=Sₛ. Every pair of differences between the lifts of A and B₀ has product of size at most 36000 k mn ≤ .018432 p. For |x|≤.018432, sin(π|x|) ≥ .999π|x| by the cubic Taylor lower bound. Thus comparison on the core yields

    .999² (4π²/p²) S(A) S(B₀) ≤ Q(A,B) ≤ (4π²/p²) Sₘ Sₙ.

Sorted distinct integers have gaps at least one, so S(B₀)≥Sₙ₀≥.9995 Sₙ. For the last bound, put q=n₀/n≥.9999 and note Sₙ₀/Sₙ=q²(q²−(1−q²)/(n²−1)) with n≥3. Consequently S(A)≤1.004 Sₘ.

Write the lifts of A in increasing order x₁,…,xₘ, with excess gaps gᵢ=xᵢ₊₁−xᵢ−1≥0. Expanding squares and discarding nonnegative quadratic terms gives

    .004 Sₘ ≥ S(A)−Sₘ ≥ m Σ_{i=1}^{m−1} i(m−i) gᵢ.

The coefficient is twice the sum of j−h over h≤i<j. Trim floor(m/8) points off each end of A. Every interior gap index i remaining satisfies i(m−i)≥7m²/64. Hence the sum of the remaining excess gaps is at most .004 Sₘ ·64/(7m³)<.004m.

The trimmed set has size s≥3m/4 and lies in an integer interval of length ≤s+.004m. For each 1≤d≤t=floor(m/2) it and its translate by d intersect in at least s−.004m−d ≥m/5 points. Thus at least m/5 pairs from A realize each such positive distance.

## 5. Eliminate every outlier of B

For e∈B−B, the preceding multiplicities, (1) and (4) give

    (2πδ/3)² ≥ L_A(e)²
             ≥ [4t/(5m)] Jₜ(e/p)
             ≥ (16/1215) min(1,t²|e|ₚ²/p²),

since t≥m/3. Hence t|e|ₚ/p ≤ 19δ and |e|ₚ≤57n. Fix an origin in B and take centered representatives. The lift of B has diameter at most 57n since 114n<p/2. The product of the two diameters is now at most 513mn<p/2.

Sort the lifts of both sets. Each positive gap between indices is at least the index difference. Each product of two such gaps is below p/2, where the chord is strictly increasing. Termwise comparison gives Q(A,B)≥Q(Iₘ,Iₙ). Equality requires every successive gap of each lift to equal one. Undoing translations and the reciprocal dilation proves the claimed equality classification and completes the induction.

## Limits

No primality beyond the cited additive results and invertibility of dilations was used. No argument here controls the higher-order comparison for arbitrary sets, even at this low density. For example, the hypothesis on Q at the start would not follow merely from a hypothetical failure at order three. The theorem concerns the second coefficient, not a pointwise order on the singular values.

## 6. Improvement to p ≥ 100,000 mn

The conclusion, including equality, holds with δ≤10⁻⁵ in place of 10⁻⁹. The proof is a separate induction under that larger threshold. For clarity the precise replacements follow.

1. Keep §1 unchanged. In §2 choose h=j floor(√3/(2πδj)). Then .265 < √3/(2π)−.01024 ≤ hδ ≤ √3/(2π). Hence L_B≤1/√3 on hD. In (2) use |jD|≤1+jm/(.265·2/3)<1+5.67jm. The constant 5.89 in the growth contradiction is unchanged. The Freiman hypothesis still holds since 1+5.67·512m < 10⁵ mn/35 for m,n≥3, and ℓ<9km remains true. The no-wrap check 2ℓ< p/2 follows from 18·512m < 10⁵ mn/2.
2. Put T=ceil(3km/4). All s=1,…,T lie in X−X. In fact 2|X|−ℓ≥.6k(2m−2)+2.6≥.8km+2.6>T, since m≥3. Thus (3) holds for this longer range.
3. Apply §3 with J_T instead of Jₘ. If |b−b′|ₚ>200n then T |b−b′|ₚ/p > 150kδ, with 150kδ ≤.768<1. The exceptional fraction is at most (25/2)·(81/4)/150²=.01125. Obtain B₀ of size at least .988 n in an interval of diameter ≤400n.
4. In §4 the core diameter product is ≤3600mn≤.036p. For |x|≤.036 use sin(π|x|)≥.997π|x|. The bound on Sₙ₀/Sₙ is at least .949 using q≥.988 and n≥3. Consequently S(A)≤Sₘ/(.997²·.949)<1.065 Sₘ. With the same trimming, the sum of remaining excess gaps is ≤.065 Sₘ·64/(7m³)<.05m, since .065·64/84<.05. Therefore each d≤floor(m/2) still has at least m/5 representations among the positive differences.
5. Section 5 applies unchanged. In particular 19δ<1, 114n<p/2 and 513mn<p/2. This proves the claimed improvement.
