# 🔗 Linear Dependence and Independence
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
