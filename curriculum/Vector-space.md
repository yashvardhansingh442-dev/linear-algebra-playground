# 📐 Vector Spaces
<<<<<<< HEAD
> *A vector space is any collection of objects that you can add and scale without ever leaving the collection.*

**Guide 1 of 4** · Next: Subspaces

## Contents
1. The big idea · 2. Definition and axioms · 3. Examples and non-examples · 4. Consequences · 5. Basis and dimension · 6. Traps · 7. Cheat sheet · 8. Questions

---

## 1. The big idea
Arrows in a plane can be added tip-to-tail and stretched by numbers. Polynomials, matrices and functions can be added and scaled too. A **vector space** captures what they share, so one theorem works for all of them.

## 2. Definition
A vector space **V** over a field **F** (usually ℝ) is a set with **addition** and **scalar multiplication** satisfying, for all u, v, w ∈ V and a, b ∈ F:

| # | Axiom | Statement |
|---|-------|-----------|
| 1 | Closure (+) | u + v ∈ V |
| 2 | Commutativity | u + v = v + u |
| 3 | Associativity | (u + v) + w = u + (v + w) |
| 4 | Zero | some **0** has v + **0** = v |
| 5 | Inverse | each v has −v with v + (−v) = **0** |
| 6 | Closure (·) | a·v ∈ V |
| 7 | Distributivity I | a(u + v) = au + av |
| 8 | Distributivity II | (a + b)v = av + bv |
| 9 | Compatibility | a(bv) = (ab)v |
| 10 | Identity | 1·v = v |

## 3. Examples

| Space | Zero element | Dimension |
|-------|--------------|-----------|
| ℝⁿ | (0, …, 0) | n |
| m×n matrices | zero matrix | mn |
| Pₙ (degree ≤ n) | zero polynomial | n + 1 |
| All polynomials | zero polynomial | infinite |
| Continuous functions on [0,1] | f(x) = 0 | infinite |

**Non-examples**
- Polynomials of degree **exactly** 2: x² + (−x²) = 0 is not in the set.
- The first quadrant: multiplying by −1 leaves it.
- The line y = x + 1: it misses the origin.

## 4. Consequences of the axioms
- The zero vector and each inverse are **unique**.
- 0·v = **0**, a·**0** = **0**, and (−1)v = −v.

**Proof of 0·v = 0:** 0v = (0+0)v = 0v + 0v. Add −(0v) to both sides. ∎

## 5. Basis and dimension
A **basis** is a set that is linearly independent **and** spans V. Every basis of V has the same size, called **dim V**. Each vector has exactly one set of coordinates in a given basis.

**Worked example.** Coordinates of (5, 1) in the basis {(1,1), (1,−1)}: solve a + b = 5 and a − b = 1, so (a, b) = (3, 2).

## 6. Common traps
- The field matters: ℂ has dimension 1 over ℂ but 2 over ℝ.
- "Addition" may be unusual, so the zero vector need not be the number 0.
- Passing closure alone does not prove that a set with new operations is a vector space.

## 7. Cheat sheet
- Check **zero → closure (+) → closure (·)** first to reject quickly.
- dim symmetric n×n = n(n+1)/2; skew-symmetric = n(n−1)/2.
- A k-dimensional space over 𝔽ₚ has pᵏ vectors.

---

## 🧠 Advanced questions
1. V = positive reals with x ⊕ y = xy and c ⊙ x = xᶜ. Is V a vector space? Give its zero and dimension.
2. ℝ² has usual addition but k(a,b) = (ka, 0). Which axiom involving 1 fails?
3. Find the dimension of ℂ² over ℂ and over ℝ.
4. Prove that cv = 0 implies c = 0 or v = 0.
5. How many unordered bases does 𝔽₂³ have?
6. Is ℝ finite-dimensional over ℚ? Why?
7. Find the dimension of the space of sequences with aₙ₊₂ = aₙ₊₁ + aₙ.
8. Which solution set is a vector space: y″ + y = 0 or y″ + y = 1?
9. Find the dimension of trace-zero symmetric n×n matrices.
10. How many vectors does a 4-dimensional space over 𝔽₃ have?

