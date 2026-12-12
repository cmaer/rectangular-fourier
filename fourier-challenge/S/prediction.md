# S1 · frozen claim
Write z=exp(2 pi i/p) and I_k={0,...,k-1}. For prime p, 2<=k<=p/2,
all k-subsets A,B of Z/p satisfy
|det(z^(ab))_{a in A,b in B}| >= prod_{d=1}^{k-1} (2 sin(pi d/p))^(k-d).
Equality holds exactly when A=x+u I_k, B=y+u^{-1} I_k with u nonzero.
Exploration used p=7,11,13,17,19. Holdout begins at p=23.
Primary tests are the full set of pair orbits at p=23, k=3..6,
and k=4 for primes 29..59. Search for smaller minors or additional equality cases.
Confirm suspicious pairs by arbitrary precision and exact cyclotomic comparison.
Secondary tests may expand ranges as resources allow and search structured examples.
If a counterexample is found, preserve it and shift to explaining its mechanism.
