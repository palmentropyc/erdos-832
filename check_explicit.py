"""Checks for Theorem 3 (PROOF.md, section 4): the order rK for 3 <= K <= 2r. Exact integers and fractions."""
from fractions import Fraction as Q
from math import comb as C
import sys
from hyper import need, average_times_4, CheckFailed

EXCEPTIONS = {4: range(3, 9), 5: range(3, 11), 6: range(3, 7), 7: range(3, 7), 14: (3, 4), 15: (3, 4), 16: (3, 4)}
EXCEPTIONS.update({r: range(3, 6) for r in range(8, 14)})
EXCEPTIONS.update({r: (3,) for r in range(17, 23)})


def bench(r, K):
    return C((r - 1) * K + 1, r)


def no_counterexample(r, K, z):
    """condition (a) of Theorem 1 for n = rK - z"""
    n, q = r * K - z, r * (K - z) - 1
    return C(n, r) - C(q, r) >= bench(r, K)


def turan_gkpw(q, r):
    """the bound 2/(1+floor((r+1)/2)) * C(q,r) of arXiv:2608.23967, rounded down"""
    return 2 * C(q, r) // (1 + (r + 1) // 2)


def turan_matrix(q, r):
    """the bound T*(q,r) of section 6, rounded down"""
    if r % 2 == 0:
        return average_times_4(q, r) // 4
    return average_times_4(q, r - 1) * (q - r + 1) // (4 * r)


def counterexample(r, K, turan):
    """condition (b) of Theorem 1 for n = rK, with an upper bound for the Turan number"""
    N = r * K
    return C(N, r) - C(N - 1, r) + turan(N - 1, r) < bench(r, K)


def main():
    # lower bound: the finite part of the proof, 3 <= r <= 22 and 3 <= K <= min(23, 2r)
    pairs = [(r, K) for r in range(3, 23) for K in range(3, min(23, 2 * r) + 1)]
    for r, K in pairs:
        need(no_counterexample(r, K, 1), 'lower bound (%d,%d)' % (r, K))
    print('lower bound rK, finite part of the proof: %d pairs' % len(pairs))

    # upper bound for r <= 22: the list of undecided pairs
    left = {}
    for r in range(4, 23):
        left[r] = [K for K in range(3, 2 * r + 1)
                   if not (counterexample(r, K, turan_gkpw) or counterexample(r, K, turan_matrix))]
    need(left == {r: list(v) for r, v in EXCEPTIONS.items()}, 'list of undecided pairs: %r' % left)
    print('upper bound rK for 4<=r<=22, 3<=K<=2r: all %d pairs except %d'
          % (sum(2 * r - 2 for r in range(4, 23)), sum(len(v) for v in left.values())))

    # independent check of the part proved by hand: both conditions for 23 <= r <= 139 and 3 <= K <= 2r
    count = 0
    for r in range(23, 140):
        for K in range(3, 2 * r + 1):
            need(no_counterexample(r, K, 1), 'lower (%d,%d)' % (r, K))
            need(counterexample(r, K, turan_gkpw), 'upper (%d,%d)' % (r, K))
            count += 1
    print('both bounds in exact integers for 23<=r<=139, 3<=K<=2r: %d pairs' % count)

    # the numbers in the proof
    beta = {K: Q(K - 1, K) ** (K - 1) for K in range(2, 60)}
    need(Q(2, 3) * Q(2, 13) < Q(22, 204), 'K=3')
    need(Q(3, 4) * Q(2, 13) < Q(21, 22) * beta[4] - Q(1, 4), 'K=4')
    need(Q(4, 5) * Q(2, 13) < Q(21, 22) * beta[5] - Q(1, 5), 'K=5')
    # 1/e > 0.3678
    need(Q(2, 13) < Q(21, 22) * Q(3678, 10000) - Q(1, 6), 'K>=6')
    # e < 2.7183 and e > 2.7182: e^(-6) < 0.003, e^(-1) < 0.3679, e^(-13/24) < 0.5818
    need(Q(10000, 27182) ** 6 < Q(3, 1000) and Q(10000, 27182) < Q(3679, 10000), 'exponentials')
    need(Q(5818, 10000) ** 24 > Q(10000, 27182) ** 13, 'e^(-13/24)')
    need(Q(3, 1000) + beta[3] + Q(1, 3) < 1 and Q(3679, 10000) + beta[5] + Q(1, 5) < 1, 'K<=23')
    need(Q(5818, 10000) + beta[24] + Q(1, 24) < 1, 'K=24')
    for r in range(3, 60):
        for K in range(3, 2 * r + 1):
            N = r * K
            need(Q(C(N - r - 1, r), C(N, r)) <= Q(N - r - 1, N) ** r, 'gamma')
    for r in range(3, 200):
        need(Q(bench(r, 3), C(3 * r, r)) - Q(1, 3) == Q(r - 1, 3 * (3 * r - 1)), 'identity K=3')

    # controls: the conditions are not satisfied for other parameters
    need(not no_counterexample(30, 66, 1) and no_counterexample(30, 65, 1), 'control: K > 2r')
    need(not any(counterexample(r, 2, turan_gkpw) for r in range(23, 140)), 'control: K = 2')
    need(not counterexample(22, 3, turan_gkpw), 'control: r = 22, K = 3')
    need(not counterexample(23, 3, lambda q, r: 2 * C(q, r) // ((r + 1) // 2)), 'control: weaker Turan bound')
    print('controls rejected')
    print('check_explicit: OK')


if __name__ == '__main__':
    try:
        main()
    except CheckFailed as err:
        print('FAILED:', err)
        sys.exit(1)
