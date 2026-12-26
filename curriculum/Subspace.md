# 🧩 Subspaces
<<<<<<< HEAD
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
=======
> *A subspace is a smaller vector space living inside a bigger one, sharing the exact same addition and scaling rules.*

**Guide 2 of 4** · Previous: [Vector-space.md](Vector-space.md) · Next: [Span.md](Span.md)

## Contents
1. [Intuition & Definition](#1-intuition--definition)
2. [The Subspace Test (The 3-Step & 1-Line Shortcuts)](#2-the-subspace-test-the-3-step--1-line-shortcuts)
3. [Geometry of Subspaces in ℝ² and ℝ³](#3-geometry-of-subspaces-in-ℝ²-and-ℝ³)
4. [GATE Focus: The Four Fundamental Subspaces & Rank–Nullity](#4-gate-focus-the-four-fundamental-subspaces--ranknullity)
5. [Operations on Subspaces (∩, ∪, +, ⊕)](#5-operations-on-subspaces-----)
6. [Worked Examples](#6-worked-examples)
7. [Common Traps & Conceptual Pitfalls](#7-common-traps--conceptual-pitfalls)
8. [Practice Questions (Beginner to GATE Level)](#8-practice-questions-beginner-to-gate-level)

---

## 1. Intuition & Definition
Imagine living in 3D space (`ℝ³`). A flat sheet of paper passing through the origin `(0, 0, 0)` is a 2D world inside 3D space: if you add two arrows on that sheet, the sum stays on the sheet; if you stretch or flip an arrow on that sheet, it still stays on the sheet.

Formally, let `V` be a vector space over a field `F`. A subset `W ⊆ V` is a **subspace** of `V` if `W` is itself a vector space under the **same** addition and scalar multiplication inherited from `V`.

> **Key idea:** Every vector space `V` has at least two trivial/improper subspaces: `{0}` (the **zero subspace**) and `V` itself.

---

## 2. The Subspace Test (The 3-Step & 1-Line Shortcuts)
Do you have to check all 10 vector space axioms to prove `W ⊆ V` is a subspace? **No!** Axioms like commutativity, associativity, and distributivity already hold for all vectors in `V`, so they automatically hold for `W`.

You only need to check that `W` is **nonempty** and **closed** under addition and scalar multiplication:

### 3-Step Subspace Test
`W ⊆ V` is a subspace if and only if:
1. **0** `∈ W` (the zero vector of `V` is in `W`, which also proves `W ≠ ∅`),
2. **Closure under addition:** for all `u, v ∈ W`, `u + v ∈ W`,
3. **Closure under scaling:** for all `u ∈ W` and `c ∈ F`, `cu ∈ W`.

### 1-Line Subspace Test
`W ⊆ V` is a subspace if and only if:
> `W` is **nonempty**, and `au + bv ∈ W` for all `u, v ∈ W` and all `a, b ∈ F`.

*(Why? Taking `a = 1, b = 1` gives `u + v ∈ W`; taking `b = 0` gives `au ∈ W`; taking `a = b = 0` gives **0** `∈ W`.)*

---

## 3. Geometry of Subspaces in ℝ² and ℝ³
Every subspace **must** pass through the origin **0**. In `ℝ²` and `ℝ³`, the subspaces are completely classified by dimension:

| Ambient Space | `dim = 0` | `dim = 1` | `dim = 2` | `dim = 3` |
|---------------|-----------|-----------|-----------|-----------|
| **`ℝ²`** | `{(0, 0)}` | Lines through `(0, 0)` | `ℝ²` itself | — |
| **`ℝ³`** | `{(0, 0, 0)}` | Lines through `(0, 0, 0)` | Planes through `(0, 0, 0)` | `ℝ³` itself |

A line or plane that **misses the origin** (like `x + y = 1`) is called an *affine subspace* (a shifted subspace), **not** a vector subspace.

---

## 4. GATE Focus: The Four Fundamental Subspaces & Rank–Nullity
In GATE, subspaces most often appear via an `m × n` matrix `A` of **rank `r`**. Every matrix `A` defines **four fundamental subspaces**:

| Subspace | Definition | Lives in | Dimension | Basis (how to find) |
|----------|------------|----------|-----------|---------------------|
| **Column space `Col(A)`** (Range) | `{Ax : x ∈ ℝⁿ}` | `ℝᵐ` | `r` | Pivot columns of **original** `A` |
| **Row space `Row(A)` = `Col(Aᵀ)`** | `{Aᵀy : y ∈ ℝᵐ}` | `ℝⁿ` | `r` | Nonzero rows of REF/RREF of `A` |
| **Null space `Null(A)`** (Kernel) | `{x ∈ ℝⁿ : Ax = 0}` | `ℝⁿ` | `n − r` | Special solutions from RREF of `A` |
| **Left null space `Null(Aᵀ)`** | `{y ∈ ℝᵐ : Aᵀy = 0}` | `ℝᵐ` | `m − r` | Special solutions of `Aᵀy = 0` |

### The Rank–Nullity Theorem
> **`rank(A) + nullity(A) = n`** (number of columns of `A`)

Equivalently, for any linear transformation `T : V → W` with `dim V < ∞`:
> **`dim(Range(T)) + dim(Ker(T)) = dim(V)`**

### Other Important Sources of Subspaces
- **Every span** `span(S)` is a subspace.
- **Solution set of any homogeneous linear system** `Ax = 0` is a subspace (`Null(A)`).
- **Eigenspace** `E_λ = {v : (A − λI)v = 0} = Null(A − λI)` is always a subspace.

---

## 5. Operations on Subspaces (`∩`, `∪`, `+`, `⊕`)
Let `U` and `W` be subspaces of `V`:

1. **Intersection `U ∩ W`:**  
   **Always a subspace.** (In fact, the intersection of *any* collection of subspaces—even infinitely many—is a subspace.)
2. **Union `U ∪ W`:**  
   **Usually NOT a subspace!** `U ∪ W` is a subspace **if and only if** `U ⊆ W` or `W ⊆ U` (one contains the other).  
   *Example:* In `ℝ²`, `(1, 0)` is on the x-axis and `(0, 1)` is on the y-axis, so both are in `(x-axis) ∪ (y-axis)`, but their sum `(1, 1)` is in neither!
3. **Sum `U + W`:**  
   `U + W = {u + w : u ∈ U, w ∈ W}` is **always a subspace**—in fact, the **smallest** subspace containing both `U` and `W`.

### Grassmann's Dimension Formula (Must-Know for GATE)
> **`dim(U + W) = dim U + dim W − dim(U ∩ W)`**

Since `U + W ⊆ V`, we always have `dim(U + W) ≤ dim V`, which gives a crucial lower bound on the intersection:
> **`dim(U ∩ W) ≥ dim U + dim W − dim V`**

### Direct Sum (`U ⊕ W`)
We write `V = U ⊕ W` (the **direct sum** of `U` and `W`) when:
1. `U + W = V`, **and**
2. `U ∩ W = {0}`.

Equivalently, **every vector `v ∈ V` can be written uniquely as `v = u + w`** with `u ∈ U` and `w ∈ W`, and `dim(U ⊕ W) = dim U + dim W`.

---

## 6. Worked Examples

### Example 1: Homogeneous Linear Equation
**Is `W = {(x, y, z) ∈ ℝ³ : x − 2y + z = 0}` a subspace? Find a basis and dimension.**
- **Check:** This is `Ax = 0` with `A = [1  −2  1]`, so `W = Null(A)` is automatically a subspace.
- **Basis & Dimension:** Solve `x = 2y − z`. Here `y` and `z` are free variables:
  `(x, y, z) = (2y − z, y, z) = y(2, 1, 0) + z(−1, 0, 1)`.
  So `{(2, 1, 0), (−1, 0, 1)}` is a basis, and **`dim W = 2`** (a plane through the origin).

### Example 2: Nonlinear Equation
**Is `W = {(x, y) ∈ ℝ² : y = x²}` a subspace?**
- Note that `(0, 0) ∈ W` (since `0 = 0²`)! So checking `0 ∈ W` alone is **not** enough.
- Take `u = (1, 1) ∈ W` (`1 = 1²`) and scalar `c = 2`. Then `2u = (2, 2)`, which is **not** in `W` because `2 ≠ 2²`.
- **Answer:** **No** (fails closure under scalar multiplication, and also fails addition: `(1, 1) + (−1, 1) = (0, 2) ∉ W`).

---

## 7. Common Traps & Conceptual Pitfalls
1. **Containing `0` is necessary, NOT sufficient:** Always check closure (`+` and `·`) even after verifying `0 ∈ W` (as in `y = x²` or `x² − y² = 0`).
2. **Conditions with products, squares, absolute values, inequalities, or nonzero constants usually fail:** e.g., `xy = 0`, `x ≥ 0`, `|x| = |y|`, or `x + y = 5` are all **not** subspaces.
3. **Count *independent* constraints, not the number of equations:** If you impose `x + y = 0` and `2x + 2y = 0` in `ℝ³`, that's 2 equations but only **1** independent constraint, so `dim = 3 − 1 = 2`.
4. **Row reduction preserves Row Space and Null Space, NOT Column Space:** You can read a basis for `Row(A)` from the RREF of `A`, but for `Col(A)` you must take the pivot columns of the **original** matrix `A`.

---

## 8. Practice Questions (Beginner to GATE Level)

### Questions
1. *(Polynomial subspace)* Find `dim {p ∈ P₄ : p(1) = 0 and p(−1) = 0}`.
2. *(Integral constraint)* Find a basis and dimension of `W = {p ∈ P₃ : ∫₋₁¹ p(x) dx = 0}`.
3. *(GATE-style, Grassmann's Formula)* In `ℝ⁴`, let `U = {(x₁, x₂, x₃, x₄) : x₁ = x₂}` and `W = {(x₁, x₂, x₃, x₄) : x₃ = x₄}`. Find `dim(U ∩ W)` and `dim(U + W)`.
4. *(GATE-style, Commuting Matrices)* Find the dimension of the subspace of `2 × 2` real matrices that commute with `A = [[1, 1], [0, 1]]`.
5. *(Classic Trap)* Is `W = {A ∈ M₂ₓ₂(ℝ) : A² = 0}` (the set of nilpotent `2 × 2` matrices) a subspace of `M₂ₓ₂(ℝ)`?
6. *(GATE-style, Dimension Bound)* `U` and `W` are both `3`-dimensional subspaces of `ℝ⁵`. What is the **minimum** possible value of `dim(U ∩ W)`? What is the **maximum**?
7. *(Conceptual)* Can `ℝ²` be written as the union of finitely many proper subspaces?
8. *(GATE-style)* For `n ≥ 2`, find `dim {x ∈ ℝⁿ : ∑ᵢ₌₁ⁿ xᵢ = 0 and ∑ᵢ₌₁ⁿ (−1)ⁱ xᵢ = 0}`.
9. *(Direct Sum Decomposition)* Express `M = [[1, 4], [2, 3]]` as the sum of a symmetric matrix and a skew-symmetric matrix. Why is `Mₙₓₙ(ℝ) = Symₙ ⊕ Skewₙ`?
10. *(Non-homogeneous System)* For `b ≠ 0`, is `{x ∈ ℝⁿ : Ax = b}` a subspace?

---

### Detailed Solutions

1. **`dim = 3`.**
   - `dim P₄ = 5` (since `P₄` has basis `{1, x, x², x³, x⁴}`).
   - The conditions `p(1) = 0` and `p(−1) = 0` are two linear homogeneous equations in the coefficients of `p`.
   - Are they independent? Yes: `p(x) = x + 1` satisfies `p(−1) = 0` but `p(1) = 2 ≠ 0`, and `p(x) = x − 1` satisfies `p(1) = 0` but `p(−1) = −2 ≠ 0`.
   - Thus `dim = 5 − 2 = 3`. *(Alternatively, `p(x) = (x² − 1)q(x)` where `q ∈ P₂`, and `dim P₂ = 3`.)*

2. **Basis: `{x, 3x² − 1, x³}` (or `{x, x² − 1/3, x³}`); `dim W = 3`.**
   - `dim P₃ = 4`. The map `p ↦ ∫₋₁¹ p(x) dx` is a nonzero linear functional (`∫₋₁¹ 1 dx = 2 ≠ 0`), so its kernel has dimension `4 − 1 = 3`.
   - Let `p(x) = a + bx + cx² + dx³`. Then `∫₋₁¹ p(x) dx = 2a + 2c/3 = 0 ⇒ a = −c/3`.
   - Substituting `a = −c/3` gives `p(x) = bx + c(x² − 1/3) + dx³`.
   - Thus `{x, 3x² − 1, x³}` is a basis of size `3`.

3. **`dim(U ∩ W) = 2`, `dim(U + W) = 4` (so `U + W = ℝ⁴`).**
   - `U` has 1 linear constraint (`x₁ − x₂ = 0`), so `dim U = 4 − 1 = 3`.
   - `W` has 1 linear constraint (`x₃ − x₄ = 0`), so `dim W = 4 − 1 = 3`.
   - `U ∩ W` has both constraints (`x₁ = x₂` and `x₃ = x₄`), which are clearly independent (involving disjoint variables), so `dim(U ∩ W) = 4 − 2 = 2`.
   - By Grassmann's formula: `dim(U + W) = 3 + 3 − 2 = 4`.

4. **`dim = 2`.**
   - Let `B = [[a, b], [c, d]]`. Compute both products:
     `BA = [[a, b], [c, d]] [[1, 1], [0, 1]] = [[a, a + b], [c, c + d]]`  
     `AB = [[1, 1], [0, 1]] [[a, b], [c, d]] = [[a + c, b + d], [c, d]]`
   - Setting `BA = AB` entrywise:
     `a = a + c ⇒ c = 0`, and `a + b = b + d ⇒ a = d` (with `b` free).
   - So `B = [[a, b], [0, a]] = a[[1, 0], [0, 1]] + b[[0, 1], [0, 0]]`, giving dimension **`2`**.

5. **No.**
   - Take `A = [[0, 1], [0, 0]]` (`A² = 0`) and `B = [[0, 0], [1, 0]]` (`B² = 0`).
   - Their sum is `A + B = [[0, 1], [1, 0]]`, and `(A + B)² = [[1, 0], [0, 1]] = I ≠ 0`.
   - So `W` is not closed under addition.

6. **Minimum `dim(U ∩ W) = 1`; Maximum `dim(U ∩ W) = 3`.**
   - **Minimum:** `dim(U ∩ W) = dim U + dim W − dim(U + W) ≥ 3 + 3 − 5 = 1` (since `U + W ⊆ ℝ⁵ ⇒ dim(U + W) ≤ 5`). This is achieved when `U = span{e₁, e₂, e₃}` and `W = span{e₃, e₄, e₅}`.
   - **Maximum:** Since `U ∩ W ⊆ U`, `dim(U ∩ W) ≤ dim U = 3` (achieved when `U = W`).

7. **No.**
   - Proper subspaces of `ℝ²` are `{0}` and lines through the origin.
   - Any finite union of lines through the origin leaves out infinitely many other slopes (e.g., if `k` lines have slopes `m₁, …, mₖ`, choose a slope `m` different from all of them—the point `(1, m)` is not in the union).
   - *(Note: This relies on `ℝ` being infinite. Over a finite field like `𝔽₂`, `𝔽₂²` IS the union of its 3 one-dimensional subspaces!)*

8. **`dim = n − 2`.**
   - The two equations correspond to the coefficient vectors `r₁ = (1, 1, 1, 1, …)` and `r₂ = (−1, 1, −1, 1, …)`.
   - For `n ≥ 2`, the first two coordinates of `r₁` and `r₂` are `(1, 1)` and `(−1, 1)`, which are not multiples of each other.
   - Hence the two constraints are linearly independent, giving `dim = n − 2`.

9. **`M = [[1, 3], [3, 3]] + [[0, 1], [−1, 0]]`.**
   - Any square matrix `M` splits uniquely into `M = ½(M + Mᵀ) + ½(M − Mᵀ)`:
     - Symmetric part: `½([[1, 4], [2, 3]] + [[1, 2], [4, 3]]) = [[1, 3], [3, 3]]`
     - Skew-symmetric part: `½([[1, 4], [2, 3]] − [[1, 2], [4, 3]]) = [[0, 1], [−1, 0]]`
   - Why direct sum? Every `M` can be written as `S + K` (`Symₙ + Skewₙ = Mₙₓₙ`), and if `M ∈ Symₙ ∩ Skewₙ`, then `M = Mᵀ = −M ⇒ M = 0`. Also `n(n+1)/2 + n(n−1)/2 = n²`.

10. **No.**
    - Plugging in `x = 0` gives `A·0 = 0 ≠ b` (since `b ≠ 0`). Thus `0` is not in the set.
>>>>>>> db3711882e6df82cceb27e16030844a3db4be90a
