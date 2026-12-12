# A uniform two-set theorem for the second coefficient

The proof below refines the planar argument in the review notes. It uses only elementary linear algebra and the volumes of simplices. The constant is a convenient sufficient value, with no optimality claim.

## Statement

Let p be a prime, let 2 ≤ m < n < p, and put N = mn. For subsets A and B of the prime field of sizes m and n, write M = (ζ^(ab)) with ζ = exp(2πi/p). Write Q(A,B) for the sum of squared moduli of all 2 by 2 minors of M. Equivalently Q = e₂(MM*). Write Iₛ = {0,…,s−1}. If

    p ≥ 11 N²,

then Q(A,B) ≥ Q(Iₘ,Iₙ). Equality holds precisely for translates of u Iₘ and u⁻¹ Iₙ with u ≠ 0 in the prime field.

## 1. Control every mixed difference

Assume Q(A,B) ≤ Q(Iₘ,Iₙ). Put

    D = π² N (m²−1)(n²−1) / 36 < (π/6)² N³.

Write c(s) = |1−ζ^s| and denote by [s] the centered representative of s modulo p. For d=a−a′ and e=b−b′ the corresponding minor has modulus c(de). Each unordered pair of rows and each unordered pair of columns is counted once. The inequality c(s) ≤ 2π|s|/p for integer s and the identity

    Σ_{0≤i<j<k} (j−i)² = k²(k²−1)/12

therefore imply Q ≤ ND/p².

For arbitrary anchors x∈A and y∈B, write

    de = (a−x)(b−y) − (a′−x)(b−y) − (a−x)(b′−y) + (a′−x)(b′−y).

Subadditivity and evenness of c, followed by Cauchy–Schwarz, bound c(de)² by four times the sum of the four squared chords. On summing over x,y, each of the four sums is bounded by Q, since its nonzero terms form a subset of the unordered pair pairs. Thus

    N c(de)² ≤ 16Q.

Using c(s) ≥ 4|[s]|/p gives |[de]| ≤ √D for every pair of differences, even when one vanishes.

## 2. A low-rank matrix of centered products

Fix origins a₀∈A and b₀∈B and form R with entries [(aᵢ−a₀)(bⱼ−b₀)]. It has a zero row and column, rank one over the prime field, and distinct rows and columns since each nonzero coordinate is invertible over that field. Let r denote its rank over the rationals. In particular 1 ≤ r ≤ m−1.

Every mixed difference

    Rᵢⱼ − Rᵢ′ⱼ − Rᵢⱼ′ + Rᵢ′ⱼ′

has size at most 4√D < p/2 by the assumed threshold. Hence this integer is the centered representative of (aᵢ−aᵢ′)(bⱼ−bⱼ′) and its size is at most √D.

We will repeatedly use one divisibility fact. If an integer s by s matrix has rank at most one modulo p, then p^(s−1) divides its determinant. For nonzero rank, choose a nonzero pivot row modulo p and subtract suitable integer multiples from the other rows, making them divisible by p. In rank zero the conclusion is immediate.

If r≥4, a nonsingular 4 by 4 submatrix has determinant at least p³ in modulus. Hadamard's inequality bounds it above by 16 D² < 16 N⁶, contradicting p≥11 N². It remains to rule out ranks two and three.

## 3. A volume inequality for ranks two and three

Factor R = U Vᵀ over the rationals with both factors of column rank r. Denote their rows by uᵢ and vⱼ in r-dimensional Euclidean space. These are distinct within each family. A zero row of R forces the corresponding row of U to be zero since V has full column rank. The same holds for V. Both families thus affinely span their space.

Choose r differences from U's rows, not necessarily based at a common point, whose absolute determinant Δ_U is largest. It is positive and the chosen differences form a basis. In this basis each coordinate of every row difference has absolute value at most one, by Cramer's rule and maximality. Hence the coordinate range of each axis across the row points is at most one. The convex hull of the uᵢ has volume ≤Δ_U, since it lies in a translated unit box in that basis. Similarly the vⱼ hull has volume ≤Δ_V.

Let X and Y be the r by r matrices with the chosen differences as rows. Then each entry of XYᵀ is a mixed difference of R, so

    Δ_U Δ_V = |det(XYᵀ)| ≤ r^(r/2) D^(r/2).

Next, triangulate each convex hull using all the given points as vertices. Such a triangulation can be obtained by first triangulating the hull vertices and then inserting remaining points one by one. Insert a point in the relative interior of its minimal face by subdividing every incident simplex along that face. No existing vertex is removed. The number of maximal simplices is at least m−r and n−r, respectively. Indeed the facet adjacency graph is connected by taking generic segments through the interior of the hull, avoiding faces of codimension two. Traversing a spanning tree, the first simplex supplies r+1 vertices and each subsequent simplex adds at most one.

