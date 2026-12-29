# Summary

OpenAI于2026年11月23日发布预印本，证明计算复杂性类VP与VNP不同。论文给出边界算术电路规模下界，并提供Lean形式化证明、LaTeX源码及TikZ图示。该成果属于欧几里得张量几何家族，后续工作将路径树网格分离结果纳入完整算术层级，并强化哈密顿圈与永久多项式的定量下界。

Source: https://github.com/openai/math/tree/main/preprints/VP-and-VNP-are-different-November-23-2026


---

OpenAI · November 23, 2026 edition

The November 24 preprints in family 379, *Euclidean tensor geometry and its applications to complexity and combinatorics*, subsume the results of this preprint.
[Paths, trees and grids separate Valiant’s hierarchy](/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf) proves the separation as part of the full arithmetic hierarchy over every field.
[Circuit lower bounds for Hamiltonian cycle and the permanent](/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf) strengthens the quantitative lower bounds for both polynomials, with the same characteristic restriction for the permanent.

Theorem 1.1 gives a border arithmetic circuit size lower bound of
[Lean proof of the exact VP–VNP separation](/openai/math/blob/main/lean/OAI/Computability/VPVNP/ClassSeparation.lean)
is also available in this repository.

The [LaTeX source](/openai/math/blob/main/preprints/VP-and-VNP-are-different-November-23-2026/build/Paper.tex) contains the full proof, with
[TikZ figures](/openai/math/blob/main/preprints/VP-and-VNP-are-different-November-23-2026/build/figures) and an editable [bibliography](/openai/math/blob/main/preprints/VP-and-VNP-are-different-November-23-2026/build/references.tex).
To regenerate the [PDF](/openai/math/blob/main/preprints/VP-and-VNP-are-different-November-23-2026/paper.pdf) with Tectonic, run these commands from this directory.

```
cd build
tectonic Paper.tex
cp Paper.pdf ../paper.pdf
```

```
@misc{OAI:VP-and-VNP-are-different-November-23-2026,
author = {{OpenAI}},
title = {{VP and VNP are different}},
year = {2026},
note = {November 23 edition}
}
```

Source: https://github.com/openai/math/tree/main/preprints/VP-and-VNP-are-different-November-23-2026
