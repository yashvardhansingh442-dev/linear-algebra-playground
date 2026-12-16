# 📐 Vector Spaces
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
