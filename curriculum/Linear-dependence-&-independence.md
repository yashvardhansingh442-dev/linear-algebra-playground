# 🔗 Linear Dependence and Independence
<<<<<<< HEAD
> *A set is independent when no vector in it is redundant.*

**Guide 4 of 4** · Previous: Span

## Contents
1. Definition · 2. Quick facts · 3. Testing methods · 4. Worked example · 5. Functions · 6. Link to span · 7. Traps · 8. Questions

---

## 1. Definition
Consider c₁v₁ + … + cₖvₖ = 0.
- **Independent:** the only solution is all cᵢ = 0.
- **Dependent:** some solution has a nonzero cᵢ.

For k ≥ 2, dependent means at least one vector is a combination of the others.

## 2. Quick facts
- A set containing **0** is dependent.
- One nonzero vector is independent.
- Two vectors are dependent iff one is a multiple of the other.
- More than n vectors in an n-dimensional space are dependent.
- Subsets of independent sets are independent.

## 3. Testing methods

| Situation | Test |
|-----------|------|
| n vectors in ℝⁿ | independent ⇔ det ≠ 0 |
| k vectors in ℝⁿ | independent ⇔ rank = k |
| Functions | nonzero Wronskian at one point ⇒ independent |
| Orthogonal nonzero vectors | always independent |

## 4. Worked example
Test (1,2,3), (2,3,4), (3,5,7). The third equals the sum of the first two: v₁ + v₂ − v₃ = 0. So the set is **dependent**, with rank 2.

## 5. Functions
An identity must hold for **every** x. Since sin²x + cos²x − 1 = 0, the set {sin²x, cos²x, 1} is dependent.

## 6. Link to span

| | Spanning | Independent |
|---|----------|-------------|
| Meaning | enough vectors | no redundancy |
| Size in dim n | at least n | at most n |
| Matrix (columns) | full row rank | full column rank |

A **basis** is both. With exactly n vectors in dimension n, either property implies the other.

## 7. Common traps
- Pairwise independence does not give independence: (1,0), (0,1), (1,1).
- A zero Wronskian does **not** prove dependence.
- The answer can change with the field.

---

## 🧠 Advanced questions
1. Test (1,1,0), (0,1,1), (1,0,1) over ℝ and over 𝔽₂.
2. Show that eˣ, e²ˣ, e³ˣ are independent.
3. Are x² and x|x| dependent on [−1,1]?
4. v₁..v₄ are independent. Find the rank of {v₁−v₂, v₂−v₃, v₃−v₄, v₄−v₁}.
5. For which k are (1,1,1), (1,2,3), (1,4,k) dependent?
6. Show eigenvectors u, v for distinct eigenvalues λ, μ are independent.
7. If A²v ≠ 0 and A³v = 0, are v, Av, A²v independent?
8. What is the largest independent set of 3×3 upper triangular matrices?
9. If Av₁..Avₖ are independent, must v₁..vₖ be?
10. How many 2-element independent sets are there in 𝔽₂³?

### ✅ Answers
1. Independent over ℝ (det = 2), dependent over 𝔽₂ (the three sum to 0).
2. Wronskian = 2e⁶ˣ ≠ 0.
3. Independent. a x² + b x|x| = 0 at x = ±1 gives a = b = 0.
4. **3**, since the four sum to 0 and the first three are independent.
5. det = k − 7, so **k = 7**.
6. From au + bv = 0, apply A and subtract λ times the original: b(μ−λ)v = 0, so b = 0, then a = 0.
7. Yes. Apply A² to a relation to kill all but the first coefficient, then apply A.
8. **6**.
9. Yes. Any relation among the vᵢ maps to one among the Avᵢ.
10. Any two distinct nonzero vectors work: C(7,2) = **21**.
=======
> *A set of vectors is linearly independent when no vector in the set is redundant—you cannot build any one of them out of the others.*

**Guide 4 of 4** · Previous: [Span.md](Span.md)

