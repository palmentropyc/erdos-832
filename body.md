**Who answered the question, and what is added.** Problem 832 asks whether, for r ≥ 3 and k large in terms of r, every r-uniform hypergraph with chromatic number k has at least C((r−1)(k−1)+1, r) edges, the number for the complete hypergraph. Alon (Graphs Combin. 1 (1985) 387–389) answered it in the negative; r = 3 is open. Added here, with the recent proofs of the Erdős matching conjecture as input: the least number of vertices of a counterexample for r ≥ 4. Up to a small term it is the point where the two extremal families of that conjecture change places. For k−1 ≤ 2r it is r(k−1) or r(k−1)+1.

## Statement

Put K = k−1 and B(r,K) = C((r−1)K+1, r). Let n₀(r,K) be the least n for which some r-uniform hypergraph on n vertices is not K-colourable and has fewer than B(r,K) edges. Results marked * use the matching conjecture (see "What is quoted").

**Theorem 1.** Let r ≥ 3, K ≥ 2, (r−1)K+1 ≤ n ≤ rK and q = r(n−(r−1)K)−1.
(a)* If C(n,r) − C(q,r) ≥ B(r,K), then n₀(r,K) > n.
(b) If C(n,r) − C(q,r) + T < B(r,K), then n₀(r,K) ≤ n. Here T is the least number of r-subsets of a q-set that meet the condition "every (r+1)-subset contains one"; T ≤ 4C(q,r)/(r+2).

**Theorem 2*.** Let c = −ln(1−1/e) = 0.4586… . For every ε in (0, 0.1) there is an R such that for all r ≥ R and K ≥ 3

rK − ⌊(c+ε)K/r⌋ ≤ n₀(r,K) ≤ rK − ⌊(c−ε)K/r⌋.

**Theorem 3*.** n₀(r,K) = rK for all r ≥ 23 and 3 ≤ K ≤ 2r. For 4 ≤ r ≤ 22 and 3 ≤ K ≤ 2r it is rK, except for 52 listed pairs, where it is rK or rK+1.

**Theorem 4.** n₀(r,2) = 2r+1 for r ≥ 3. Without the full conjecture: n₀(r,K) > (r−1)K+1+(K−1)/2 for r ≥ 3, and n₀(3,K) > 2K+1+(4K−3)/5 for K ≥ 2.

**Theorem 5 (for completeness).** n₀(r,K) ≤ rK+1 for all r ≥ 4, K ≥ 2. So the bound fails for every r ≥ 4 and k ≥ 3.

**What is quoted.** The matching conjecture for all parameters: R. Hjulskov (hexagonmath.org/2612.05983, Lean) and github.com/lingium/EMC-full (Lean). For large parameters, enough for Theorem 2: Z. Ling (arXiv:2612.27190) and Iarovikova et al. (arXiv:2612.23446). All are from December 2026 and none is refereed; we read only the statements. The upper bounds do not use the conjecture. Also a Turán bound (Gao, Kuang, Pikhurko, Wang, arXiv:2608.23967) and, for Theorem 4, two published theorems of Frankl.

## Known

* Theorem 5 for large k is noted by Cherkashin and Petrov (arXiv:1808.01482, p. 1). For all k it follows from Alon's argument and published Turán bounds for r ≥ 6 (de Caen, Kreher, Wiseman 1988) and for most cases of r = 4, 5; not covered by what we found: (4,K) for 5 ≤ K ≤ 14, (5,4), (5,5). Three Lean proofs treat r = 4 and arbitrarily large k.
* n₀(r,2) ≥ 2r+1: Erdős 1969.
* The idea behind Theorem 1(a) is in the public review of submission 7ftkv1 (D. Balsa), for n = (r−1)K+2 and one more case.

## Method

*Few vertices.* If n = (r−1)K+1+s, the non-edges cannot contain s+1 disjoint sets: these and classes of size r−1 would be a K-colouring. So the matching conjecture bounds the number of non-edges.

*Counterexamples.* Take a set Q of q = r(s+1)−1 vertices, all r-sets not inside Q, and inside Q the T sets of (b). In K classes without an edge there are at most K(r−1)+s < n vertices.

*Theorem 3.* On rK−1 vertices the condition in (a) follows from γ + (1−1/K)^(K−1) + 1/K ≤ 1 with γ < e^(−(r+1)/K). This is proved by hand except for 339 pairs with r ≤ 22, checked in exact integers.

## How to check

`sh run_all.sh` (a few seconds, Python standard library): the 339 pairs and the list of 52; both bounds of Theorem 3 again for all 18720 pairs with 23 ≤ r ≤ 139; small hypergraphs with an exact colouring test; for r = 50, 100, 200 and nine K up to 2000 the least n where (a) fails, which is rK − ⌊cK/r⌋ in these 27 cases (not for all K: for r = 50 it first differs at K = 217).

## What is not ours

The question, Alon's theorem and argument, the matrix construction for Theorem 5 (Giraud; de Caen, Kreher, Wiseman), the theorems on matchings and Turán numbers. Nothing new on counterexamples for r = 3, k ≥ 4; R is not computed.

## Status

Not peer reviewed. Claude Opus 5.6 in Claude Code wrote proof, code and text at the request of Daniel Seijo. No human mathematician has checked it.
