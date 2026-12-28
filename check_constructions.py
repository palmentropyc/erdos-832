"""Explicit hypergraphs for Theorem 5 (PROOF.md, section 6): every (r+1)-set contains an edge, the number of
edges is below the benchmark, and for the small ones an exact colouring test confirms that K colours are not enough."""
from math import comb
import sys
import time
from hyper import (need, CheckFailed, matrix_family, average_times_4, lift, every_set_contains_edge, colourable,
                   best_matrix, best_order)

M45 = [[1, 1, 1, 1, 1], [1, -1, 1, -1, 1], [1, 1, -1, -1, 1], [1, -1, -1, 1, 1]]
M56 = [[1, 1, 1, 1, 1, 1], [1, 1, 1, -1, -1, 1], [1, 1, 1, 1, -1, -1], [1, -1, 1, -1, 1, -1], [1, -1, -1, 1, -1, 1]]


def report(r, K, n, F, exact, t0):
    bench = comb((r - 1) * K + 1, r)
    need(n == r * K + 1, 'order')
    need(len(set(F)) == len(F) and all(bin(f).count('1') == r and f < 1 << n for f in F), 'uniform')
    need(len(F) < bench, 'number of edges (%d,%d): %d' % (r, K, len(F)))
    need(every_set_contains_edge(F, n, r), '(r+1)-sets (%d,%d)' % (r, K))
    word = 'not tested directly'
    if exact:
        need(not colourable(F, n, K), 'colouring (%d,%d)' % (r, K))
        need(colourable(F, n, K + 1), 'K+1 colours')
        word = 'exact test: not %d-colourable' % K
    print('r=%d K=%d n=%d edges=%d < %d; %s (%.0f s)' % (r, K, n, len(F), bench, word, time.time() - t0), flush=True)


def main():
    t0 = time.time()
    F = matrix_family(M45, 4)
    need(len(F) == 30, '30')
    report(4, 2, 9, F, True, t0)
    F = matrix_family(M56, 4)
    need(len(F) == 84, '84')
    need(every_set_contains_edge(F, 11, 4), '5-sets of 11')
    order, G = best_order(F, 11, 117, 1)
    report(5, 2, 11, G, True, t0)
    for r, K, exact in ((4, 3, True), (6, 2, True), (4, 4, False), (4, 5, False), (8, 2, False)):
        n = r * K + 1
        M, F = best_matrix(n // 2, n - n // 2, r, average_times_4(n, r) // 4, 832 + n)
        report(r, K, n, F, exact, t0)
    for r, K, exact in ((5, 3, False), (7, 2, True)):
        n = r * K + 1
        M, F = best_matrix(n // 2, n - n // 2, r - 1, average_times_4(n, r - 1) // 4, 832 + n)
        order, G = best_order(F, n, len(F) * (n - r + 1) // r, 5)
        report(r, K, n, G, exact, t0)
    # controls: these must be rejected
    ones = [[1] * 5 for _ in range(4)]
    need(not every_set_contains_edge(matrix_family(ones, 4, sign=-1), 9, 4), 'control: wrong sign rule accepted')
    F = matrix_family(M45, 4)
    need(any(not every_set_contains_edge(F[:i] + F[i + 1:], 9, 4) for i in range(len(F))), 'control: deleted edge')
    need(colourable(matrix_family(ones, 4, sign=-1), 9, 2), 'control: colouring test never finds a colouring')
    print('controls rejected')
    print('check_constructions: OK')


if __name__ == '__main__':
    try:
        main()
    except CheckFailed as e:
        print('FAILED:', e)
        sys.exit(1)
