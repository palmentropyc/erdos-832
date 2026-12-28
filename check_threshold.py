"""Checks for Theorems 1 and 2 (PROOF.md, sections 2 and 3)."""
from fractions import Fraction as Q
from math import comb as C, floor, log, e
import random
import sys
from itertools import combinations
from hyper import need, CheckFailed, mask, best_matrix, colourable, every_set_contains_edge

c = -log(1 - 1 / e)


def g(r):
    """The Frankl-Roedl bound as quoted by Alon (natural logarithm)."""
    return (log(r) / (log(r) - 1)) / floor(r / log(r))


def numbers(r, K, z):
    """n, q and the benchmark B(r,K)"""
    return r * K - z, r * (K - z) - 1, C((r - 1) * K + 1, r)


def family(q, r):
    """A family of r-subsets of a q-set as in Lemma 2 (r even: a matrix, otherwise all r-subsets)."""
    if r % 2 or q // 2 < 2:
        return [mask(S) for S in combinations(range(q), r)]
    return best_matrix(q // 2, q - q // 2, r, 10 ** 9, 1)[1]


def main():
    # Lemma 2 for small parameters
    count = 0
    for r, K, z in ((3, 2, 0), (3, 3, 0), (3, 3, 1), (3, 4, 1), (3, 4, 2), (4, 2, 0), (4, 3, 0), (4, 3, 1), (4, 4, 2),
                    (5, 2, 0), (5, 3, 1), (6, 2, 0)):
        n, q, B = numbers(r, K, z)
        F = family(q, r)
        need(every_set_contains_edge(F, q, r), 'family')
        every = [mask(S) for S in combinations(range(n), r)]
        H = F + [m for m in every if m >> q]
        need(len(H) == C(n, r) - C(q, r) + len(F), 'number of edges')
        need(n == (r - 1) * K + 1 + (K - 1 - z) and n - q == (r - 1) * z + 1, 'orders')
        need(not colourable(H, n, K), 'Lemma 2 (%d,%d,%d)' % (r, K, z))
        # control: if Q has one more vertex and contains no edge, there is a colouring
        need(colourable([m for m in every if m >> (q + 1)], n, K), 'control (%d,%d,%d)' % (r, K, z))
        count += 1
    print('Lemma 2: %d hypergraphs, number of edges and exact colouring test; %d controls colourable' % (count, count))

    # (E1) to (E4) in exact arithmetic
    rnd = random.Random(3)
    for _ in range(400):
        r, K = rnd.randrange(3, 40), rnd.randrange(3, 60)
        z = rnd.randrange(0, K)
        n, q, B = numbers(r, K, z)
        N = r * K
        D = C(N, r)
        beta = Q(K - 1, K) ** (K - 1)
        b, gamma, alpha = Q(B, D), Q(C(q, r), D), Q(C(n, r), D)
        need((1 - Q(1, r - 1)) * beta <= b <= beta, 'E1')
        need(gamma <= Q(K - z, K) ** r, 'E2')
        u = Q(r * z + 1, K - 1)
        if u < r:
            need(gamma >= (1 - u / r) ** r, 'E3')
        need(1 - Q(z * r, N - z + 1) <= alpha <= 1, 'E4')
        need(C(n - (K - 1 - z), r) == B, 'n-s')
    for K in range(3, 400):
        beta = Q(K - 1, K) ** (K - 1)
        need(beta - Q(1, K) >= Q(1, 9) and 1 - Q(1, K) - beta >= Q(2, 9), 'constants')
    need(g(21) < 0.25 <= g(20), 'g(21)')
    for r in range(3, 60):
        need(C(2 * r, r) == 2 * C(2 * r - 1, r), 'K = 2')
    print('estimates (E1) to (E4): 400 random parameter triples')

    # the condition of Theorem 1(a) for every n in the range: it holds up to some n and fails for all larger n.
    # The last n for which it holds is compared with rK - floor(cK/r).
    for r in (50, 100, 200):
        row = []
        for K in (3, 10, 50, 100, 150, 250, 500, 1000, 2000):
            fails, built = [], []
            for z in range(0, K):
                n, q, B = numbers(r, K, z)
                d = C(n, r) - C(q, r)
                if d < B:
                    fails.append(n)
                if d + 2 * C(q, r) // (1 + (r + 1) // 2) < B:
                    built.append(n)
            least = min(fails)
            need(fails == list(range(r * K, least - 1, -1)), 'one change of sign r=%d K=%d' % (r, K))
            need(least == r * K - floor(c * K / r), 'threshold r=%d K=%d: %s' % (r, K, least))
            need(built and min(built) >= least and r * K in built, 'construction r=%d K=%d' % (r, K))
            row.append((K, r * K - least, r * K - min(built)))
        print('r=%d: (K, rK - least n where (a) fails, rK - least n where (b) holds), all n tested:' % r, row)

    # one change of sign for all small parameters
    for r in range(3, 26):
        for K in range(2, 61):
            signs = []
            for z in range(K - 1, -1, -1):
                n, q, B = numbers(r, K, z)
                signs.append(C(n, r) - C(q, r) >= B)
            need(signs[0] and signs == sorted(signs, reverse=True), 'one change of sign (%d,%d)' % (r, K))
    print('one change of sign for 3<=r<=25, 2<=K<=60')

    # for r = 50 the formula rK - floor(cK/r) is not exact for all K
    r = 50
    wrong = []
    for K in range(3, 1500):
        z = floor(c * K / r)
        holds = []
        for y in (z, z + 1):
            n, q, B = numbers(r, K, y)
            holds.append(C(n, r) - C(q, r) >= B)
        if holds != [False, True]:
            wrong.append(K)
    need(wrong and wrong[0] == 217 and len(wrong) == 121, 'r=50: %d %s' % (len(wrong), wrong[:3]))
    print('r=50: rK - floor(cK/r) is not the least n for %d of the values 3<=K<1500, first for K=%d' % (len(wrong), wrong[0]))
    print('check_threshold: OK')


if __name__ == '__main__':
    try:
        main()
    except CheckFailed as err:
        print('FAILED:', err)
        sys.exit(1)