Choose any simplex from each triangulation. If X′ and Y′ are the two edge matrices from one vertex in each simplex, then X′(Y′)ᵀ is an integer matrix of mixed differences of R, of rank at most one modulo p. This follows by reducing each entry to a product of the corresponding row and column differences. Its determinant is nonzero since both simplices are nondegenerate. Its modulus is the product of their volumes multiplied by (r!)², and by divisibility it is at least p^(r−1).

Sum over every pair of simplices. Volumes add within each triangulation. It follows that

    (m−r)(n−r) p^(r−1)
    ≤ (r!)² vol(conv U) vol(conv V)
    ≤ (r!)² r^(r/2) D^(r/2).

## 4. Constants and rigidity

For r=2, one has m≥3 and n≥4. For integers k≥3 the ratio (k²−1)/(k(k−2)) is decreasing, since its excess over one is 1/k + 1/(k−2) + 1/(k(k−2)). Thus the product of the ratios for m,n is at most (8/3)(15/8)=5. The volume inequality becomes

    p ≤ 8D / ((m−2)(n−2)) ≤ (40π²/36) N² < 11 N².

For r=3, one has m≥4, n≥5 and (m−3)(n−3)≥N/10. Since 3√3<6, (π/6)³<1/6 and √N≥√20>4, we obtain

    p² ≤ 36·3√3 D^(3/2) / ((m−3)(n−3)) < 360 N^(7/2) < 90 N⁴.

Both are contradictions. Necessarily r=1.

Extract a primitive integer vector u spanning the column line of R. Every column is an integer multiple of u by Bézout's identity, so R=uvᵀ with integer vectors u and v. Distinctness of rows and columns implies distinct coordinates in each factor. Reorder both increasingly. For each pair of indices i>i′ and j>j′,

    (i−i′)(j−j′) ≤ (uᵢ−uᵢ′)(vⱼ−vⱼ′) ≤ √D < p/2.

Here the upper bound follows from the mixed differences, not from an assumed bound on the factors. Strict increase of 2 sin(πx/p) on this range proves the inequality term by term. Equality requires every consecutive gap of u and v to be one. Comparing the two nonzero factorizations of R modulo p shows u is a scalar multiple of the original centered row indices and v is the inverse scalar multiple of the centered column indices. This proves the asserted characterization. Conversely translations act by unit phases and reciprocal scalings preserve products, so all listed examples attain equality.

## Scope

This comparison controls the second elementary symmetric function only. The argument uses an upper bound on Q from a hypothetical improvement at order two. An improvement at some higher order need not make Q small, so the proof cannot be invoked for that case without an additional argument.

## 5. An inductive improvement for larger sets

The same comparison and equality classification hold under the alternative hypothesis

    p ≥ 100 (mn)^(3/2).

For this statement we include m=n≥2, but still compare only the second coefficient. This avoids a boundary problem when removing a column. The two sufficient thresholds may be combined by taking their minimum for m<n.

Induct on m+n, always transposing to get m≤n. If m=n=2 the result is the direct centered chord comparison. For larger pairs n≥3. Suppose again that Q(A,B) ≤ Q(Iₘ,Iₙ). Deleting any one column b leaves sizes m and n−1, to which the induction hypothesis applies since their product is smaller. Consequently the contribution Q_b of all terms involving b is bounded by

    Q_b = Q(A,B)−Q(A,B∖{b})
        ≤ Q(Iₘ,Iₙ)−Q(Iₘ,Iₙ₋₁)
        ≤ (4π²/p²) [m²(m²−1)/12] [(n−1)n(2n−1)/6]
        ≤ π² m⁴ n³ / (9p²).

This uses deletion of the endpoint n−1 only in the interval comparator. In the four-chord estimate of §1, summing over anchors x,y at fixed a,a′,b,b′, each of the four sums is bounded by either Q_b or Q_b′. Replace Q in that estimate by the displayed bound. It follows that |[de]|² ≤ D′ with

    D′ = π² m³n²/9 = (π²/9) N² m ≤ (11/10) N^(5/2).

Since p>8√D′, all mixed differences used in §2 have size at most √D′. If r≥6, the same argument with one nonsingular 6 by 6 minor gives p⁵ ≤ 6³ (D′)³ < 300 N^(15/2), which contradicts the threshold.

For r=2,3,4,5 the triangulation argument of §3 works in exactly the same way in r dimensions. The rows of each factor contain the origin, so m,n≥r+1 and (m−r)(n−r)≥N/(r+1)². Therefore

    p^(r−1) ≤ C_r N^(5r/4−1),
    C_r = (r+1)² (r!)² r^(r/2) (11/10)^(r/2).

The exponent is at most 3(r−1)/2 for all these r. The constants satisfy C₂<80, C₃<3500, C₄<280000, C₅<40000000, each less than 100^(r−1). This is impossible, leaving rank one. The final argument of §4 now applies without change and proves the inductive claim.
