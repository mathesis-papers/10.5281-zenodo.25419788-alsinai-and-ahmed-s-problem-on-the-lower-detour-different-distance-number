# Alsinai and Ahmed's problem on the lower detour different-distance number of lollipops

**Authors:** Haobo Ma, Wenlin Zhang

We answer the lollipop case of Alsinai and Ahmed's Problem 4.3 (arXiv:2611.26653v1, p. 13) by reducing maximality to two conditions on arithmetic progressions. For a path of length n ≥ 1 attached to a triangle, the lower detour different-distance number is two. For a clique of order m ≥ 4, it is n + 1, m − 1 or three according as n is less than, equal to or greater than m − 1. In the triangle case, odd primes index all maximal sets other than the full path once the vertex off the path is fixed. The formula holds for any Hamiltonian-connected graph in place of the clique.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25419789](https://doi.org/10.5281/zenodo.25419789)
- Concept DOI: [https://doi.org/10.5281/zenodo.25419788](https://doi.org/10.5281/zenodo.25419788)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [alsinai-ahmed-lollipop-lower-detour-number](https://mathesis-omega-research.apps.chrono-ai.fun/papers/alsinai-ahmed-lollipop-lower-detour-number?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Alsinai and Ahmed's problem on the lower detour different-distance number of lollipops. Mathesis, version 2. https://doi.org/10.5281/zenodo.25419789

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/7b1d2e853f3661f5cbab46c573339bf1429f88ab/D5/S3/Combinatorics/Graph/Lollipop/DetourDistance.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/7b1d2e853f3661f5cbab46c573339bf1429f88ab/D5/S3/Combinatorics/Graph/Lollipop/DetourDistance.lean) | No public receipt |
| Proposition (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/7b1d2e853f3661f5cbab46c573339bf1429f88ab/D5/S3/Combinatorics/Graph/Lollipop/DetourDistance.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/7b1d2e853f3661f5cbab46c573339bf1429f88ab/D5/S3/Combinatorics/Graph/Lollipop/DetourDistance.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/7b1d2e853f3661f5cbab46c573339bf1429f88ab/D5/S3/Combinatorics/Graph/Lollipop/DetourDistance.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/7b1d2e853f3661f5cbab46c573339bf1429f88ab/D5/S3/Combinatorics/Graph/Lollipop/DetourDistance.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
