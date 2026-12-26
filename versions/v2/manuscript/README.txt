A proof of Blattner's conjecture on quadratic and cubic path continuants
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0 or pdflatex note.tex twice.
The bibliography is part of note.tex.

Run python3 check.py with Python 3.9 or later and assertions enabled.
The first line counts all quadratic and cubic words among the 16384
words at K = 4. The next 18 lines correspond to Section 2. Each gives
K, label, candidates modulo eight, survivors over the integers and
polynomial counts (constant coefficient first). Assertions also test
the endpoint counts of Theorem 1. Each of 010 and 110 contributes
8, 16 and 32 words at K = 4, 5 and 6, respectively. No label ending
in 1 survives. Section 2 handles 000 and 100 algebraically.

The links in Sections 3 and 5 give the Lean reductions and the aggregate
result. Sections 2 and 5 give the counts by polynomial and endpoint pair.