### ✅ Answers
1. Yes. Zero is 1, dimension 1 (any x ≠ 1 is a basis).
2. 1·(a,b) = (a,0) ≠ (a,b) when b ≠ 0.
3. 2 and 4.
4. If c ≠ 0, then v = c⁻¹(cv) = c⁻¹0 = 0.
5. Ordered: 7·6·4 = 168. Unordered: 168/3! = **28**.
6. No. A finite-dimensional ℚ-space is countable, but ℝ is not.
7. 2, since a₀ and a₁ determine the sequence.
8. Only y″ + y = 0, with basis {sin x, cos x}.
9. n(n+1)/2 − 1.
10. 3⁴ = 81.
=======
> *A vector space is any collection of objects that you can add together and scale by numbers without ever leaving the collection—and where addition and scaling behave nicely.*

**Guide 1 of 4** · Next: [Subspace.md](Subspace.md)

## Contents
1. [Intuition: Why Vector Spaces?](#1-intuition-why-vector-spaces)
2. [Formal Definition & The 10 Axioms](#2-formal-definition--the-10-axioms)
3. [Standard Examples & Classic Non-Examples](#3-standard-examples--classic-non-examples)
4. [Immediate Consequences of the Axioms](#4-immediate-consequences-of-the-axioms)
5. [Basis, Dimension & Coordinates](#5-basis-dimension--coordinates)
6. [GATE Focus: Important Spaces & Dimension Formulas](#6-gate-focus-important-spaces--dimension-formulas)
7. [Common Traps & Conceptual Pitfalls](#7-common-traps--conceptual-pitfalls)
8. [Quick Cheat Sheet](#8-quick-cheat-sheet)
9. [Practice Questions (Beginner to GATE Level)](#9-practice-questions-beginner-to-gate-level)

---

## 1. Intuition: Why Vector Spaces?
In high school physics, a "vector" is an arrow with length and direction. You can do two fundamental things with arrows:
1. **Add** two arrows tip-to-tail to get a new arrow.
2. **Scale** (stretch, shrink, or flip) an arrow by a real number to get a new arrow.

Later in engineering, computer science, and data science, you encounter many other objects that behave the exact same way:
- **Lists of numbers** (e.g., feature vectors in ML: `(x₁, x₂, …, xₙ)`).
- **Matrices** (e.g., images or linear transformations).
- **Polynomials** (e.g., `2x² + 3x − 1`).
- **Functions & signals** (e.g., solutions to linear differential equations `y″ + y = 0`).

Instead of proving the same theorems separately for arrows, matrices, polynomials, and signals, mathematicians captured the shared rules of "adding and scaling." Any set obeying those rules is called a **vector space**. Once a theorem is proved for an abstract vector space, it automatically holds for all of them.

---

## 2. Formal Definition & The 10 Axioms
A **vector space** `V` over a **field** `F` (usually `ℝ`, `ℂ`, or a finite field `𝔽ₚ`) is a nonempty set equipped with:
- **Vector addition** (`+`): takes `u, v ∈ V` and gives `u + v ∈ V`.
- **Scalar multiplication** (`·`): takes `a ∈ F` and `v ∈ V` and gives `a·v ∈ V`.

These two operations must satisfy **10 axioms** for all `u, v, w ∈ V` and `a, b ∈ F`:

### Addition Axioms (Making `(V, +)` an Abelian Group)
| # | Axiom | Statement | Plain-English Meaning |
|---|-------|-----------|-----------------------|
| 1 | **Closure (+)** | `u + v ∈ V` | Adding two vectors keeps you inside `V`. |
| 2 | **Commutativity** | `u + v = v + u` | Order of addition doesn't matter. |
| 3 | **Associativity** | `(u + v) + w = u + (v + w)` | Grouping of addition doesn't matter. |
| 4 | **Zero vector (Identity)** | There exists **0** `∈ V` such that `v +` **0** `= v` | There is a "do-nothing" element under addition. |
| 5 | **Additive inverse** | For each `v ∈ V`, there exists `−v ∈ V` such that `v + (−v) =` **0** | Every vector can be cancelled back to **0**. |

### Scalar Multiplication Axioms
| # | Axiom | Statement | Plain-English Meaning |
|---|-------|-----------|-----------------------|
| 6 | **Closure (·)** | `a·v ∈ V` | Scaling a vector keeps you inside `V`. |
| 7 | **Distributivity I** | `a(u + v) = au + av` | Scaling distributes over vector addition. |
| 8 | **Distributivity II** | `(a + b)v = av + bv` | Scaling distributes over scalar addition. |
| 9 | **Compatibility (Associativity)** | `a(bv) = (ab)v` | Scaling twice is the same as scaling by the product. |
| 10 | **Scalar identity** | `1·v = v` (where `1 ∈ F`) | Multiplying by the field's `1` leaves `v` unchanged. |

> **Beginner tip:** Think of Axioms 1 & 6 as "staying inside the fence," Axioms 2–5 as "addition works like ordinary numbers," and Axioms 7–10 as "scaling plays nicely with addition and multiplication."

---

## 3. Standard Examples & Classic Non-Examples

### Standard Examples
| Space | What are the vectors? | Field | Zero element (**0**) | Dimension |
|-------|-----------------------|-------|---------------------|-----------|
| `{0}` | Only the zero vector | Any `F` | `0` | `0` |
| `ℝⁿ` | `n`-tuples `(x₁, …, xₙ)` | `ℝ` | `(0, …, 0)` | `n` |
| `ℂⁿ` | `n`-tuples of complex numbers | `ℂ` | `(0, …, 0)` | `n` (over `ℂ`), `2n` (over `ℝ`) |
| `Mₘₓₙ(ℝ)` | `m × n` real matrices | `ℝ` | `m × n` zero matrix | `mn` |
| `Pₙ` | Polynomials of degree **at most** `n` | `ℝ` | Zero polynomial `0` | `n + 1` |
| `P` (or `ℝ[x]`) | All polynomials of any finite degree | `ℝ` | Zero polynomial `0` | Infinite |
| `C[a, b]` | Continuous functions on `[a, b]` | `ℝ` | Constant function `f(x) = 0` | Infinite |
| `𝔽ₚⁿ` | `n`-tuples over `ℤ/pℤ` (`p` prime) | `𝔽ₚ` | `(0, …, 0)` | `n` (contains `pⁿ` vectors) |

### Classic Non-Examples (And Which Axiom Breaks)
1. **Polynomials of degree *exactly* 2:**  
   `x² + (−x² + 1) = 1` (degree `0`, not `2`), and the zero polynomial does not have degree `2`. Fails **Closure (+)** and **Zero**.
2. **The first quadrant `{(x, y) ∈ ℝ² : x ≥ 0, y ≥ 0}`:**  
   Take `v = (1, 1)` and scalar `−1 ∈ ℝ`. Then `−1·(1, 1) = (−1, −1)`, which is outside the set. Fails **Closure (·)** (and **Inverse**).
3. **The line `y = x + 1` in `ℝ²`:**  
   Does not contain `(0, 0)`. Fails **Zero** (and both closures: `(0, 1) + (1, 2) = (1, 3)` is not on `y = x + 1`).
4. **The unit circle `x² + y² = 1`:**  
   `(1, 0)` is on the circle, but `2·(1, 0) = (2, 0)` is not. Fails **Closure (·)** and **Zero**.
5. **`ℝ²` with usual addition, but `k(a, b) = (ka, 0)`:**  
   Both closures hold! Addition is fine! Yet `1·(2, 3) = (2, 0) ≠ (2, 3)`. Fails **Axiom 10 (Scalar identity)**.

---

## 4. Immediate Consequences of the Axioms
From the 10 axioms alone, you can prove properties we normally take for granted:
1. **Uniqueness of **0**:** If `0₁` and `0₂` are both zero vectors, `0₁ = 0₁ + 0₂ = 0₂`.
2. **Uniqueness of `−v`:** Each `v` has only one additive inverse.
3. **Zero scalar times any vector:** `0 · v =` **0** (note: the left `0` is in `F`, the right **0** is in `V`).
   - *Proof:* `0·v = (0 + 0)·v = 0·v + 0·v`. Add `−(0·v)` to both sides to get **0** `= 0·v`.
4. **Any scalar times zero vector:** `a ·` **0** `=` **0**.
   - *Proof:* `a·` **0** `= a·(` **0** `+` **0** `) = a·` **0** `+ a·` **0**. Add `−(a·` **0** `)` to both sides.
5. **Negation:** `(−1)·v = −v`.
   - *Proof:* `v + (−1)·v = 1·v + (−1)·v = (1 − 1)·v = 0·v =` **0**. By uniqueness of inverse, `(−1)·v = −v`.
6. **Zero-product property:** If `a·v =` **0**, then either `a = 0` or `v =` **0**.
   - *Proof:* If `a ≠ 0`, multiply both sides by `a⁻¹ ∈ F`: `v = (a⁻¹a)·v = a⁻¹(a·v) = a⁻¹·` **0** `=` **0**.

---

## 5. Basis, Dimension & Coordinates
These three ideas connect abstract vector spaces back to concrete coordinates in `Fⁿ`:

- **Basis:** A subset `B ⊆ V` is a **basis** of `V` if:
  1. `B` is **linearly independent** (no redundant vectors), **and**
  2. `B` **spans** `V` (every vector in `V` is a finite linear combination of vectors in `B`).
- **Dimension (`dim V`):** Every basis of `V` has the exact same number of vectors. That number is called the **dimension** of `V`. (If `V = {0}`, its basis is the empty set `∅`, so `dim {0} = 0`.)
- **Coordinates:** Given an **ordered basis** `B = (v₁, v₂, …, vₙ)` of `V`, every vector `v ∈ V` can be written **uniquely** as:
  `v = c₁v₁ + c₂v₂ + … + cₙvₙ`
  The column `[v]_B = (c₁, c₂, …, cₙ)ᵀ ∈ Fⁿ` is the **coordinate vector** of `v` relative to `B`.

**Worked Example:** Find the coordinates of `v = (5, 1)` in `ℝ²` relative to the ordered basis `B = ((1, 1), (1, −1))`.
- Set `a(1, 1) + b(1, −1) = (5, 1)`.
- This gives the system:
  `a + b = 5`  
  `a − b = 1`
- Adding the two equations: `2a = 6 ⇒ a = 3`. Then `b = 5 − 3 = 2`.
- Check: `3(1, 1) + 2(1, −1) = (3 + 2, 3 − 2) = (5, 1)`.
- So `[v]_B = (3, 2)ᵀ`.

---

## 6. GATE Focus: Important Spaces & Dimension Formulas
GATE frequently asks for dimensions of constrained matrix, polynomial, or finite-field spaces. Know these cold:

| Vector Space (over `ℝ` unless noted) | Dimension | Why / Standard Basis |
|--------------------------------------|-----------|----------------------|
| `Mₙₓₙ(ℝ)` (all `n × n` matrices) | `n²` | `n²` independent entries |
| Symmetric `n × n` matrices (`Aᵀ = A`) | `n(n + 1)/2` | Diagonal (`n`) + upper triangle (`n(n−1)/2`) |
| Skew-symmetric `n × n` matrices (`Aᵀ = −A`) | `n(n − 1)/2` | Diagonal must be `0`; upper triangle is free |
| Upper (or lower) triangular `n × n` matrices | `n(n + 1)/2` | Diagonal + one triangle |
| Diagonal `n × n` matrices | `n` | `n` diagonal entries |
| Trace-zero `n × n` matrices (`tr(A) = 0`) | `n² − 1` | `1` linear constraint `Σ aᵢᵢ = 0` |
| Trace-zero symmetric `n × n` matrices | `n(n + 1)/2 − 1` | `1` linear constraint on `n(n+1)/2` free entries |
| `Mₙₓₙ(ℂ)` over `ℂ` vs. over `ℝ` | `n²` over `ℂ`, `2n²` over `ℝ` | Each complex entry has `2` real parts |
| Skew-Hermitian `n × n` matrices over `ℝ` | `n²` | `n` pure-imaginary diagonal entries (`n` real params) + `n(n−1)/2` complex upper-triangle entries (`n(n−1)` real params) |
| `Pₙ` (polynomials of degree `≤ n`) | `n + 1` | `{1, x, x², …, xⁿ}` |
| `k`-dim vector space over `𝔽ₚ` | `dim = k`, size = `pᵏ` vectors | `k` coordinates, each with `p` choices |

### Isomorphism Principle (Crucial for GATE)
Every `n`-dimensional vector space over `F` is isomorphic to `Fⁿ`. That means **two finite-dimensional vector spaces over the same field `F` are isomorphic if and only if they have the same dimension**. For example, `P₃` (`dim = 4`) and `M₂ₓ₂(ℝ)` (`dim = 4`) behave identically as real vector spaces.

---

## 7. Common Traps & Conceptual Pitfalls
1. **The field `F` changes the dimension:** `ℂ` has dimension `1` over `ℂ` (basis `{1}`), but dimension `2` over `ℝ` (basis `{1, i}`). Similarly, `ℝ` is 1-dimensional over `ℝ`, but **infinite-dimensional** over `ℚ`.
2. **Unusual operations can hide a valid vector space:** Don't reject a set just because `+` doesn't look like ordinary addition. Always check the axioms! (For example, `ℝ⁺` with `x ⊕ y = xy` and `c ⊙ x = xᶜ` *is* a vector space, with zero vector `1`.)
3. **Closure alone is NOT enough:** Always verify all 10 axioms when operations are redefined—especially **Axiom 10 (`1·v = v`)** and **Distributivity**.
4. **Degree of the zero polynomial:** The zero polynomial `0` does **not** have degree `0` (its degree is undefined or `−∞`). That's why `Pₙ` is defined as "degree `≤ n` **together with the zero polynomial**."

---

## 8. Quick Cheat Sheet
- **Fast rejection order:** Check **Zero vector (`0 ∈ V`) → Closure (`+`) → Closure (`·`)**. Most non-examples fail one of these three immediately.
- **Dimension under `k` independent linear constraints:** If you start with an `N`-dimensional space and impose `k` linearly independent homogeneous linear equations, the resulting subspace has dimension `N − k`.
- **Counting in `𝔽ₚⁿ`:**
  - Total vectors = `pⁿ`
  - Number of **ordered bases** of `𝔽ₚⁿ` = `(pⁿ − 1)(pⁿ − p)(pⁿ − p²) … (pⁿ − pⁿ⁻¹)`
  - Number of **unordered bases** = `(ordered bases) / n!`

---

## 9. Practice Questions (Beginner to GATE Level)

### Questions
1. *(Warm-up)* Let `V = (0, ∞)` (positive real numbers) with operations `x ⊕ y = xy` and `c ⊙ x = xᶜ` for `c ∈ ℝ`. Is `V` a vector space over `ℝ`? If so, what is its zero vector, additive inverse of `x`, and dimension?
2. *(Axiom check)* On `ℝ²`, define usual addition `(a, b) + (c, d) = (a + c, b + d)` and scalar multiplication `k(a, b) = (ka, 0)`. Which of the 10 axioms fail?
3. *(Field dependence)* Find the dimension of `ℂ³` over `ℂ`, and over `ℝ`. What about `M₂ₓ₂(ℂ)` over `ℝ`?
4. *(GATE-style)* Let `V` be the set of all `3 × 3` real symmetric matrices whose trace is `0` and whose `(1, 1)` entry is `0`. What is `dim V`?
5. *(GATE-style, Finite Fields)* How many **unordered bases** does `𝔽₂³` have?
6. *(Cardinality & Dimension)* Is `ℝ` finite-dimensional over `ℚ`? Justify your answer.
7. *(Sequences / Recurrence)* Find the dimension of the real vector space of all sequences `(a₀, a₁, a₂, …)` satisfying `aₙ₊₂ = aₙ₊₁ + aₙ` for all `n ≥ 0`.
8. *(Differential Equations)* Which of the following solution sets is a vector space over `ℝ`:  
   (a) `y″ + y = 0`  
   (b) `y″ + y = 1`  
   Find the dimension if it is a vector space.
9. *(GATE-style, Matrix Spaces)* Let `V` be the space of `n × n` real skew-symmetric matrices (`n ≥ 2`). What is `dim V`, and does adding the condition `tr(A) = 0` reduce the dimension?
10. *(GATE-style, Finite Fields)* How many vectors are in a `4`-dimensional vector space over `𝔽₃`, and how many of them are nonzero?

---

### Detailed Solutions

1. **Yes, `V` is a vector space over `ℝ`.**
   - **Zero vector:** We need `e ∈ (0, ∞)` such that `x ⊕ e = x`, i.e., `xe = x`. So the zero vector is **`1`**.
   - **Additive inverse:** We need `x' ∈ (0, ∞)` such that `x ⊕ x' = 1`, i.e., `xx' = 1`, so **`−x` (the inverse) is `1/x`**.
   - **Dimension:** The map `φ(x) = ln(x)` is an isomorphism `(V, ⊕, ⊙) → (ℝ, +, ·)` because `ln(xy) = ln(x) + ln(y)` and `ln(xᶜ) = c ln(x)`. Since `dim ℝ = 1`, **`dim V = 1`** (any `x ≠ 1` forms a basis).

2. **Axiom 10 (`1·v = v`) fails.**
   - Take `v = (2, 3)`. Then `1·(2, 3) = (1·2, 0) = (2, 0) ≠ (2, 3)`.
   - (All other 9 axioms actually hold here! This is a classic reminder that Axiom 10 is independent of the other 9.)

3. **`dim_ℂ(ℂ³) = 3`, `dim_ℝ(ℂ³) = 6`, `dim_ℝ(M₂ₓ₂(ℂ)) = 8`.**
   - Over `ℂ`, standard basis of `ℂ³` is `{(1,0,0), (0,1,0), (0,0,1)}` (`3` vectors).
   - Over `ℝ`, we need `{(1,0,0), (i,0,0), (0,1,0), (0,i,0), (0,0,1), (0,0,i)}` (`6` vectors). In general, `dim_ℝ(V) = 2 · dim_ℂ(V)`.
   - For `M₂ₓ₂(ℂ)`, `dim_ℂ = 4`, so `dim_ℝ = 2 × 4 = 8`.

4. **`dim V = 4`.**
   - Symmetric `3 × 3` matrices have dimension `3(4)/2 = 6` (entries `a₁₁, a₂₂, a₃₃, a₁₂, a₁₃, a₂₃`).
   - Constraint 1: `a₁₁ = 0`.
   - Constraint 2: `a₁₁ + a₂₂ + a₃₃ = 0`, which with `a₁₁ = 0` becomes `a₂₂ + a₃₃ = 0` (independent of `a₁₁ = 0`).
   - Two independent linear constraints on a `6`-dimensional space give `6 − 2 = 4`.

5. **Ordered bases: `168`; Unordered bases: `28`.**
   - `𝔽₂³` has `2³ = 8` vectors (`7` nonzero).
   - First basis vector `v₁`: any nonzero vector → `7` choices.
   - Second basis vector `v₂`: any vector not in `span{v₁} = {0, v₁}` → `8 − 2 = 6` choices.
   - Third basis vector `v₃`: any vector not in `span{v₁, v₂}` (which has `2² = 4` vectors) → `8 − 4 = 4` choices.
   - Ordered bases = `7 × 6 × 4 = 168`.
   - Each unordered basis of size `3` corresponds to `3! = 6` ordered bases, so unordered bases = `168 / 6 = 28`.

6. **No, `ℝ` is infinite-dimensional over `ℚ`.**
   - If `ℝ` had a finite basis `{r₁, …, rₙ}` over `ℚ`, then every real number would be `q₁r₁ + … + qₙrₙ` with `qᵢ ∈ ℚ`.
   - Since `ℚ` is countable, `ℚⁿ` is countable, so `ℝ` would be countable—contradicting Cantor's theorem that `ℝ` is uncountable.

7. **`dim = 2`.**
   - Once `a₀` and `a₁` are chosen, every subsequent term `a₂, a₃, …` is uniquely determined by `aₙ₊₂ = aₙ₊₁ + aₙ`.
   - The map `(a₀, a₁, a₂, …) ↦ (a₀, a₁)` is a linear isomorphism onto `ℝ²`, so the dimension is **`2`**.

8. **Only (a) `y″ + y = 0` is a vector space, with `dim = 2`.**
   - For (a), the zero function `y = 0` satisfies `0 + 0 = 0`, and by linearity of differentiation, `c₁y₁ + c₂y₂` also solves `y″ + y = 0`. A basis is `{cos x, sin x}`.
   - For (b), `y = 0` gives `0 + 0 = 0 ≠ 1`, so it does not contain the zero vector.

9. **`dim V = n(n − 1)/2`, and adding `tr(A) = 0` does NOT reduce the dimension.**
   - In a skew-symmetric matrix (`Aᵀ = −A`), every diagonal entry satisfies `aᵢᵢ = −aᵢᵢ ⇒ aᵢᵢ = 0` automatically!
   - Thus `tr(A) = 0` is already satisfied by every skew-symmetric matrix (it is a redundant constraint), so the dimension remains `n(n − 1)/2`.

10. **Total vectors: `3⁴ = 81`; Nonzero vectors: `80`.**
    - Any `4`-dimensional space over `𝔽₃` is isomorphic to `𝔽₃⁴`, which has `3 × 3 × 3 × 3 = 81` vectors. Excluding the zero vector leaves `80`.
>>>>>>> db3711882e6df82cceb27e16030844a3db4be90a
