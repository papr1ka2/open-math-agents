# Rational points on the genus-two quotient and the trace quintic

Let \(F(T)=300T^5-600T^3+540T^2-180T+21\). The smooth projective curve
\(D:V^2=F(T)\) has exactly five rational points,
\[
 \infty,\quad (1,\pm9),\quad (1/3,\pm1/9).
\]
We use the bound \(\operatorname{rank}J_D(\mathbb Q)\le1\) from
[the descent](rank.gp) and [the local square-class check](check-local.py).
Write \(\eta=dT/V\), \(\xi=T\,dT/V\), \(A=(1,9)\), and \(B=(1/3,1/9)\).
The abelian logarithms of rational degree-zero divisor classes lie on a
common line over \(\mathbb Q_2\). Differences of points within one
smooth residue disc are evaluated by integrating the differential
power series with zero constant term. Normalize \(v_2(2)=1\).

## Integral coordinates

Write \(Y=(V-1)/2\). For integral \(T\), \(F(T)\equiv1\bmod4\), and
\(Y^2+Y=P(T)\) with \(P=(F-1)/4\). Reduction modulo 2 forces \(T\) odd.
Choose the sign of \(V\) so \(V\equiv1\bmod4\). These points lie in the
smooth residue disc containing \(A,B\), since \(2Y+1\) is a unit.

At either \(T_0=1\) or \(1/3\), with \(V_0=9\) or \(1/9\), put
\(u=T-T_0\). Write \(F(T_0+u)=V_0^2+4H(u)\), with
\(H\in u\mathbb Z_2[u]\). The branch of \(1/V\) through \(1/V_0\)
has even nonconstant coefficients: the coefficient of \(H^j\) is
\((-1)^j{2j\choose j}/V_0^{2j+1}\). If \(v_2(u)=k\ge1\), the
integrals from \(T_0\) of \(\eta\) and \(\xi-T_0\eta\) therefore have
valuations \(k\) and \(2k-1\). In the first series every term of degree
\(m\ge2\) has valuation at least \(mk+1-v_2(m)>k\).
In the second the same bound for \(m\ge3\) exceeds \(2k-1\).

For \(B-A\) the valuations in the basis \((\eta,\xi-\eta)\) are
\((1,1)\), since \(v_2(1/3-1)=1\). Replacing the second differential
by \(\xi-\eta/3\) preserves these valuations, as \(v_2(1-1/3)=1\).
Every odd \(T\) is congruent modulo 4 to \(1\) or \(1/3\). If it is
distinct from the corresponding center, then \(k\ge2\) there. The
unequal valuations \(k,2k-1\) preclude proportionality to the logarithm
of \(B-A\). This exhausts integral \(T\).

## The disc at infinity

For \(v_2(T)=-m<0\), the leading term of \(P(T)\) has valuation
\(-5m\), strictly smaller than the others. Thus \(2v_2(Y)=-5m\)
and \(m\) is even. Set \(x=1/T\) and \(w=Y/T^3\). Then
\(v_2(w)=m/2\ge1\) and
\[
 w^2+x^3w=Q(x),\qquad Q(x)=75x-150x^3+135x^4-45x^5+5x^6 .
\]
The origin is the unique infinity of the odd-degree model. Since
\(Q'(0)=75\) is a unit, \(w\) is an integral uniformizer. Substitution
gives \(x=w^2/75+O(w^6)\) in \(\mathbb Z_2[[w]]\). Differentiating,
\[
 \xi=-\frac{dw}{Q'(x)-3x^2w},\qquad \eta=x\xi .
\]
Thus \(\xi=-(1/75+O(w^4))dw\) and
\(\eta=-(w^2/75^2+O(w^6))dw\), with integral error coefficients.
For \(v_2(w)=k\ge1\), integration from infinity gives valuations \(k\)
and \(3k\), respectively: every term of integrated degree \(m\ge5\)
satisfies \(mk-v_2(m)>3k\). Consequently the logarithm of a finite
point minus infinity in the basis \((\eta,\xi-\eta)\) has valuations
\((3k,k)\). This excludes membership in the line through the logarithm
of \(B-A\), ruling out every finite point in this disc.

## Rational points on the trace quintic

Put \(t^3=2\) and \(h=a+bt+ct^2\) with \(a,b,c\in\mathbb Q\).
The projective curve \(\operatorname{Tr}_{\mathbb Q(t)/\mathbb Q}(h^5)=0\)
has exactly the two rational points \([0:1:0]\) and \([0:0:1]\).

Let \(e_1,e_2,e_3\) be the elementary symmetric functions of the three
conjugates of \(h\). We have \(e_1=3a\), \(e_2=3a^2-6bc\), and
\(e_3=N(h)\ne0\) at a projective point. For \(a=0\), Newton's identity
gives \(\operatorname{Tr}(h^5)=-5e_2e_3\), so \(bc=0\). Both resulting
points satisfy the trace condition directly.

If \(a\ne0\), normalize the roots by \(e_1\) and set \(T=e_2/e_1^2\),
\(N=e_3/e_1^3\). Their fifth power sum is
\(1-5T+5T^2+5(1-T)N=0\), excluding \(T=1\) and giving
\(N=(-1+5T-5T^2)/(5(1-T))\).
The discriminant \(\Delta\) of \(X^3-X^2+TX-N\) belongs to
\(-3\mathbb Q^2\): the Vandermonde changes sign under odd permutations,
so belongs to \(\sqrt{-3}\mathbb Q\) in the splitting field of \(t^3-2\).
The cubic discriminant formula gives \(75(1-T)^2\Delta=-F(T)\).
Hence \(F(T)\) is a rational square and the list above forces \(T=1/3\).
It follows that \(bc=0\). According as \(c=0\) or \(b=0\), the trace is
\(3a^2(a^3+20b^3)\) or \(3a^2(a^3+40c^3)\). Neither can vanish with
\(a\ne0\), by the 5-adic valuation.
