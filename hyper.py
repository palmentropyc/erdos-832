"""Constructions of PROOF.md, section 6 (Lemmas 4 to 6), and exact tests. Vertices are 0..n-1, edges are bit masks."""
from itertools import combinations
from math import comb
import random


class CheckFailed(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise CheckFailed(msg)


def mask(vertices):
    m = 0
    for v in vertices:
        m |= 1 << v
    return m


def matrix_family(M, r, sign=1):
    """Lemma 4: r even, rows 0..a-1, columns a..a+b-1. sign=-1 gives the wrong rule (used as a control)."""
    a, b = len(M), len(M[0])
    F = [mask(S) for S in combinations(range(a), r)]
    F += [mask(S) for S in combinations(range(a, a + b), r)]
    for i in range(2, r - 1, 2):
        for I in combinations(range(a), i):
            prod = []
            for j in range(b):
                p = 1
                for x in I:
                    p *= M[x][j]
                prod.append(p)
            for J in combinations(range(b), r - i):
                q = 1
                for j in J:
                    q *= prod[j]
                if q == sign:
                    F.append(mask(I) | mask(a + j for j in J))
    return F


def average_times_4(n, r):
    """Lemma 5: 4 E(n,r), r even, m = floor(n/2)."""
    m = n // 2
    return comb(n, r) + (-1) ** (r // 2) * comb(m, r // 2) + 2 * (comb(m, r) + comb(n - m, r))


def lift(F, n, order):
    """Lemma 6: add to every member a vertex that precedes all its elements in the given order."""
    pos = {v: i for i, v in enumerate(order)}
    G = set()
    for f in F:
        first = min(pos[v] for v in range(n) if f >> v & 1)
        for x in order[:first]:
            G.add(f | 1 << x)
    return sorted(G)


def every_set_contains_edge(F, n, r):
    """True if every (r+1)-subset of the n vertices contains a member of F."""
    S = set(F)
    for X in combinations(range(n), r + 1):
        m = mask(X)
        if not any((m & ~(1 << v)) in S for v in X):
            return False
    return True


def colourable(F, n, K):
    """Exact test by dynamic programming over all vertex subsets (independent of the lemmas)."""
    full = (1 << n) - 1
    dep = bytearray(1 << n)
    for f in F:
        dep[f] = 1
    for m in range(1 << n):
        if not dep[m]:
            t = m
            while t:
                low = t & -t
                if dep[m ^ low]:
                    dep[m] = 1
                    break
                t ^= low
    layer = {full}
    for _ in range(K):
        nxt = set()
        for rest in layer:
            if rest == 0:
                return True
            low = rest & -rest
            other = rest ^ low
            sub = other
            while True:                      # the class of the lowest remaining vertex
                c = sub | low
                if not dep[c]:
                    nxt.add(rest ^ c)
                if sub == 0:
                    break
                sub = (sub - 1) & other
        layer = nxt
        if 0 in layer:
            return True
    return False


def best_matrix(a, b, r, target, seed, tries=20000):
    """A random sign matrix whose family has at most target members (it exists when target >= the average)."""
    rnd = random.Random(seed)
    for _ in range(tries):
        M = [[rnd.choice((1, -1)) for _ in range(b)] for _ in range(a)]
        F = matrix_family(M, r)
        if len(F) <= target:
            return M, F
    raise CheckFailed('no matrix found')


def best_order(F, n, target, seed, tries=20000):
    rnd = random.Random(seed)
    order = list(range(n))
    for _ in range(tries):
        rnd.shuffle(order)
        G = lift(F, n, order)
        if len(G) <= target:
            return order[:], G
    raise CheckFailed('no order found')
