"""Check the exact coordinate identities of infinity.md."""
from fractions import Fraction as Q
from math import comb


def F(t):
    return 300*t**5 - 600*t**3 + 540*t**2 - 180*t + 21


def reciprocal_chart(x):
    return 75*x - 150*x**3 + 135*x**4 - 45*x**5 + 5*x**6


# Six distinct evaluations certify the polynomial discriminant identity
# after clearing the denominator (degree at most five).
for t in map(Q, [-3, -2, -1, 0, 2, 3]):
    n = (-1 + 5*t - 5*t*t)/(5*(1-t))
    disc = t*t - 4*t**3 - 4*n - 27*n*n + 18*t*n
    assert 75*(1-t)**2*disc == -F(t)

assert F(1) == 81 and F(Q(1, 3)) == Q(1, 81)
# Seven evaluations certify the reciprocal-chart polynomial (degree six).
for x in map(Q, range(1, 8)):
    assert x**6*(F(1/x)-1)/4 == reciprocal_chart(x)


def fifth_trace(a, b, c):
    # Direct multinomial expansion, Tr(t^m) zero unless 3 divides m.
    terms = []
    for i in range(6):
        for j in range(6-i):
            k = 5-i-j
            power = j+2*k
            if power % 3 == 0:
                terms.append(3*comb(5, i)*comb(5-i, j)*a**i*b**j*c**k*2**(power//3))
    return sum(terms)


for a in range(6):
    for b in range(6):
        assert fifth_trace(a, b, 0) == 3*a*a*(a**3+20*b**3)
        assert fifth_trace(a, 0, b) == 3*a*a*(a**3+40*b**3)
        assert fifth_trace(0, a, b) == 30*a*b*(2*a**3+4*b**3)
print("Verified chart, discriminant, centered points and trace identities.")
