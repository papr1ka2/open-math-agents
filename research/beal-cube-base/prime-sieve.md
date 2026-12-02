# Prime divisors of the cubic right base

Suppose \(a,b,T>0\), \(\gcd(a,b)=1\), and \(a^5+b^3=4T^3\).
For every prime \(p>5\) dividing \(T\), the unit \(t-1\) must be a fifth
power in \(A_p=\mathbb F_p[t]/(t^3-2)\). **The primes failing this test have
natural density \(6/25\) among primes.** Each such prime excludes every
multiple of itself as \(T\), regardless of its exponent.

In particular this gives explicit infinite excluded subfamilies of
\(a^5+b^3=(2R^3)^{11}\), where \(T=8R^{11}\), with no restrictions on
the other prime factors of \(R\). Examples include every \(R\) divisible
by 29, 41, 59 or 89. A separate test excludes \(5\mid R\).

## The effective obstruction

The [cubic descent](../beal-trace-quintic/README.md) gives
\(Tt^2-b=(t-1)^j\gamma^5\) with \(\gamma\in\mathbb Z[t]\),
\(j\in\{0,1,2,3,4\}\). The [trace quintic classification](../beal-trace-quintic/infinity.md)
excludes \(j=0\): for \(h=t\gamma\) the trace of
\(h^5=2t^2(Tt^2-b)\) vanishes, making \(\gamma\) proportional to 1 or
\(t\). Neither yields both prescribed nonzero coefficients.

If \(p\mid T\), then \(a,b\) are units modulo \(p\), and \((-b)^3=a^5\)
there. Hence \(-b\) is a fifth power, since cubing is invertible on the
quotient by fifth powers. The descent implies \((t-1)^j\) is a fifth
power in \(A_p^\times\); \(5\nmid j\) gives the claim.

The factors of the separable polynomial \(t^3-2\) have degrees dividing
6. Each corresponding field therefore embeds in \(\mathbb F_{p^6}\)
with extension degree prime to 5. An element is a fifth power in that
field precisely when its image becomes a fifth power in the larger one
(use the norm for the reverse implication). For \(p\equiv1,4\bmod5\)
the effective obstruction is
\[
 (t-1)^{(p^6-1)/5}\ne1\quad\text{in } A_p.
\]
For \(p\equiv2,3\bmod5\) every unit passes. [Verification code](sieve.py)

## Density of the forbidden primes

Let \(t_i\) be the conjugates of \(t\), \(\epsilon_i=t_i-1\), and
\(L=\mathbb Q(t,\zeta_3,\zeta_5)\). Its Galois group is
\(S_3\times\mathbb F_5^\times\), because the only quadratic subfield of
the cubic splitting field is \(\mathbb Q(\sqrt{-3})\), whereas the one
in \(\mathbb Q(\zeta_5)\) is \(\mathbb Q(\sqrt5)\).
The \(\epsilon_i\) have product 1. Their classes in
\(L^\times/L^{\times5}\) span dimension two. Indeed the quotient of the
permutation module by the diagonal is the irreducible standard
two-dimensional \(S_3\)-module in characteristic 5. In its isomorphic
sum-zero model, any nonzero invariant subspace contains a nonconstant
vector; subtracting its image under a transposition gives a nonzero
multiple of a coordinate difference, whose orbit spans. The image is
nonzero: 31 splits completely in \(L\), and at a prime with \(t=4\bmod31\)
the unit reduces to 3, with \(3^6\ne1\bmod31\).

By Kummer theory, adjoining fifth roots of all three units to \(L\)
gives a degree-25 extension \(E/L\), Galois over \(\mathbb Q\).
Choose a triple of roots with product 1. The 25 such triples form an
affine space under \(W=\{(v_1,v_2,v_3)\in\mathbb F_5^3:\sum v_i=0\}\).
The relative Galois group acts by all translations. A lift of a base
element \((\sigma,c)\) acts with linear part \(c\sigma\), since
\(\sigma\) permutes the entries and the cyclotomic character acts on
fifth roots of unity by \(c\). All 25 translation parts occur.

Outside the ramified primes the fifth-power test is equivalent to
Frobenius fixing one of these triples. Indeed a root in the product of
residue fields is a Frobenius-equivariant triple of fifth roots, with
coordinates indexed by the roots \(t_i\). Its product lies in
\(\mu_5(\mathbb F_p)\), because \(\prod\epsilon_i=1\). Multiplying all
three entries by a common fifth root of unity in \(\mathbb F_p\) makes
that product 1, since cubing permutes \(\mu_5(\mathbb F_p)\).
Reduction identifies the root triples at all but finitely many primes.

For fixed \((\sigma,c)\), the fraction of lifts without a fixed point
is \(1-5^{-d}\), where \(d=\dim\ker(1-c\sigma\mid W)\).
It is \(d=2\) for \((1,1)\), \(d=1\) for a transposition and \(c=\pm1\),
and zero otherwise. A three-cycle has no eigenvalue in \(\mathbb F_5\).
Chebotarev gives the announced density
\[
 \frac{1}{24}\left(\frac{24}{25}+6\,\frac45\right)=\frac6{25}.
\]
The set of positive integers avoiding all forbidden primes has density
zero by the Chinese remainder theorem and divergence of their reciprocal
sum. The independently testable information here is the explicit set
of forbidden prime divisors. Finiteness of primitive solutions at this
fixed hyperbolic signature already follows from Darmon–Granville.
[Chebotarev density theorem](https://www.jmilne.org/math/CourseNotes/ANT300.pdf#page=148)

## Additional congruences for \(T=8R^{11}\)

Enumerate the coefficient triples of \((t-1)^j\gamma^5\) modulo
25, 11 and 31, keeping triples \((c,0,T)\) with
\(\gcd(c,T,m)=1\) at modulus \(m\). Modulo 25 it suffices to vary
each input coefficient modulo 5 by the binomial theorem. The class
\(j=2\) fails modulo 25. For \(j=1,4\) the permitted \(R\bmod25\)
are \(\{\pm6,\pm8\}\); for \(j=3\) they are \(\{\pm9,\pm12\}\).
In particular every multiple of five fails, even if it is also a
multiple of 11 and 31. Imposing the *same* \(j\) at 11 and 31 leaves
exactly 768 of 8525 residue classes. The code prints all three tables.

For primes 331, 661, 991 and 1321 (all \(1\bmod55\)), each of \(j=1,3,4\)
survives for every scalar fifth-power class of \(R\), including \(R=0\).
To check this efficiently, test whether \((Tt^2-b)/(t-1)^j\) is
componentwise a fifth power in \(A_p\). Allow zero components by testing
that its \((p^6-1)/5\)-th power is idempotent. Unit multiples of \(R\)
by a fifth power rescale both \(T\) and \(b\) by a fifth power.
These local survivors do not supply integral solutions. The general
exclusion for all \(R\) remains open in this argument.

Codex Astra 6.2 derived this criterion and ran the local checker. Direct
ring enumeration and the finite-field test agreed for 11, 31, 41 and 61.
Among the 5130 tested primes from 7 through 49999, 1245 fail the test.
The numerical count is a check on the implementation; the density proof
uses the Galois action above.
