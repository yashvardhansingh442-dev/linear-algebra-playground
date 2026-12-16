# 🧩 Subspaces
> *A subspace is a vector space living inside a bigger one.*

**Guide 2 of 4** · Previous: Vector Spaces · Next: Span

## Contents
1. Definition · 2. The test · 3. Geometry · 4. Sources of subspaces · 5. Operations · 6. Worked examples · 7. Traps · 8. Questions

---

## 1. Definition
W ⊆ V is a **subspace** if W is itself a vector space under the operations of V.

## 2. The subspace test
W is a subspace if and only if:
1. **0** ∈ W
2. u, v ∈ W ⇒ u + v ∈ W
3. u ∈ W, c ∈ F ⇒ cu ∈ W

**One-line version:** W is nonempty and au + bv ∈ W for all u, v ∈ W.

The other axioms are inherited from V.

## 3. Geometry

| Space | All its subspaces |
|-------|-------------------|
| ℝ² | {0}, lines through origin, ℝ² |
| ℝ³ | {0}, lines and planes through origin, ℝ³ |

## 4. Where subspaces come from
For an m×n matrix A with rank r:

| Subspace | Lives in | Dimension |
|----------|----------|-----------|
| Column space | ℝᵐ | r |
| Row space | ℝⁿ | r |
| Null space | ℝⁿ | n − r |
| Left null space | ℝᵐ | m − r |

Also: every **span**, and every solution set of **homogeneous** linear equations.

## 5. Operations on subspaces
- **U ∩ W** is always a subspace.
- **U ∪ W** is a subspace only if one contains the other.
- **U + W** = {u + w} is the smallest subspace containing both.

> **dim(U + W) = dim U + dim W − dim(U ∩ W)**

**Direct sum** U ⊕ W: U ∩ W = {0}. Each vector of the sum then splits in exactly one way.

## 6. Worked examples
**Is W = {(x,y,z): x − 2y + z = 0} a subspace?** Yes, it is a homogeneous equation. Solving x = 2y − z gives basis {(2,1,0), (−1,0,1)}, so dim = 2.

**Is W = {(x,y): y = x²} a subspace?** No. (1,1) ∈ W but 2(1,1) = (2,2) ∉ W.

## 7. Common traps
- Containing **0** is necessary, not sufficient.
- Conditions with products, squares, inequalities or nonzero constants usually fail.
- Count **independent** constraints, not the number of equations.

---

## 🧠 Advanced questions
1. Find dim {p ∈ P₄ : p(1) = p(−1) = 0}.
2. Find a basis of {p ∈ P₃ : ∫₋₁¹ p(x) dx = 0}.
3. In ℝ⁴, U = {x₁ = x₂}, W = {x₃ = x₄}. Find dim(U ∩ W) and dim(U + W).
4. Find the dimension of the 2×2 matrices commuting with [[1,1],[0,1]].
5. Is {A ∈ M₂ : A² = 0} a subspace?
6. U, W ⊂ ℝ⁵ both have dimension 3. What is the minimum dim(U ∩ W)?
7. Can ℝ² be a union of finitely many proper subspaces?
8. For n ≥ 2, find dim {x ∈ ℝⁿ : Σxᵢ = 0 and Σ(−1)ⁱxᵢ = 0}.
9. Split [[1,4],[2,3]] into symmetric plus skew-symmetric parts.
10. For b ≠ 0, is {x : Ax = b} a subspace?

### ✅ Answers
1. 5 − 2 = **3**.
2. {x, 3x² − 1, x³}.
3. dim(U ∩ W) = 2, dim(U + W) = 3 + 3 − 2 = 4.
4. They have form [[a,b],[0,a]], so **2**.
5. No. [[0,1],[0,0]] + [[0,0],[1,0]] squares to I.
6. 3 + 3 − 5 = **1**.
7. No. Finitely many lines cannot cover the plane.
8. **n − 2**.
9. [[1,3],[3,3]] + [[0,1],[−1,0]].
10. No. It does not contain 0.
