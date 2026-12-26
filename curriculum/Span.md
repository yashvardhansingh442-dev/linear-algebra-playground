# 🌐 Span
<<<<<<< HEAD
> *Span answers one question: what can you build from these vectors?*

**Guide 3 of 4** · Previous: Subspaces · Next: Linear Dependence

## Contents
1. Linear combinations · 2. Definition · 3. Geometry · 4. Properties · 5. Membership test · 6. Spanning sets · 7. Traps · 8. Questions

---

## 1. Linear combinations
A linear combination of v₁, …, vₖ is c₁v₁ + c₂v₂ + … + cₖvₖ.

## 2. Definition
**span(S)** is the set of all finite linear combinations of vectors in S. By convention span(∅) = {0}.

## 3. Geometry in ℝ³

| Vectors | Span |
|---------|------|
| One nonzero vector | a line through the origin |
| Two non-parallel vectors | a plane through the origin |
| Three non-coplanar vectors | all of ℝ³ |

## 4. Properties
- span(S) is a **subspace**, and the **smallest** one containing S.
- S ⊆ T ⇒ span(S) ⊆ span(T).
- span(span(S)) = span(S).
- Adding v leaves the span unchanged **iff** v ∈ span(S).
- Swapping, scaling by c ≠ 0, or adding a multiple of one vector to another keeps the span.

## 5. Is b in the span?
Put the vectors as columns of A and solve **Ax = b**.

> b ∈ span ⇔ rank(A) = rank([A | b])

**Worked example.** Is (3, 5) in span{(1,1), (1,2)}? Solve a + b = 3, a + 2b = 5. So a = 1, b = 2. **Yes.**

## 6. Spanning sets
S **spans** V if span(S) = V.
- In ℝᵐ, the columns of A span ℝᵐ **iff rank A = m**.
- A spanning set needs at least dim V vectors.
- Every spanning set of a finite-dimensional space contains a basis.

## 7. Common traps
- S has finitely many vectors, but span(S) over ℝ is infinite unless it is {0}.
- Having dim V vectors does not guarantee spanning.
- span(S ∩ T) need not equal span(S) ∩ span(T).

---

## 🧠 Advanced questions
1. Find the equation of span{(1,2,3), (4,5,6), (7,8,9)}.
2. For which k is (1,k,5) in span{(1,−3,2), (2,−1,1)}?
3. Do {1+x, 1−x, x²+x} span P₂?
4. Give S, T where span(S) ∩ span(T) ≠ span(S ∩ T).
5. Over 𝔽₂, how many vectors are in span{1100, 0110, 1010}?
6. When do the columns of an m×n matrix span ℝᵐ?
7. If {u,v,w} spans V, does {u, u+v, u+v+w}?
8. How are Col(AB) and Col(A) related?
9. Find dim span{cos²x, sin²x, cos 2x, 1}.
10. When is b in the column space of [[1,1],[2,3],[3,4]]?

### ✅ Answers
1. **x − 2y + z = 0**, a plane.
2. The first and third coordinates give a = 3, b = −1, so **k = −8**.
3. Yes. They are three independent vectors in a 3-dimensional space.
4. S = {(1,0),(0,1)}, T = {(1,1)}. The left side is a line, the right is {0}.
5. The third is the sum of the first two, so 2² = **4**.
6. When rank = m (so n ≥ m).
7. Yes. u, v, w can be recovered by subtraction.
8. Col(AB) ⊆ Col(A), with equality if B has full row rank.
9. **2**.
10. When **b₃ = b₁ + b₂**.
=======
> *Span answers one fundamental question: "Using only addition and scaling, what is the entire universe of vectors I can build from this starting set?"*

**Guide 3 of 4** · Previous: [Subspace.md](Subspace.md) · Next: [Linear-dependence-&-independence.md](Linear-dependence-&-independence.md)

