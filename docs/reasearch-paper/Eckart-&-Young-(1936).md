# Eckart & Young (1936): Detailed Study Notes

> **Paper:** Carl Eckart and Gale Young, "The Approximation of One Matrix by Another of Lower Rank," *Psychometrika*, Vol. 1, No. 3, September 1936, pp. 211-218.
> **Source of these notes:** the PDF you uploaded (8 pages). Everything below follows the actual text, page by page.
> **Level:** Needs SVD basics. Written in simple English.

---

## 0. The whole paper in 5 lines

1. We have a big score matrix **α** (n tests × N individuals). We want a simpler matrix **β** of **rank r** that is as close to α as possible.
2. "Close" means **least squares**: add up the squared differences of all entries, every entry weighted equally.
3. Write α in its **canonic form** (today we call it the **SVD**): α = u′ λ U.
4. The best β keeps the **r largest** diagonal numbers (multipliers) of λ and sets all the others to zero.
5. The leftover error is the sum of squares of the dropped multipliers.

---

## 1. Notation dictionary (paper → modern)

The paper's notation looks strange today. This table translates it.

| Paper | Meaning | Modern SVD notation |
|---|---|---|
| α (Greek) | n × N matrix to approximate | A |
| β | the rank-r approximation | B (or Aᵣ) |
| α′ | transpose | Aᵀ |
| u (n × n), U (N × N) | orthogonal matrices | uᵀ is the modern "U", Uᵀ is the modern "V" |
| λ | diagonal n × N matrix, entries ≥ 0 | Σ |
| λᵢ ("canonical multipliers", Sylvester) | diagonal entries of λ | singular values σᵢ |
| α = u′ λ U | "canonic resolution" of α | A = UΣVᵀ |
| α = u′ v ω (eq. 10.1) | economy (thin) version | A = U Σₙ Vₙᵀ |
| a = αα′ , A = α′α | "correlational matrices", Sylvester's "false squares" | AAᵀ , AᵀA |
| "characteristic values of a" | eigenvalues of αα′ | σᵢ² |
| (α, β) | scalar product of matrices | trace(AᵀB), the Frobenius inner product |
| l (length), l² = (α, α) | size of a matrix | Frobenius norm ‖A‖_F |
| "span" (Spannung, Frobenius) | l² | ‖A‖²_F |
| R | rank of α | rank(A) |
| r | target rank | k |

**Important translation:** because the paper writes α = u′λU, the modern U equals the paper's u′, and the modern V equals the paper's U′.

---

## 2. Page-by-page notes

### Page 1 (p. 211): Abstract and Introduction

**What the authors say**
- The problem is closely tied to the "fundamental postulate of **factor theory**": an n × N score matrix (N people, n tests) should be well approximated by a matrix of lower rank r.
- When written as a least-squares problem, you **cannot** simply write down normal equations, because the entries of the approximating matrix are **not independent** (they must produce rank r).
- The trick: first put the matrices into **canonic form**. Then the problem becomes simple.
- Result: a solution **always exists** and is **usually unique**.
- Warning: the theory is simple, but the **numerical work may be prohibitive** (1936, no computers).

**Eq. (1): the scalar product of two matrices**

(α, β) = Σᵢ Σⱼ αᵢⱼ βᵢⱼ

Multiply matching entries and add. This treats a matrix like one long vector.

**Why this matters:** it lets us talk about "length" and "distance" between matrices, so the geometry of ordinary vectors carries over.

### Page 2 (p. 212): Distance, notation, preliminary facts

**Properties (2) to (5)** show the scalar product behaves like a vector dot product: symmetric, linear, and positive for nonzero α.

**Length and distance**
- Length: l² = (α, α). (Frobenius called l² the "span.")
- **Distance** from α to β = length of (α − β).

**The precise problem:** find the rank-r matrix β such that **no other rank-r matrix** is closer to α. This is exactly a least-squares problem with equal weight on every element.

**Notation conventions:** lowercase letters (a, b, u) are n × n, capitals (A, B, U) are N × N, Greek letters are n × N. The transpose is written α′.

**Useful identities (6) to (8)**
- (α, β) = (α′, β′)
- (aα, β) = (α, a′β)
- (αA, β) = (α, βA′)

