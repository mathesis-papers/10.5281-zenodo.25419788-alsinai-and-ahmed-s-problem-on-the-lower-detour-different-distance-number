Alsinai and Ahmed's problem on the lower detour different-distance number of lollipops
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build from this directory with Tectonic 0.17.0

    tectonic --untrusted note.tex

Alternatively, run pdflatex note.tex twice. The bibliography is inline.

The linked Lean declaration covers Theorem 1 for d = m - 1 >= 2 and n >= 1.
Proposition 3 and Corollaries 4 to 6 have written proofs in the article.

Run the independent finite comparison with Python 3

    python3 check.py

For each clique order 3 through 7 and path length 1 through 9, the program
enumerates all simple paths and tests every nonempty proper vertex subset.
It compares each valid set to all valid strict supersets and checks the
distance formulas and both extremal orders. For triangles it compares the
entire family of maximal sets to the prime description in Proposition 3.
For order 5 it also removes one edge, incident or nonincident to the
attachment, and compares all DDD sets to the corresponding clique case.

Expected totals across 63 graphs
    318738 subsets, 4508 DDD sets, 682 inclusion-maximal DDD sets.

