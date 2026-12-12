# Supplement. A conditional many-body entropy consequence of F5

This is a deduction from the rectangular Fourier hypothesis, conditional on the stated instances. The scalar integral and deduction are proved below. No priority is asserted for the transform.

Let K=p⁻¹MM* for the rectangular Fourier submatrix M with row set A and column set B, of sizes m<n<p. Let K₀ be its interval counterpart. These positive contractions arise by compressing an orthogonal projection. For eigenvalues λᵢ of K define

    S_q(K) = Σᵢ log[λᵢ^q + (1−λᵢ)^q] / (1−q),      0<q<1.

This is the Rényi entropy in nats of independent binary occupations with parameters λᵢ. In the free-fermion interpretation it uses the many-body spectrum. It differs from the entropy obtained by normalizing K to trace one. For related Gaussian-state background see [Phys. Rev. B 99, 045155 (2019)](https://doi.org/10.1103/PhysRevB.99.045155).

**Proposition.** Suppose m+n≠p. If F5 holds for the specified sizes and the complementary column sizes (interchanging rows and columns as necessary), then S_q(K)≥S_q(K₀) for 0<q<1, and also at q=1 by continuity.

**Proof.** The elementary symmetric polynomial comparisons imply det(uI+K)≥det(uI+K₀) for u>0 by expansion in powers of u. The complementary columns give I−K, so the same holds with K and K₀ complemented. If p−n<m, transposition and padding with zero eigenvalues give the comparison. If p−n=1, the nonzero eigenvalue is fixed. The excluded case p−n=m would call for a square comparison.

For the scalar step define a positive finite measure on (0,∞) by

    μ_q((0,t]) = arg[1 + (t/(1+t))^q exp(iπq)] / π.

The argument is principal. It increases because arg(1+v exp(iπq)) has derivative sin(πq)/|1+v exp(iπq)|² in v. The total mass is q/2 and the cumulative mass at t near zero is O_q(t^q). For 0≤x≤1 we have

    log[x^q+(1−x)^q] = ∫ log[(u+x)(u+1−x)/(u(u+1))] dμ_q(u).

To verify the identity, continue into Im z>0 using principal powers and logs, with the log on the right split into a sum of logs. The arguments of z and 1−z differ by less than π, since z/(1−z) lies in the upper half-plane and the difference is in (0,2π). Thus z^q+(1−z)^q avoids the nonpositive real axis. Both analytic expressions have bounded imaginary part. The integral converges locally uniformly since |log u| is integrable near zero against μ_q and the integrand decays at infinity. At real z=−t<0 the limiting imaginary parts are both πμ_q((0,t]). They are their negatives at 1+t and vanish on (0,1). This uses dominated convergence for the imaginary part and absence of atoms. The uniqueness of bounded harmonic extensions on the upper half-plane gives equality of imaginary parts everywhere. Equivalently, map to the disk and apply the Poisson formula on growing concentric circles, then dominated convergence. The difference is a real constant. Taking the real boundary values x↓0 gives zero on each side by dominated convergence, using the integrable bound log[1+1/(4u(u+1))]. This proves the scalar identity including both endpoints.

Summing over eigenvalues expresses (1−q)S_q(K) as the integral of

    log det(uI+K) + log det(uI+I−K) − m log[u(u+1)].

Both comparisons apply pointwise, proving the claim. The scalar limit as q increases to one is binary entropy. No claim is made here for q>1 or for a square complementary matrix.
