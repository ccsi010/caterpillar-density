# The independent-set counts of caterpillars have density zero

**Lizhi Jiang** · Author's preprint, version 1 · December 2026 · Not peer reviewed

[Read the paper (PDF)](caterpillar-density.pdf) · [LaTeX source](caterpillar-density.tex) · [Verification script](verify_caterpillar_upper.py)

For a finite caterpillar tree, count all its independent sets, including the empty set. Let $C(X)$ count how many distinct integers up to $X$ occur in this way. The note proves

$$C(X)=O(X^{1-1/14000}).$$

In particular, the proportion of integers in $[1,X]$ represented by caterpillars tends to zero. The paper also gives a bound for trees with a limited number of vertices at distance at least two from a path. This addresses the positive-density interpretation of the observation in [Section 6.6 of Chan, Heilman and Panova](https://arxiv.org/html/2604.19094v1#S6.SS6). The question for unrestricted trees remains open.

## Verification

Run the certificate with Python 3 and its standard library:

```sh
python verify_caterpillar_upper.py
```

The script checks the finite inequalities in the proof using exact arithmetic. The manuscript supplies the counting argument that turns them into density estimates.

## AI assistance

OpenAI's Codex assisted with developing the proof, constructing and testing the finite certificate, and drafting the manuscript.