**Eq. (9), the key fact**

(u α U′, u β U′) = (α, β) for orthogonal u, U.

*Meaning:* rotating or reflecting both matrices in the same way **does not change the distance** between them. This is called **orthogonal invariance**, and the whole proof depends on it.

**Also stated:** if (a, b) = 0 for all symmetric b, then a is skew-symmetric (and the reverse). This is used later in eq. (15).

**Two theorems used without proof:** the authors say they are generalizations of known results for square matrices (references: Courant–Hilbert, MacDuffee).

### Page 3 (p. 213): Theorem I and the canonic form

**Theorem I.** For **any real matrix** α, there are orthogonal matrices u and U such that

λ = u α U′

is a **real diagonal matrix with no negative entries**.

So α = u′ λ U (eq. 10). This is the **SVD**, under the name "canonic resolution."

**Rectangular case**
- A "diagonal" rectangular matrix has λᵢⱼ = 0 unless i = j, so some rows or columns are all zeros.
- If n < N, then λ has N − n zero columns, so α depends only on the **first n rows of U**.
- **Thin version (10.1):** α = u′ v ω, where v is the n × n diagonal block and ω is the first n rows of U.
  - ω ω′ = 1ₙ, but ω′ ω ≠ 1ₙ (it is not square-orthogonal).
  - Good for numerical work (smaller). Eq. (10) is better for formal manipulation.

**How to actually compute it**
- Form a = αα′ (n × n). It is closely related to the correlation matrix of the tests.
- Then a = u′ λλ′ u = u′ v² u.
- So the rows of u are the **principal axes** (eigenvectors) of a, and the squares of the diagonal elements of v are the **eigenvalues** of a.
- Eigenvalues of αα′ are never negative, which explains why the multipliers can be taken ≥ 0.
- The authors note that methods for principal axes of a symmetric matrix are already known, so this tells you how to compute u and λ.

### Page 4 (p. 214): Multipliers, symmetry, Theorem II, start of the solution

**Recovering ω:** if no eigenvalue is zero, v has an inverse, so

ω = v⁻¹ u α.

**Historical names**
- Diagonal elements of λ are Sylvester's **"canonical multipliers"** (1889).
- The correlation matrices αα′ and α′α are Sylvester's **"false squares."**

**Relation to eigenvalues (careful!)**
- For a correlation (symmetric positive) matrix: multipliers and characteristic values are identical.
- For a general symmetric matrix: they may differ in sign.
- For a general square matrix: no simple relation.
- For a rectangular matrix: eigenvalues are not even defined, but multipliers still exist.

**Symmetry between tests and people:** A = α′α is related to the correlations between individuals exactly as a = αα′ is related to correlations between tests. There is **complete mathematical symmetry**.

**Canonic component:** each multiplier comes with a row of u and a row of U. This bundle of **n + N + 1 numbers** is one "canonic component" of α. (In modern words: one singular triple σᵢ, uᵢ, vᵢ.)

**Theorem II.** Two matrices α and β can be brought to diagonal form by the **same** pair of orthogonal matrices u and U **if and only if** αβ′ and β′α are both symmetric.

It generalizes: two symmetric matrices have the same principal axes iff they commute (ab = ba).

**Start of the solution, eq. (11)**

x² = (α, α) − 2(α, β) + (β, β)

where x is the distance from β to α. We want to minimize x. Difficulty: the entries of β are tied together by the rank condition.

### Page 5 (p. 215): The argument (the heart of the paper)

**Step 1: Put β in canonic form (12).** β = u′ μ U with μ diagonal. Then rank(β) = r exactly when **r diagonal entries of μ are nonzero**. Those nonzero entries are free. But u and U are not free, since they must stay orthogonal.

**Step 2: Parametrize small changes of an orthogonal matrix (13).** Any small change of an orthogonal u has the form

δu = u s, where s is **skew-symmetric** (infinitesimal, otherwise arbitrary).

**Step 3: Use orthogonal invariance (9).** The distance becomes

x² = (α, α) − 2(α, u′ μ U) + (μ, μ). (14)

**Step 4: Set the first variation to zero (15).** At a minimum, δx² = 0 when u is nudged:

0 = (α, −s u′ μ U) = −(α, s β) = −(α β′, s).

