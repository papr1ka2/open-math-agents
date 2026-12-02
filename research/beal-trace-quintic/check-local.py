"""Independent finite square-class calculation in Z_2[b], b^5 = 2."""

from itertools import product

ONE = (1, 0, 0, 0, 0)


def multiply(a, b):
    result = [0] * 5
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            k = i + j
            result[k % 5] += ai * bj * (2 if k >= 5 else 1)
    return tuple(v % 8 for v in result)


def subset_products(generators):
    classes = [ONE]
    for generator in generators:
        classes += [multiply(a, generator) for a in classes]
    return classes


# Units modulo 8 have odd constant term. A square modulo 8 lifts by
# Hensel, since v_b(8) = 15 > 2 v_b(2) = 10.
squares = {
    multiply(w, w)
    for w in product(range(8), repeat=5)
    if w[0] % 2
}
global_classes = subset_products([
    (-1, 1, 0, 0, 0),
    (-1, 0, 1, 1, 0),
    (1, -1, 1, -1, 1),
])
# 300(1−θ)/b^8 and 300(3/4−θ). Division by b^8 preserves square class.
local_classes = subset_products([
    (45, 30, 75, 30, 30),
    (225, 120, 120, 90, 60),
])
assert [i for i, x in enumerate(local_classes) if x in squares] == [0]
compatible = [(i, j) for i, g in enumerate(global_classes)
              for j, h in enumerate(local_classes) if multiply(g, h) in squares]
assert compatible == [(0, 0), (5, 1)]
print(f"{len(squares)} unit squares modulo 8. Compatible global/local masks: {compatible}")
