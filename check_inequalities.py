"""Exact integer checks of the inequalities in PROOF.md (sections 5 and 6)."""
from fractions import Fraction as Q
from math import comb as C
import sys
from hyper import need, average_times_4, CheckFailed


def bench(r, K):
    return C((r - 1) * K + 1, r)


def average_bound_below(r, K):
    n = r * K + 1
    if r % 2 == 0:
        return average_times_4(n, r) < 4 * bench(r, K)
    return average_times_4(n, r - 1) * (n - r + 1) < 4 * r * bench(r, K)


def main():
    # section 5: range of Frankl's theorem, and the case r = 3
    for r in range(2, 12):
        for K in range(1, 40):
            for s in range(0, K):
                n = (r - 1) * K + 1 + s
                need((n >= (2 * s + 1) * r - s) == (2 * s + 1 <= K), 'range of Frankl')
                need(C(n - s, r) == bench(r, K), 'n-s')
    for K in range(2, 1500):
        smax = (4 * K - 3) // 5
        for s in (range(1, smax + 1) if K < 120 else (1, smax // 2, smax)):
            n = 2 * K + 1 + s
            f = 6 * (C(n, 3) - C(3 * s + 2, 3) - C(2 * K + 1, 3))
            need(f == s * (12 * K * K + 6 * K * s - 26 * s * s - 27 * s - 7), 'identity r=3')
            need(f >= 0, 'r=3 range')
            need(n >= 3 * (s + 1), 'r=3 order')
    # 12K^2+6Ks-26s^2-27s-7 at s=(4K-3)/5 equals (4K^2-6K-4)/25
    for K in range(-5, 6):
        s = Q(4 * K - 3, 5)
        need(12 * K * K + 6 * K * s - 26 * s * s - 27 * s - 7 == Q(4 * K * K - 6 * K - 4, 25), 'end point')
    # control: the bound fails for r=3, K=2, s=2 (Fano plane: 7 < 10)
    need(C(7, 3) - C(8, 3) < C(5, 3), 'control r=3')

    # Lemma 5: the closed form of the average against the sum over the numbers of rows and columns
    for r in range(4, 21, 2):
        for n in range(r, 70):
            a = n // 2
            b = n - a
            mixed = sum(C(a, i) * C(b, r - i) for i in range(2, r - 1, 2))
            need(average_times_4(n, r) == 4 * (C(a, r) + C(b, r)) + 2 * mixed, 'closed form of the average')

    # section 6: the average bound against the benchmark
    failures = [(r, K) for r in range(4, 61) for K in range(2, 300) if not average_bound_below(r, K)]
    need(failures == [(4, 2), (5, 2)], 'failures %r' % failures)
    print('average bound < benchmark for 4<=r<=60, 2<=K<300 except', failures)

    # r = 4 and r = 5, polynomial identities (degree <= 6, checked at more than 7 points)
    for K in range(1, 40):
        d = 6 * (4 * bench(4, K) - average_times_4(4 * K + 1, 4))
        need(d == K * (K ** 3 + 10 * K * K - 37 * K + 14), 'r=4 identity')
        # 120 (benchmark - (5K-3)/5 E(5K+1,4)) * 16
        d = 16 * 120 * Q(4 * 5 * bench(5, K) - (5 * K - 3) * average_times_4(5 * K + 1, 4), 20)
        if K % 2 == 0:
            need(d == K * (759 * K ** 4 - 1105 * K ** 3 - 4380 * K * K + 4180 * K - 864), 'r=5 even')
        else:
            need(d == 759 * K ** 5 - 1105 * K ** 4 - 3630 * K ** 3 + 2530 * K * K - 9 * K - 81, 'r=5 odd')
        if K >= 3:
            need(d > 0, 'r=5 sign')
    # r >= 6, K >= 3: the two numerical constants and the estimates
    need(Q(1, 4) + Q(1, 64) + Q(1, 4 * 84) < Q(11, 17) ** 3, 'constants')
    for r in range(6, 40):
        e = r - r % 2
        for K in range(3, 60):
            n = r * K + 1
            m = n // 2
            need(m >= 3 * (e // 2), 'm')
            need((C(m, e) + C(n - m, e)) * 2 ** e < 2 * C(n, e), 'halves')
            need(C(m, e // 2) ** 2 <= C(n, e), 'middle term')
            need(C(m, e // 2) >= 84, '84')
            need(bench(r, K) * 17 ** 3 >= 11 ** 3 * C(n, r), 'benchmark ratio')
    # r >= 6, K = 2
    for r in range(6, 80):
        need(Q(bench(r, 2), C(2 * r + 1, r)) == Q(r + 1, 2 * (2 * r + 1)), 'ratio K=2')
        if r % 2 == 0:
            need((2 ** r + 2 * r + 4) * (r + 1) < C(2 * r, r), 'K=2, r even')
        if r >= 7:
            need((2 ** r + r * (r + 3)) * (r + 2) < C(2 * r, r - 1), 'K=2, r odd')
    print('check_inequalities: OK')


if __name__ == '__main__':
    try:
        main()
    except CheckFailed as e:
        print('FAILED:', e)
        sys.exit(1)
