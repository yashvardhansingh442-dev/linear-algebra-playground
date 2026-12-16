# 🌐 Span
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