Because s is any skew-symmetric matrix, **αβ′ must be symmetric** (using the proposition from page 2). Doing the same for U shows **β′α must be symmetric**.

**Step 5: Apply Theorem II.** Since αβ′ and β′α are symmetric, the **same** u and U diagonalize both:

α = u′ λ U (12.1) and β = u′ μ U.

**Step 6: The problem collapses to numbers (11.1).**

x² = (λ − μ, λ − μ) = Σᵢ (λᵢ − μᵢ)².

All the matrix difficulty is gone. We just need to choose the numbers μᵢ, with **only r of them nonzero**, to make this sum as small as possible.

### Page 6 (p. 216): The solution

**Choose the μᵢ.** Order the multipliers λ₁ ≥ λ₂ ≥ λ₃ ≥ ... Then

μᵢ = λᵢ for i ≤ r,  μᵢ = 0 for i > r. (17)

*Why this is best:* each multiplier you set to zero costs λᵢ² in the sum. You must zero out all but r of them, so zero out the **smallest** ones.

**Uniqueness:** this is the only solution **unless λᵣ = λᵣ₊₁** (a tie at the cut-off, so you can choose which one to keep).

**Recipe (the "Eckart–Young procedure")**
1. Write α in canonic form α = u′ λ U.
2. Replace all but r diagonal elements of λ by zero, starting with the smallest and moving up.
3. The result is μ, and β = u′ μ U.

**Minimum error**

x²_min = Σ_{i = r+1}^{R} λᵢ²

(R is the rank of α.)

**Upper bound on the error.** If l is the length of α, then the smallest guaranteed upper bound is

x ≤ l (1 − r/R)^{1/2}.

*Why:* the dropped terms are the smallest R − r of the R squares, so they make up at most the fraction (R − r)/R of the total l². The authors suggest using this to judge approximations produced by **other methods**.

**A second conclusion:** if β is the best rank-r approximation to α, then ββ′ is the best rank-r approximation to αα′ (and β′β to α′α). So correlation matrices computed from the best approximation are automatically the best approximations of the original correlation matrices. The authors say this is unsurprising but needs a proof, which follows from the earlier results.

**Start of the "hypothetical interpretation" section:** index tests by p = 1..n, individuals by i = 1..N, and kept components by ρ, σ = 1..r.

### Page 7 (p. 217): Interpreting the components as factors

**Equations (18) and (19)**
- (18): the rows of u and U are orthonormal (Σ u u = δ, Σ U U = δ).
- (19): βₚᵢ = Σ_ρ uₚρ λ_ρ U_ρᵢ. Each entry of β is a sum over components.

**Suggested meaning (if the numbers have empirical meaning)**
- N^{1/2} U_ρᵢ = standard score of **individual i** for the ability to exercise factor ρ.
- n^{1/2} u_ρₚ = standard score of **test p** for how much it demands factor ρ.

**Problem:** the multiplier λ_ρ in (19) does not fit the usual postulates of factor theory, so its meaning is not clear.

**Thought experiment with two groups of people**
- Group I has N_I people and Group II has N_II people, both given the same n tests.
- If the two groups' approximations share the **same u-matrices**, the interpretation would be appropriate. A sufficient condition: a_I a_II is symmetric (where a_I = α_I α_I′, etc.).
- Then one can show:
  - **(20)** λ_ρ² = λ²_{ρ,I} + λ²_{ρ,II}
  - **(21)** λ_ρ U_ρᵢ = λ_{ρ,I} U_{ρᵢ,I} if i ≤ N_I, and = λ_{ρ,II} U_{ρᵢ,II} if i > N_I.
- These are exactly the relations you would expect if λ²_{ρ,I}/N_I and λ²_{ρ,II}/N_II were the **variances** of the two groups.
- **But the authors reject this reading**, because individuals and tests enter the calculation **symmetrically**.

### Page 8 (p. 218): Final remark

- Better guess: λ²/(n N) is the **product of the variance of the individuals and the variance of the tests**.
- Implicit assumption: scores are measured from a **common fiducial zero**, not from each group's average.

---

## 3. The proof in modern language (one page)

Let A = UΣVᵀ with σ₁ ≥ σ₂ ≥ ... ≥ σᵣ.

