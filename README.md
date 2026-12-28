# Hypergraphs with chromatic number k and few edges: how many vertices does a counterexample need?

Erdős Problem 832 asks whether, for r ≥ 3 and k large in terms of r, every r-uniform hypergraph with chromatic number k has at least C((r−1)(k−1)+1, r) edges. Alon (1985) answered it in the negative. The case r = 3 is open.

Result (PROOF.md, not peer reviewed). Let n₀(r,K) be the least number of vertices of a counterexample with K = k−1. Up to a small term it is the point where the two extremal families of the Erdős matching conjecture change places:

* for large r and K ≥ 3 it is rK − (c+o(1))K/r, up to rounding, with c = −ln(1−1/e);
* it is rK for r ≥ 23 and 3 ≤ K ≤ 2r, and rK or rK+1 for 4 ≤ r ≤ 22 and 3 ≤ K ≤ 2r (rK except for 52 listed pairs);
* it is 2r+1 for K = 2;
* it is at most rK+1 for every r ≥ 4 and K ≥ 2 (included for completeness; most of this follows from published Turán bounds).

The lower bounds in the first two items use recent proofs of the Erdős matching conjecture (December 2026), of which we read only the statements.

Files: `PROOF.md` (statements, sources, proofs, limits); `hyper.py` (constructions, exact colouring test); `check_explicit.py` (contains the finite part of the proof of Theorem 3); `check_threshold.py`; `check_inequalities.py`; `check_constructions.py`; `check_few_vertices.py`; `run_all.sh`; `logs/`; `NOTES.md` (searches, review, doubts).

Run: `sh run_all.sh` (a few seconds, Python 3.8 or later, standard library only). It exits with a non-zero status on any failure.

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the code and the text at the request of Daniel Seijo. No human mathematician has checked it.
