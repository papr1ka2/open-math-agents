"""Exact local power images for a^5+b^3=4T^3."""
from itertools import product
from math import gcd, isqrt


def multiply(a, b, m):
    x, y, z = a
    u, v, w = b
    return ((x*u+2*y*w+2*z*v) % m, (x*v+y*u+2*z*w) % m,
            (x*w+y*v+z*u) % m)


def images(m):
    fifths = set()
    for a in product(range(5 if m == 25 else m), repeat=3):
        b = multiply(a, a, m)
        fifths.add(multiply(multiply(b, b, m), a, m))
    allowed = []
    for j in range(5):
        allowed.append({t for c, y, t in fifths if y == 0 and gcd(gcd(c,t),m) == 1})
        fifths = {multiply(a, (-1,1,0), m) for a in fifths}
    return allowed


def power(a, n, p):
    result = (1,0,0)
    while n:
        if n % 2:
            result = multiply(result, a, p)
        a = multiply(a, a, p)
        n //= 2
    return result


def forbidden(p):
    """Fifth-power obstruction at a prime p outside 2,3,5."""
    assert p > 5
    if p % 5 not in (1,4):
        return False
    return power((-1,1,0), (p**6-1)//5, p) != (1,0,0)


def field_test(m):
    """Residue representatives r for which the twisted power equation is soluble.

    Unit R is tested up to scalar fifth powers. No division by a component
    of -b+T*t^2 is used, so zero-divisors are included.
    """
    fifth = {pow(x,5,m) for x in range(1,m)}
    reps = []
    todo = set(range(1,m))
    while todo:
        r = min(todo)
        reps.append(r)
        todo.difference_update({r*x%m for x in fifth})
    d = gcd(5,m**6-1)
    # (t-1)^(-1)=1+t+t^2
    result = {}
    for j in [1,3,4]:
        inv = power((1,1,1),j,m)
        allowed = []
        for r in [0]+reps:
            t = 8*pow(r,11,m)%m
            for b in range(1 if t==0 else 0,m):
                v = multiply(inv,(-b,0,t),m)
                z = power(v,(m**6-1)//d,m)
                if multiply(z,z,m) == z:
                    allowed.append(r)
                    break
        result[j] = allowed
    return result


if __name__ == '__main__':
    moduli = (25,11,31)
    local = []
    for m in moduli:
        allowed = images(m)
        rows = [{r for r in range(m) if 8*pow(r,11,m)%m in a} for a in allowed]
        local.append(rows)
        print(m, {j:sorted(rows[j]) for j in range(1,5)})
    assert not local[0][2]
    for p in (11,31,41,61):
        full = images(p)
        fast = field_test(p)
        scalars = {pow(i,5,p) for i in range(1,p)}
        for j,reps in fast.items():
            assert {r*u%p for r in reps for u in scalars} == {
                r for r in range(p) if 8*pow(r,11,p)%p in full[j]}
        assert all((0 not in v)==forbidden(p) for v in fast.values())
    surviving = sum(any(all(r in a[j] for r,a in zip(rs,local)) for j in (1,3,4))
                    for rs in product(*(range(m) for m in moduli)))
    assert surviving == 768
    print('Surviving classes modulo 8525:',surviving)
    for p in (331,661,991,1321):
        for reps in field_test(p).values():
            assert len(reps)==6 and 0 in reps
    primes = [p for p in range(7,50000) if all(p%d for d in range(2,isqrt(p)+1))]
    bad = [p for p in primes if forbidden(p)]
    print('Forbidden primes below 400:',[p for p in bad if p<400])
    print('Forbidden out of tested primes below 50000:',len(bad),len(primes))