1. **Orthogonal invariance:** ‖QAP‖_F = ‖A‖_F for orthogonal Q, P. (Paper's eq. 9.)
2. A rank-k matrix B can be written B = U′ M V′ᵀ with M diagonal having k nonzero entries.
3. At the best B, the "first-order condition" forces ABᵀ and BᵀA to be symmetric (paper's eq. 15). By Theorem II, A and B share the same singular vectors.
4. So ‖A − B‖²_F = Σ(σᵢ − μᵢ)².
5. With only k nonzero μᵢ, the smallest total is obtained by keeping the k **largest** σᵢ, so μᵢ = σᵢ for i ≤ k.
6. Error = √(σ²ₖ₊₁ + ... + σ²ᵣ).

**Honest notes on the paper's rigor (modern perspective)**
- Theorems I and II are **quoted, not proved**.
- Step 4 to 5 is called "an obvious solution," and the paper's argument uses a stationarity (calculus) condition rather than a fully rigorous global-minimum proof. Today shorter, fully rigorous proofs exist (for example, via Weyl's inequalities or Mirsky's 1960 generalization).
- The paper proves the result only for the **Frobenius ("length") norm**. The extension to the spectral norm and all unitarily invariant norms is due to **Mirsky (1960)**. (Eckart–Young is often cited for all of them.)

---

## 4. Worked example (check the formulas yourself)

Take α = diag(3, 2, 1), so λ = (3, 2, 1), R = 3 and l² = 9 + 4 + 1 = 14.

| Target rank r | Best β | x² = Σ dropped λᵢ² | Bound l²(1 − r/R) |
|---|---|---|---|
| 1 | diag(3, 0, 0) | 4 + 1 = **5** | 14 × 2/3 ≈ 9.33 ✓ |
| 2 | diag(3, 2, 0) | **1** | 14 × 1/3 ≈ 4.67 ✓ |
| 3 | α itself | **0** | 0 ✓ |

Notice the real error is below the paper's bound, as expected. The bound is the worst case, when all multipliers are equal.

---

## 5. Why this paper still matters

- It is the origin of the statement "**the truncated SVD is the best low-rank approximation**."
- It sits underneath **PCA**, image compression, latent semantic analysis, and **LoRA**-style low-rank methods.
- The paper's own motivation (factor analysis in psychology) is where PCA-like ideas first met linear algebra.

---

## 6. Key formulas to memorize

| What | Formula |
|---|---|
| Matrix inner product | (α, β) = Σᵢⱼ αᵢⱼ βᵢⱼ |
| Length | l² = (α, α) |
| Canonic form | α = u′ λ U |
| Invariance | (uαU′, uβU′) = (α, β) |
| Reduced problem | x² = Σ (λᵢ − μᵢ)² |
| Best choice | μᵢ = λᵢ (i ≤ r), 0 otherwise |
| Minimum error | x²_min = Σ_{i>r} λᵢ² |
| Error bound | x ≤ l (1 − r/R)^{1/2} |

---

## 7. Self-check questions

1. Why can't we just write normal equations for this problem? (Page 1)
2. What is the paper's "length" of a matrix in today's words?
3. Why does orthogonal invariance (eq. 9) simplify the problem?
4. Why does setting δx² = 0 force αβ′ to be symmetric?
5. What does Theorem II give us in step 5 of the argument?
6. Why do we zero out the **smallest** multipliers?
7. When is the best approximation **not** unique?
8. Derive the bound x ≤ l(1 − r/R)^{1/2} from the error formula.
9. Why does the paper say the "multipliers" are not eigenvalues for rectangular matrices?
10. Why do the authors reject the "variance" interpretation of λ²/N?

---

## 8. Suggested next reading
- **Mirsky (1960)**, "Symmetric gauge functions and unitarily invariant norms" (extends the result to other norms).
- **Golub & Kahan (1965)** (how to actually compute the SVD).
- **Stewart (1993)**, "On the early history of the singular value decomposition" (the story behind Sylvester, Beltrami, Jordan, Schmidt, Eckart–Young).
- **Strang**, the SVD chapter (best low-rank approximation).

> Check page numbers and bibliographic details of these suggestions on Google Scholar. I wrote them from memory.