## Contents
1. [Intuition & Formal Definition](#1-intuition--formal-definition)
2. [Quick Structural Facts](#2-quick-structural-facts)
3. [How to Test for Independence (4 Methods)](#3-how-to-test-for-independence-4-methods)
4. [Worked Examples](#4-worked-examples)
5. [Independence in Function Spaces & The Wronskian](#5-independence-in-function-spaces--the-wronskian)
6. [GATE Focus: Span vs. Independence vs. Basis vs. Invertibility](#6-gate-focus-span-vs-independence-vs-basis-vs-invertibility)
7. [Common Traps & Conceptual Pitfalls](#7-common-traps--conceptual-pitfalls)
8. [Practice Questions (Beginner to GATE Level)](#8-practice-questions-beginner-to-gate-level)

---

## 1. Intuition & Formal Definition
Suppose you are given a list of vectors `v₁, v₂, …, vₖ`. If one of them (say `v₃`) can be written as a combination of the others (`v₃ = 2v₁ − v₂`), then `v₃` adds **zero new span**—it is redundant. Moving `v₃` to the left gives a **nontrivial** way to make **0**: `2v₁ − v₂ − 1·v₃ = 0`.

This motivates the formal definition:

Consider the homogeneous vector equation:
> `c₁v₁ + c₂v₂ + … + cₖvₖ =` **0**

- **Linearly Independent (LI):** The **only** solution is the trivial solution `c₁ = c₂ = … = cₖ = 0`.
- **Linearly Dependent (LD):** There exists a **nontrivial** solution—at least one scalar `cᵢ ≠ 0`.

*(For `k ≥ 2`, linear dependence is equivalent to: at least one vector in the set can be written as a linear combination of the others. Also, by convention, the empty set `∅` is linearly independent.)*

---

## 2. Quick Structural Facts
1. **Any set containing `0` is dependent:** Take `1 · 0 = 0` (the coefficient `1` is nonzero!).
2. **A single vector `{v}` is independent iff `v ≠ 0`.**
3. **Two vectors `{u, v}` are dependent iff one is a scalar multiple of the other** (collinear).
4. **Pigeonhole Principle (Max size):** In an `n`-dimensional space, **any set of more than `n` vectors is automatically dependent**.
5. **Subsets & Supersets:**
   - Every subset of an **independent** set is **independent**.
   - Every superset of a **dependent** set is **dependent**.
6. **Unique representation:** `{v₁, …, vₖ}` is independent **iff** every vector in `span{v₁, …, vₖ}` has a **unique** representation as `c₁v₁ + … + cₖvₖ`.

---

## 3. How to Test for Independence (4 Methods)

| Situation | Test | Why It Works |
|-----------|------|--------------|
| **`n` vectors in `ℝⁿ`** | Put as columns (or rows) of `n × n` matrix `A`. **Independent ⇔ `det(A) ≠ 0`** | `Ax = 0` has only `x = 0` iff `A` is invertible. |
| **`k` vectors in `ℝⁿ`** (`k ≤ n`) | Put as columns of `n × k` matrix `A`. **Independent ⇔ `rank(A) = k`** | `nullity(A) = k − rank(A) = 0` iff `rank(A) = k`. |
| **Differentiable functions** `f₁, …, fₖ` | Compute the **Wronskian** `W(x) = det([fᵢ⁽ʲ⁾(x)])`. **`W(x₀) ≠ 0` at some `x₀` ⇒ Independent** | A nontrivial relation `Σ cᵢfᵢ = 0` would give a nontrivial solution to `M(x₀)c = 0`. |
| **Orthogonal nonzero vectors** (in an inner product space) | **Always independent!** | Taking inner product of `Σ cᵢvᵢ = 0` with `vⱼ` gives `cⱼ‖vⱼ‖² = 0 ⇒ cⱼ = 0`. |

---

## 4. Worked Examples

### Example 1: Vectors in `ℝ³`
**Test whether `v₁ = (1, 2, 3)`, `v₂ = (2, 3, 4)`, `v₃ = (3, 5, 7)` are independent.**
- **Spot the pattern:** `v₁ + v₂ = (1 + 2, 2 + 3, 3 + 4) = (3, 5, 7) = v₃`.
- So `1·v₁ + 1·v₂ − 1·v₃ = 0` with nonzero coefficients `(1, 1, −1)`.
- **Conclusion:** **Linearly dependent** (and `rank = 2`).

### Example 2: Using Rank / Row Reduction
**Test `v₁ = (1, 0, 1)`, `v₂ = (0, 1, 1)`, `v₃ = (1, 1, 0)` over `ℝ`.**
- Form `A = [[1, 0, 1], [0, 1, 1], [1, 1, 0]]`.
- `det(A) = 1(0 − 1) − 0 + 1(0 − 1) = −2 ≠ 0` (or row-reduce to 3 pivots).
- **Conclusion:** **Linearly independent** over `ℝ`.

---

## 5. Independence in Function Spaces & The Wronskian
To show functions `f₁(x), …, fₖ(x)` are **dependent** on an interval `I`, the relation `c₁f₁(x) + … + cₖfₖ(x) = 0` must hold **identically for every `x ∈ I`**, not just at one or two points.
- *Example:* `sin² x + cos² x − 1 = 0` for all `x ∈ ℝ`, so `{sin² x, cos² x, 1}` is **dependent**.
- *Counter-check:* `{x, x²}` is **independent** on `ℝ` even though `x − x² = 0` at `x = 0` and `x = 1`—it does not hold for all `x`!

### The Wronskian Test (For `(k − 1)`-times differentiable functions)
`W(f₁, …, fₖ)(x) = det([[f₁, f₂, …, fₖ], [f₁′, f₂′, …, fₖ′], …, [f₁⁽ᵏ⁻¹⁾, …, fₖ⁽ᵏ⁻¹⁾]])`
- If `W(x₀) ≠ 0` for **at least one** `x₀ ∈ I`, the functions are **linearly independent** on `I`.
- **Warning:** `W(x) ≡ 0` on `I` does **NOT** automatically prove dependence for arbitrary smooth/differentiable functions! *(It only implies dependence if the functions are solutions to the same `k`-th order homogeneous linear ODE with continuous coefficients, or analytic.)*

---

## 6. GATE Focus: Span vs. Independence vs. Basis vs. Invertibility
This comparison table is the heart of linear algebra for GATE:

| Property | Spanning `V` | Linearly Independent | Basis of `V` (both!) |
|----------|--------------|----------------------|----------------------|
| **Meaning** | Enough vectors to build all of `V` | No redundant vectors | Minimal spanning set / Maximal independent set |
| **Size when `dim V = n`** | At least `n` (`k ≥ n`) | At most `n` (`k ≤ n`) | Exactly `n` (`k = n`) |
| **Matrix `A` (`m × n`, columns)** | **Full row rank** (`rank(A) = m`) | **Full column rank** (`rank(A) = n`) | Square & invertible (`rank(A) = m = n`) |
| **System `Ax = b`** | Always has **≥ 1** solution | Always has **≤ 1** solution | Always has a **unique** solution |
| **Null space `Null(A)`** | — | `Null(A) = {0}` | `Null(A) = {0}` and `Col(A) = ℝᵐ` |

### The "2-for-1" Theorem (Square Matrices / `n` Vectors in `dim n`)
If `V` has dimension `n` and you have **exactly `n` vectors**, then **either property implies the other**:
> `n` linearly independent vectors in `V` **automatically span `V`** (hence form a basis).  
> `n` vectors that span `V` are **automatically linearly independent** (hence form a basis).

---

## 7. Common Traps & Conceptual Pitfalls
1. **Pairwise independence ≠ mutual independence:** `(1, 0)`, `(0, 1)`, `(1, 1)` are pairwise independent (no two are multiples of each other), yet `(1, 0) + (0, 1) − (1, 1) = 0`, so the set of three is **dependent**.
2. **Zero Wronskian does NOT prove dependence:** On `[−1, 1]`, `f(x) = x²` and `g(x) = x|x|` are both differentiable everywhere, have `W(x) = 0` for all `x ∈ [−1, 1]`, yet are **linearly independent**!
3. **Dependence depends on the field `F`:**
   - `{1, i}` is **independent** over `ℝ`, but **dependent** over `ℂ` (since `i·1 + (−1)·i = 0`).
   - `{(1,1,0), (0,1,1), (1,0,1)}` is **independent** over `ℝ`, but **dependent** over `𝔽₂`.
4. **Linear independence of `Av₁, …, Avₖ` vs. `v₁, …, vₖ`:**
   - If `Av₁, …, Avₖ` are independent, then `v₁, …, vₖ` **must** be independent.
   - The converse is **false** unless `A` has trivial null space (`Null(A) = {0}` / full column rank).

---

## 8. Practice Questions (Beginner to GATE Level)

### Questions
1. *(Field Dependence)* Test whether `(1, 1, 0)`, `(0, 1, 1)`, `(1, 0, 1)` are linearly independent over `ℝ`, and over `𝔽₂`.
2. *(Wronskian)* Show that `eˣ, e²ˣ, e³ˣ` are linearly independent on `ℝ`.
3. *(GATE-style, Wronskian Trap)* Are `f(x) = x²` and `g(x) = x|x|` linearly dependent or independent on `[−1, 1]`? What is their Wronskian?
4. *(GATE-style, Rank)* Suppose `v₁, v₂, v₃, v₄` are linearly independent vectors. Find the rank (dimension of the span) of `{v₁ − v₂, v₂ − v₃, v₃ − v₄, v₄ − v₁}`.
5. *(Determinant Parameter)* For which value(s) of `k` are `(1, 1, 1)`, `(1, 2, 3)`, and `(1, 4, k)` linearly dependent in `ℝ³`?
6. *(GATE-style, Eigenvalues)* Prove that if `u` and `v` are eigenvectors of a matrix `A` corresponding to **distinct** eigenvalues `λ ≠ μ`, then `u` and `v` are linearly independent.
7. *(GATE-style, Nilpotent Operator)* Suppose `A` is a square matrix and `v` is a vector such that `A²v ≠ 0` and `A³v = 0`. Are `v, Av, A²v` linearly independent?
8. *(Matrix Space)* What is the maximum number of linearly independent `3 × 3` upper triangular matrices?
9. *(GATE-style, Linear Maps)* Let `A` be an `m × n` matrix and `v₁, …, vₖ ∈ ℝⁿ`.  
   (a) If `Av₁, …, Avₖ` are linearly independent, must `v₁, …, vₖ` be linearly independent?  
   (b) If `v₁, …, vₖ` are linearly independent, must `Av₁, …, Avₖ` be linearly independent?
10. *(GATE-style, Finite Fields)* How many `2`-element linearly independent subsets `{u, v}` exist in `𝔽₂³`?

---

### Detailed Solutions

1. **Independent over `ℝ`; Dependent over `𝔽₂`.**
   - Put them as rows/columns of `A = [[1, 1, 0], [0, 1, 1], [1, 0, 1]]`.
   - `det(A) = 1(1 − 0) − 1(0 − 1) + 0 = 2`.
   - Over `ℝ`, `det(A) = 2 ≠ 0`, so they are **independent**.
   - Over `𝔽₂`, `2 ≡ 0 (mod 2)`, and indeed `(1, 1, 0) + (0, 1, 1) + (1, 0, 1) = (2, 2, 2) ≡ (0, 0, 0)`, so they are **dependent**.

2. **Independent (via Wronskian).**
   - Compute `W(x) = det([[eˣ, e²ˣ, e³ˣ], [eˣ, 2e²ˣ, 3e³ˣ], [eˣ, 4e²ˣ, 9e³ˣ]])`.
   - Factor out `eˣ, e²ˣ, e³ˣ` from columns 1, 2, 3:
     `W(x) = e⁶ˣ · det([[1, 1, 1], [1, 2, 3], [1, 4, 9]])` (a Vandermonde determinant).
   - `det = 1(18 − 12) − 1(9 − 3) + 1(4 − 2) = 6 − 6 + 2 = 2`.
   - So `W(x) = 2e⁶ˣ ≠ 0` everywhere (e.g., `W(0) = 2 ≠ 0`), proving independence.

3. **Linearly independent on `[−1, 1]`, even though `W(x) = 0` everywhere!**
   - Suppose `a x² + b x|x| = 0` for all `x ∈ [−1, 1]`.
   - Plug in `x = 1`: `a + b = 0`.
   - Plug in `x = −1`: `a − b = 0`.
   - Adding gives `2a = 0 ⇒ a = 0`, and then `b = 0`. Thus they are **independent**.
   - Meanwhile, `g′(x) = 2|x|` everywhere, so `W(x) = x²(2|x|) − (2x)(x|x|) = 0` for all `x ∈ [−1, 1]`.

4. **`rank = 3`.**
   - Notice `(v₁ − v₂) + (v₂ − v₃) + (v₃ − v₄) + (v₄ − v₁) = 0`, so the 4 vectors are dependent (`rank ≤ 3`).
   - Check the first 3: suppose `a(v₁ − v₂) + b(v₂ − v₃) + c(v₃ − v₄) = 0`.
   - Regroup: `a v₁ + (b − a) v₂ + (c − b) v₃ − c v₄ = 0`.
   - Since `v₁, v₂, v₃, v₄` are independent, all coefficients are `0`: `a = 0`, `b − a = 0 ⇒ b = 0`, `c − b = 0 ⇒ c = 0`.
   - Thus the first 3 vectors are independent, so **`rank = 3`**.

5. **`k = 7`.**
   - Three vectors in `ℝ³` are dependent iff their determinant is `0`:
     `det([[1, 1, 1], [1, 2, 3], [1, 4, k]]) = 1(2k − 12) − 1(k − 3) + 1(4 − 2) = 2k − 12 − k + 3 + 2 = k − 7`.
   - Setting `k − 7 = 0` gives **`k = 7`**. (Indeed, `(1, 4, 7) = 3(1, 2, 3) − 2(1, 1, 1)`.)

6. **Proof by contradiction / linear combination:**
   - Suppose `au + bv = 0` *(Equation 1)*.
   - Multiply both sides on the left by `A`: `a(Au) + b(Av) = 0 ⇒ aλu + bμv = 0` *(Equation 2)*.
   - Subtract `λ` times Equation 1 from Equation 2:
     `(aλu + bμv) − (aλu + bλv) = 0 ⇒ b(μ − λ)v = 0`.
   - Since `μ ≠ λ` and `v ≠ 0` (eigenvectors are nonzero by definition), we must have `b = 0`.
   - Plugging `b = 0` into Equation 1 gives `au = 0 ⇒ a = 0` (since `u ≠ 0`). Thus `u, v` are independent.

7. **Yes, `v, Av, A²v` are linearly independent.**
   - Suppose `c₀v + c₁Av + c₂A²v = 0`.
   - Apply `A²` to both sides (using `A³v = 0` and `A⁴v = 0`):
     `c₀A²v + c₁A³v + c₂A⁴v = 0 ⇒ c₀A²v = 0`. Since `A²v ≠ 0`, **`c₀ = 0`**.
   - Now we have `c₁Av + c₂A²v = 0`. Apply `A` to both sides:
     `c₁A²v + c₂A³v = 0 ⇒ c₁A²v = 0`, so **`c₁ = 0`**.
   - Finally `c₂A²v = 0 ⇒ c₂ = 0`.

8. **`6`.**
   - The space of `3 × 3` upper triangular matrices has dimension `3(3 + 1)/2 = 6` (3 diagonal entries + 3 strictly upper-triangular entries).
   - No independent set can exceed the dimension of the space, so the maximum size is **`6`**.

9. **(a) Yes. (b) Not necessarily.**
   - **(a)** Suppose `c₁v₁ + … + cₖvₖ = 0`. Applying `A` gives `c₁Av₁ + … + cₖAvₖ = 0`. Since `Av₁, …, Avₖ` are independent, `c₁ = … = cₖ = 0`.
   - **(b)** False in general: e.g., if `A = 0` and `v₁ = (1, 0)`, then `v₁` is independent, but `Av₁ = 0` is dependent. (It holds for all independent sets iff `Null(A) = {0}`.)

10. **`21`.**
    - `𝔽₂³` has `2³ = 8` vectors, of which `7` are nonzero.
    - Over `𝔽₂`, the only scalars are `0` and `1`. Two nonzero vectors `u, v` are dependent iff one is a scalar multiple of the other—which over `𝔽₂` simply means `u = v`!
    - Therefore, **every pair of distinct nonzero vectors** in `𝔽₂³` is linearly independent.
    - Number of 2-element subsets of 7 nonzero vectors = `C(7, 2) = (7 × 6) / 2 = 21`.
>>>>>>> db3711882e6df82cceb27e16030844a3db4be90a
