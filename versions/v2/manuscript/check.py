"""Exact boundary counts for the nonconstant mirror patterns of Conjecture 5.3."""
from itertools import product
from collections import Counter


def polynomial(signs):
    p = q = [1]
    for s in signs:
        r = q + [0] * (len(p) + 1 - len(q))
        for j, v in enumerate(p):
            r[j + 1] += s * v
        p, q = q, r
    return q


def solutions(columns, target):
    # Reduce columns, retaining the combination giving each pivot.
    basis = {}
    kernel = []
    for j, v in enumerate(columns):
        mask = 1 << j
        while v and v.bit_length() in basis:
            w, u = basis[v.bit_length()]
            v ^= w
            mask ^= u
        if v:
            basis[v.bit_length()] = v, mask
        else:
            kernel.append(mask)
    x = 0
    while target:
        if target.bit_length() not in basis:
            return
        w, u = basis[target.bit_length()]
        target ^= w
        x ^= u
    for bits in product((0, 1), repeat=len(kernel)):
        y = x
        for bit, vector in zip(bits, kernel):
            if bit:
                y ^= vector
        yield y


def expected_pairs(K, label):
    counts = Counter()
    for e, d in product((-1, 1), repeat=2):
        if label == "000":
            key = (4*e, 4, d, d)
        elif label == "010":
            key = (0, 2*d, e, -e)
        elif label == "110":
            key = (2*e, 2*d, -e*d, -e*d)
        else:
            continue
        counts[key] = 2**(K-3)
    return counts


def counts(K, a, b, c):
    h = 2**(K-1)-1
    def word(mask):
        left = [1-2*((mask >> i) & 1) for i in range(h)]
        right = []
        for j, sign in enumerate(left, 1):
            d = a ^ (b and j % 4 in (1, 2)) ^ (c and j % 8 in (2, 3, 4, 5))
            right.append(-sign if d ^ (j == h) else sign)
        return left + right[::-1]

    def rows(mask):
        p = polynomial(word(mask))
        assert [v % 4 for v in p[:4]] == [1, 2*a, 2*b, 2*c]
        assert all(v % 4 == 0 for v in p[4:])
        return sum(((v // 4) % 2) << i for i, v in enumerate(p[4:]))

    origin = rows(0)
    columns = [origin ^ rows(1 << j) for j in range(h)]
    total = 0
    low = Counter()
    endpoints = Counter()
    for mask in solutions(columns, origin):
        total += 1
        p = polynomial(word(mask))
        assert all(v % 8 == 0 for v in p[4:])
        if not any(p[4:]):
            low[tuple(p[:4])] += 1
            s = word(mask)
            endpoints[p[1], p[2], s[0], s[-1]] += 1
    assert endpoints == expected_pairs(K, f"{a}{b}{c}")
    return total, low


direct = Counter()
for s in product((-1, 1), repeat=14):
    p = polynomial(s)
    if not any(p[4:]):
        assert p[3] == 0
        if p[2]:
            direct[p[1], p[2], s[0], s[-1]] += 1
assert direct == sum((expected_pairs(4, label) for label in ("000", "010", "110")), Counter())
print("All 16384 words at K=4:", sum(direct.values()), "quadratic, 0 cubic")

for K in (4, 5, 6):
    for a, b, c in product((0, 1), repeat=3):
        if not (b or c):
            continue
        total, low = counts(K, a, b, c)
        print(K, f"{a}{b}{c}", total, sum(low.values()), dict(low))
        assert all(v[2] and not v[3] for v in low)
        assert sum(low.values()) == (0 if c else 2**(K-1))
        expected = {} if c else {
            (1, linear, quadratic, 0): 2**(K-2-a)
            for linear in ((-2, 2) if a else (0,))
            for quadratic in (-2, 2)
        }
        assert low == expected