## Contents
1. [Intuition: Linear Combinations](#1-intuition-linear-combinations)
2. [Formal Definition of Span](#2-formal-definition-of-span)
3. [Geometry of Span in ℝ² and ℝ³](#3-geometry-of-span-in-ℝ²-and-ℝ³)
4. [Core Properties of Span](#4-core-properties-of-span)
5. [Membership Test: Is `b` in `span(S)`? (Rouché–Capelli)](#5-membership-test-is-b-in-spans-rouchécapelli)
6. [GATE Focus: Spanning Sets, Rank & Column Space](#6-gate-focus-spanning-sets-rank--column-space)
7. [Common Traps & Conceptual Pitfalls](#7-common-traps--conceptual-pitfalls)
8. [Practice Questions (Beginner to GATE Level)](#8-practice-questions-beginner-to-gate-level)

---

## 1. Intuition: Linear Combinations
Suppose you have two vectors `v₁` and `v₂`. You are allowed to stretch/shrink each one by any scalar (`c₁` and `c₂`) and add the results together:
`c₁v₁ + c₂v₂`

This expression is called a **linear combination** of `v₁` and `v₂`. More generally, a linear combination of vectors `v₁, v₂, …, vₖ ∈ V` is any expression of the form:
`c₁v₁ + c₂v₂ + … + cₖvₖ` where `c₁, …, cₖ ∈ F`.

Think of `v₁, …, vₖ` as your "building blocks" (ingredients) and `c₁, …, cₖ` as the "amounts" of each ingredient.

---

## 2. Formal Definition of Span
Let `S ⊆ V` be a subset of a vector space `V` over a field `F`. The **span** of `S`, written `span(S)`, is the set of **all finite linear combinations** of vectors from `S`:
> `span(S) = { c₁v₁ + … + cₖvₖ : k ≥ 0, vᵢ ∈ S, cᵢ ∈ F }`

- **Empty set convention:** `span(∅) = {0}` (the zero subspace).
- **Why "finite" linear combinations?** Even if `S` is infinite (like `{1, x, x², x³, …}` in the space of all polynomials), a linear combination only uses finitely many vectors at a time.

---

## 3. Geometry of Span in ℝ² and ℝ³
In `ℝ³`, depending on how the vectors are oriented, `span(S)` is always a flat geometric object passing through the origin:

| Starting Vectors in `ℝ³` | What `span(S)` Looks Like | Dimension |
|--------------------------|---------------------------|-----------|
| `{0}` (only zero vector) | Just the origin `(0, 0, 0)` | `0` |
| One nonzero vector `{v₁}` | A **line** through the origin | `1` |
| Two non-parallel vectors `{v₁, v₂}` | A **plane** through the origin | `2` |
| Two parallel vectors `{v₁, 2v₁}` (`v₁ ≠ 0`) | Still just a **line** through the origin! | `1` |
| Three non-coplanar vectors `{v₁, v₂, v₃}` | All of **`ℝ³`** | `3` |

Notice that adding a vector that already lies in the same line or plane does **not** make the span bigger!

---

## 4. Core Properties of Span
1. **`span(S)` is always a subspace of `V`**—in fact, it is the **smallest** subspace of `V` containing `S` (the intersection of all subspaces containing `S`).
2. **Monotonicity:** If `S ⊆ T`, then `span(S) ⊆ span(T)`.
3. **Idempotence:** `span(span(S)) = span(S)` (taking linear combinations of linear combinations gives nothing new).
4. **Redundancy rule:** Adding a vector `v` to `S` leaves the span unchanged (`span(S ∪ {v}) = span(S)`) **if and only if** `v ∈ span(S)`.
5. **Elementary operations preserve span:** Swapping two vectors, multiplying a vector by `c ≠ 0`, or adding a multiple of one vector to another does **not** change `span(S)`.

---

## 5. Membership Test: Is `b` in `span(S)`? (Rouché–Capelli)
Given vectors `v₁, …, vₖ ∈ ℝᵐ` and a target vector `b ∈ ℝᵐ`, how do we check if `b ∈ span{v₁, …, vₖ}`?

By definition, `b ∈ span{v₁, …, vₖ}` means there exist scalars `x₁, …, xₖ` such that:
`x₁v₁ + x₂v₂ + … + xₖvₖ = b`

Put `v₁, …, vₖ` as the **columns** of an `m × k` matrix `A`. Then this vector equation is literally the matrix equation **`Ax = b`**!

> **GATE Key Equivalence (Rouché–Capelli Theorem):**
> `b ∈ span{v₁, …, vₖ}`  ⇔  `b ∈ Col(A)`  ⇔  `Ax = b` is **consistent**  ⇔  **`rank(A) = rank([A | b])`**

### Worked Example
**Is `b = (3, 5)` in `span{(1, 1), (1, 2)}`?**
- Set `a(1, 1) + b(1, 2) = (3, 5)`, which gives:
  `a + b = 3`  
  `a + 2b = 5`
- Subtract the first equation from the second: `b = 2`. Then `a = 3 − 2 = 1`.
- Check: `1(1, 1) + 2(1, 2) = (3, 5)`. **Yes**, `(3, 5)` is in the span!

---

## 6. GATE Focus: Spanning Sets, Rank & Column Space
We say `S` **spans `V`** (or `S` is a **spanning set** / **generating set** of `V`) if `span(S) = V`.

### Crucial Facts for GATE
1. **Matrix columns spanning `ℝᵐ`:**  
   Let `A` be an `m × n` matrix. The columns of `A` span `ℝᵐ` **if and only if `rank(A) = m`** (full row rank).
   - This requires `n ≥ m` (at least as many columns as rows).
   - Every row of `A` has a pivot in RREF, and `Ax = b` has at least one solution for **every** `b ∈ ℝᵐ`.
2. **Minimum size of a spanning set:**  
   Any spanning set of `V` must contain **at least `dim V`** vectors.
3. **Reduction to a basis:**  
   Every finite spanning set of `V` contains a **basis** of `V` (you can throw away redundant vectors until it becomes linearly independent).
4. **Column space of a product (`Col(AB)`):**  
   Since every column of `AB` is a linear combination of the columns of `A`:
   > **`Col(AB) ⊆ Col(A)`**, and **`rank(AB) ≤ min(rank(A), rank(B))`**
   If `B` has full row rank (e.g., `B` is invertible), then `Col(AB) = Col(A)`.

---

## 7. Common Traps & Conceptual Pitfalls
1. **Finite set vs. infinite span:** `S` can have finitely many vectors (say `2` vectors), yet `span(S)` over `ℝ` has **infinitely many** vectors (unless `S ⊆ {0}`).
2. **Having `dim V` vectors does NOT guarantee spanning:** Two parallel vectors in `ℝ²` (like `(1, 2)` and `(2, 4)`) have size `2 = dim ℝ²`, but they only span a line, not `ℝ²`.
3. **Span does NOT distribute over intersection:** In general, `span(S ∩ T) ≠ span(S) ∩ span(T)` (we only always have `span(S ∩ T) ⊆ span(S) ∩ span(T)`).
4. **Row operations change `Col(A)`:** Row-reducing `A` keeps the **row space** and **null space** the same, but **changes the column space**! Always use the original columns of `A` for `Col(A)`.

---

## 8. Practice Questions (Beginner to GATE Level)

### Questions
1. *(Geometry)* Find the Cartesian equation of `span{(1, 2, 3), (4, 5, 6), (7, 8, 9)}` in `ℝ³`.
2. *(Membership)* For which value(s) of `k` is `(1, k, 5)` in `span{(1, −3, 2), (2, −1, 1)}`?
3. *(Polynomials)* Do the polynomials `{1 + x, 1 − x, x² + x}` span `P₂`?
4. *(Counterexample)* Give explicit sets `S` and `T` in `ℝ²` such that `span(S) ∩ span(T) ≠ span(S ∩ T)`.
5. *(GATE-style, Finite Fields)* Over `𝔽₂`, how many vectors are in `span{1100, 0110, 1010}`?
6. *(GATE-style, Rank)* Let `A` be an `m × n` matrix. When do the columns of `A` span `ℝᵐ`, and when does `Ax = b` have a **unique** solution for every `b ∈ ℝᵐ`?
7. *(Basis Transformation)* If `{u, v, w}` spans `V`, does `{u, u + v, u + v + w}` also span `V`?
8. *(GATE-style, Matrix Products)* How are `Col(AB)` and `Col(A)` related? Give an example where `Col(AB) ⊊ Col(A)`.
9. *(Trigonometric Functions)* Find `dim span{cos² x, sin² x, cos 2x, 1}`.
10. *(GATE-style, Column Space Condition)* When is `b = (b₁, b₂, b₃)ᵀ` in the column space of `A = [[1, 1], [2, 3], [3, 4]]`?

---

### Detailed Solutions

1. **`x − 2y + z = 0` (a plane through the origin).**
   - Notice `(7, 8, 9) = 2(4, 5, 6) − (1, 2, 3)`, so the third vector is redundant and the span is generated by `(1, 2, 3)` and `(4, 5, 6)`.
   - Since `(1, 2, 3)` and `(4, 5, 6)` are not multiples of each other, they span a 2D plane.
   - Normal vector via cross product: `(1, 2, 3) × (4, 5, 6) = (12 − 15, 12 − 6, 5 − 8) = (−3, 6, −3) = −3(1, −2, 1)`.
   - Thus the plane equation is **`x − 2y + z = 0`**. (Check: `1 − 4 + 3 = 0`, `4 − 10 + 6 = 0`, `7 − 16 + 9 = 0`.)

2. **`k = −8`.**
   - Set `a(1, −3, 2) + b(2, −1, 1) = (1, k, 5)`:
     - Coordinate 1: `a + 2b = 1`
     - Coordinate 3: `2a + b = 5`
   - Solving: multiply the second by `2` (`4a + 2b = 10`) and subtract the first (`3a = 9 ⇒ a = 3`). Then `b = 5 − 2(3) = −1`.
   - Plug into Coordinate 2: `k = −3a − b = −3(3) − (−1) = −9 + 1 = −8`.

3. **Yes.**
   - `dim P₂ = 3`. We can check whether `1, x, x²` can be built from `{1 + x, 1 − x, x² + x}`:
     - `1 = ½(1 + x) + ½(1 − x)`
     - `x = ½(1 + x) − ½(1 − x)`
     - `x² = (x² + x) − x = (x² + x) − ½(1 + x) + ½(1 − x)`
   - Since every basis vector of `P₂` is in the span, the set spans `P₂`.

4. **Example: `S = {(1, 0), (0, 1)}` and `T = {(1, 1)}`.**
   - `span(S) = ℝ²` and `span(T) = span{(1, 1)}` (the line `y = x`).
   - So `span(S) ∩ span(T) = span{(1, 1)}` (a 1D line).
   - Meanwhile, `S ∩ T = ∅`, so `span(S ∩ T) = span(∅) = {(0, 0)}`.
   - Clearly, a line `≠ {(0, 0)}`.

5. **`4` vectors.**
   - Over `𝔽₂`, addition is XOR (`1 + 1 = 0`). Notice `1100 + 0110 = 1010`, so the third vector is in the span of the first two.
   - The first two vectors `1100` and `0110` are linearly independent (neither is `0` and they are not equal), so `dim span = 2`.
   - A 2-dimensional space over `𝔽₂` has `2² = 4` vectors: `{0000, 1100, 0110, 1010}`.

6. **Columns span `ℝᵐ` ⇔ `rank(A) = m` (requires `n ≥ m`). Unique solution for every `b` ⇔ `rank(A) = m = n` (i.e., `A` is square and invertible).**
   - Spanning `ℝᵐ` guarantees *existence* of a solution (`rank(A) = m`).
   - *Uniqueness* requires `Null(A) = {0}`, i.e., `rank(A) = n`.
   - Both together require `m = n = rank(A)`.

7. **Yes.**
   - Every linear combination of `{u, v, w}` can be rewritten using `{u, u + v, u + v + w}` because we can recover `u, v, w` by subtraction:
     - `u = (u)`
     - `v = (u + v) − u`
     - `w = (u + v + w) − (u + v)`
   - Since `{u, v, w} ⊆ span{u, u + v, u + v + w}`, we get `V = span{u, v, w} ⊆ span{u, u + v, u + v + w} ⊆ V`.

8. **`Col(AB) ⊆ Col(A)`, with equality whenever `B` has full row rank.**
   - Every column of `AB` is `A(col_j(B))`, which is a linear combination of the columns of `A`, hence in `Col(A)`.
   - Strict subset example: let `A = I₂` (`Col(A) = ℝ²`) and `B = [[1, 0], [0, 0]]`. Then `AB = B`, so `Col(AB)` is only the x-axis `⊊ ℝ²`.

9. **`dim = 2`.**
   - Use the trig identities `cos² x + sin² x = 1` and `cos 2x = cos² x − sin² x`:
     - `cos² x = ½(1 + cos 2x)`
     - `sin² x = ½(1 − cos 2x)`
   - So all four functions lie in `span{1, cos 2x}`.
   - Are `1` and `cos 2x` linearly independent? Yes: if `a·1 + b·cos 2x = 0` for all `x`, plugging `x = 0` gives `a + b = 0` and `x = π/2` gives `a − b = 0`, so `a = b = 0`.
   - Thus `dim = 2`.

10. **When `b₃ = b₁ + b₂`.**
    - Notice row 3 of `A` is `(3, 4) = (1, 1) + (2, 3) = row 1 + row 2`.
    - For `Ax = b` to be consistent, `b` must satisfy the same relation: `b₃ = b₁ + b₂`.
    - Since rows 1 and 2 are independent (`det [[1, 1], [2, 3]] = 1 ≠ 0`), `rank(A) = 2`, and `b₃ = b₁ + b₂` is both necessary and sufficient.
>>>>>>> db3711882e6df82cceb27e16030844a3db4be90a
