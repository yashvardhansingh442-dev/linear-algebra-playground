# Watkins (2011): "Francis's Algorithm", Detailed Study Notes

> **Paper:** David S. Watkins, "Francis's Algorithm," *The American Mathematical Monthly*, Vol. 118, No. 5, May 2011, pp. 387-403. DOI: 10.4169/amer.math.monthly.118.05.387.
> **What kind of paper this is:** an **expository and history paper** that explains Francis's algorithm in a new, shorter way. It is **not** Francis's original 1961-62 paper. It matches paper 03 on your list ("The QR Transformation," Francis).
> **Source of these notes:** the PDF you uploaded (JSTOR cover page + 16 paper pages). The scan is mostly clean. Journal pages 387 to 403 are PDF pages 2 to 18.
> **Level:** Needs eigenvalues, similarity transformations, Householder reflectors. Written in simple English.

---

## 0. The whole paper in 8 lines

1. **Problem:** compute all eigenvalues of a matrix. There is no finite formula (Abel/Galois), so every method must be **iterative**.
2. **Step 1:** reduce A to **upper Hessenberg** form with n − 2 Householder reflectors. This is as far as a finite algorithm can go.
3. **Step 2 (Francis's iteration of degree m):** pick m shifts, compute x = p(A)e₁, build a small reflector Q₀ with first column ∝ x, apply it (this creates a **bulge**), then **chase the bulge** off the bottom with more reflectors to restore Hessenberg form.
4. **No QR decomposition is used anywhere**, so "implicitly shifted QR algorithm" is a misleading name. Watkins prefers **"Francis's algorithm."**
5. **Why it works:** each iteration performs a step of the **power method** e₁ → p(A)e₁, which, because of the Hessenberg structure and **Krylov subspaces**, does **subspace iteration with a change of coordinates for every k = 1, ..., n − 1 at the same time.**
6. **Shifts:** use the eigenvalues of the bottom m × m block, updated every iteration. This usually gives **quadratic convergence**, but no shifting strategy is **proved** to always work.
7. **Link to QR (at the end):** the transforming matrix Q is exactly the Q in the QR decomposition p(A) = QR.
8. **History:** Francis (1959, Pegasus computer) was never a specialist, left the field, and learned only decades later what his work had become.

---

## 1. Notation and key terms

| Term | Meaning |
|---|---|
| A ∈ ℝ^(n×n) | the matrix (the paper treats the real case; the complex case is similar) |
| Q, Q⁻¹ = Qᵀ | orthogonal matrices; similarity Â = Q⁻¹AQ keeps eigenvalues |
| **reflector** Q = I − 2uuᵀ | symmetric orthogonal matrix (same as a **Householder transformation**) |
| **upper Hessenberg** | aᵢⱼ = 0 whenever i > j + 1 (zeros below the first subdiagonal) |
| **properly upper Hessenberg** | Hessenberg and all subdiagonal entries aⱼ₊₁,ⱼ ≠ 0 |
| m | **degree** of the Francis iteration (number of shifts); Francis used m = 2 |
| ρ₁, ..., ρₘ | shifts |
| p(z) = (z − ρₘ)···(z − ρ₁) | the shift polynomial |
| x = p(A)e₁ | first column of p(A) (cheap: only m + 1 nonzero entries) |
| Q₀ | reflector that creates the **bulge** |
| **bulge chasing** | removing the bulge with reflectors Q₁, ..., Qₙ₋₂ |
| eⱼ | j-th standard basis vector; Eₖ = span{e₁, ..., eₖ} |
| Kₖ(A, x) | **Krylov subspace** span{x, Ax, ..., Aᵏ⁻¹x} |
| **deflation** | when a subdiagonal entry is negligible, split into two smaller problems |
| **basic QR algorithm** | A = QR, then Â = RQ (the older, slower method) |

---

## 2. Section-by-section notes

### Section 1 (pp. 387 to 388): Introduction

- **Today:** eigenvalues and eigenvectors of a real 1000 × 1000 matrix in about **15 seconds** in MATLAB on a laptop. A dense matrix of order **10⁵** was done on a parallel supercomputer (reference [7]).
- **Fifty years earlier:** slow, small, unreliable computers. Nobody knew how to compute the eigenvalues of even a 10 × 10 matrix reliably.
- **The origin:** young **John Francis** was writing programs for the **Pegasus** computer in London. A big problem at the time was **aircraft wing flutter**, which needs eigenvalues. He had Rutishauser's LR paper and had attended **Wilkinson's** talks about the advantages of **orthogonal matrices**. He worked on it on the side (with the tolerance of his supervisor, **Christopher Strachey**).
- **1959:** he created and tested the **implicitly shifted QR algorithm**, which Watkins calls **Francis's algorithm**.
- After finishing, Francis moved on (compilers and other urgent tasks) and learned of its impact only many years later.
- Footnote 1: for **sparse** matrices there are special methods (Arnoldi-type), not covered here.

### Section 2 (pp. 388 to 389): Precursors

**Why every eigenvalue method is iterative**
- **Abel:** no formula (using +, −, ×, ÷ and roots) exists for the roots of a general degree-5 polynomial. So eigenvalue methods **cannot be direct** like Gaussian elimination.
- Forming the **characteristic polynomial** is also a bad idea: its zeros can be extremely sensitive to tiny changes in the coefficients (Wilkinson). All modern methods work directly with the matrix.

**The chain of ideas**
1. **Hadamard (1892):** a method for finding the poles of f(z) = Σ sₖ / zᵏ⁺¹ from its coefficients.
2. **Stiefel → Rutishauser:** given a matrix A, find its eigenvalues from the moments sₖ = yᵀAᵏx. Rutishauser invented the **quotient-difference (qd) algorithm** for this. (It is itself a bad way to compute eigenvalues, since poles are sensitive.)
3. Rutishauser reformulated qd as **factor and recombine tridiagonal matrices**, which led to the **LR algorithm** (1958).
4. **Francis** and, independently, **Vera Kublanovskaya** (Leningrad) replaced LR (triangular factors) by **QR** (orthogonal factor), hoping for more stability.

**The basic QR algorithm**
- Factor A = QR (Q unitary, R upper triangular), then multiply in reverse order: **Â = RQ**.
- Â = Q⁻¹AQ is unitarily similar to A, so it has the same eigenvalues.
- Iterate: A_{j−1} = QⱼRⱼ, Aⱼ = RⱼQⱼ. The iterates usually tend to (block) triangular form, with the eigenvalues on the diagonal.
- It converges **slowly**, so use **shifts** (eq. 2): **A_{j−1} − ρⱼI = QⱼRⱼ, RⱼQⱼ + ρⱼI = Aⱼ.** A good shift approximates an eigenvalue.

**Francis's problem and his solution**
- Real matrices often have **complex eigenvalues**, and fast convergence needs **complex shifts**. But complex arithmetic was very hard on Pegasus and needs twice the storage.
- Observation: with a complex shift ρ, A₁ is complex; but one more step with the **conjugate shift ρ̄** makes A₂ **real again**.
- Francis found a method that goes **directly from A₀ to A₂, in real arithmetic**: the **double-shift** algorithm (degree m = 2).
- Complex eigenvalues cannot appear on the diagonal of a real matrix. They appear as **2 × 2 blocks** along the diagonal of a block triangular matrix.
- **Result on Pegasus:** all eigenvalues of a **24 × 24** matrix in just over **ten minutes**.

**The teaching point.** Traditionally one teaches the shifted QR algorithm (2), then Francis's algorithm, then proves they are equal with the **implicit-Q theorem**. Watkins argues this is inefficient and **skips (2) completely**. (Footnote 3: his earlier attempt, reference [16], failed to expose the role of Krylov subspaces.)

### Section 3 (pp. 390 to 392): Reflectors and reduction to Hessenberg form

**Reflectors**
- Let x ≠ y have the same norm. The reflection through the hyperplane perpendicular to x − y maps x to y (and y to x).
- **Q = I − 2uuᵀ, where u = (x − y)/‖x − y‖₂.**
- Q is orthogonal, symmetric and its own inverse (Q⁻¹ = Q = Qᵀ).

**Theorem 1.** For any nonzero x ∈ ℝⁿ there is a reflector Q with **Qx = αe₁, α = ±‖x‖₂.**

(These reflectors are the **Householder transformations**, the subject of paper 02.)

**Hessenberg form.** A is upper Hessenberg if aᵢⱼ = 0 whenever i > j + 1. For n = 5 the pattern has zeros only in the three positions in rows 3 to 5 below the subdiagonal.

**Theorem 2.** Every A ∈ ℝⁿˣⁿ is orthogonally similar to an upper Hessenberg matrix: **H = Q⁻¹AQ, with Q a product of n − 2 reflectors.**

*Proof idea (constructive):*
1. Q₁ = diag(1, Q̃₁), where Q̃₁ zeroes the entries below the second one in column 1 (it uses the entries a₂₁, ..., aₙ₁).
2. Q₁A has the desired zeros in column 1. Multiplying on the right by Q₁ (to complete the similarity) does **not disturb column 1**, because Q₁ has the form diag(1, Q̃₁).
3. Q₂ = diag(1, 1, Q̃₂) does the same for column 2, and so on. After **n − 2** steps: H = Qₙ₋₂···Q₁AQ₁···Qₙ₋₂.

**Why Hessenberg is the end of the road (Galois argument)**
- The reduction uses only +, −, ×, ÷ and square roots. If a finite procedure could create **even one more zero** below the diagonal in general, the problem would split into smaller problems, and repeating would reach triangular form in finitely many steps.
- That would give a **formula for the roots of a general degree-n polynomial**, which contradicts Galois theory. So Hessenberg form is as far as a finite algorithm can go.

**Why Hessenberg matters.** If the basic QR iteration starts with a Hessenberg matrix, all iterates stay Hessenberg (except in avoidable special cases), so each iteration is much cheaper. "The algorithm would not be competitive without it." For Francis's algorithm Hessenberg form is **absolutely essential**.

### Section 4 (pp. 392 to 395): Francis's algorithm

**Setup.** Assume A is **properly upper Hessenberg**. If some aₖ₊₁,ₖ = 0, then A = [[A₁₁, A₁₂],[0, A₂₂]] and the problem splits into two smaller Hessenberg eigenvalue problems, which we treat separately.

**One Francis iteration of degree m**
1. **Pick shifts** ρ₁, ..., ρₘ. Simplest choice: the **eigenvalues of the m × m submatrix in the lower right corner** of A. Complex shifts must come in **conjugate pairs** (so everything stays real).
2. **Compute x = p(A)e₁ = (A − ρₘI)···(A − ρ₁I)e₁** by m matrix-vector products. Because A is Hessenberg, (A − ρ₁I)e₁ has nonzero entries only in the first 2 positions, the next product only in the first 3, and so on, so **x has nonzero entries only in the first m + 1 positions**. The cost is negligible. x is real since p(A) is real.
3. **Reflector Q₀:** by Theorem 1 there is an (m + 1) × (m + 1) reflector Q̃₀ with Q̃₀x̃ = αe₁ (x̃ = the first m + 1 entries). Let **Q₀ = diag(Q̃₀, I).** Then Q₀x = αe₁, and since Q₀ is its own inverse, **Q₀e₁ = x/α**: the first column of Q₀ is proportional to x.
4. **Similarity transformation A → Q₀AQ₀.** Multiplying on the left changes only rows 1 to m + 1. Multiplying on the right changes only columns 1 to m + 1, and since aₘ₊₂,ₘ₊₁ ≠ 0 it fills in row m + 2. This **disturbs Hessenberg form only slightly: a small bulge at the top.**
5. **Chase the bulge.** Return to Hessenberg form as in the proof of Theorem 2. Q₁ acts on rows 2 to m + 2 and zeroes positions (3,1), ..., (m + 2, 1). The right multiplication then fills positions (m + 3, 2), ..., (m + 3, m + 1). So the bulge **moves one position right and down**. Repeat until it is pushed off the bottom.

**Result:** Â = Qₙ₋₂···Q₁Q₀ A Q₀Q₁···Qₙ₋₂ = Q⁻¹AQ, with Q = Q₀Q₁···Qₙ₋₂.

**Key observation.** Each Qᵢ (i ≥ 1) has e₁ as its first column (Qᵢe₁ = e₁). Hence Qe₁ = Q₀e₁ = βx.

**Theorem 3.** A Francis iteration of degree m with shifts ρ₁, ..., ρₘ is an orthogonal similarity Â = Q⁻¹AQ with

**Qe₁ = β p(A)e₁ = β(A − ρₘI)···(A − ρ₁I)e₁** for some nonzero β.

In words: **the first column of Q is proportional to the first column of p(A).**

**Convergence and deflation (page 395).** With good shifts, a_{n−m+1,n−m} → 0 **quadratically** (footnote 4: some shifts are better than others, so sometimes a_{n−k+1,n−k} → 0 for some k < m). When it is negligible, the matrix is [[A₁₁, A₁₂],[0, A₂₂]]. The small m × m block A₂₂ gives m eigenvalues with negligible work, and we continue with A₁₁.

**Why not "QR algorithm"?** The execution needs **no QR decomposition**. The name is misleading, hence "Francis's algorithm."

### Section 5 (pp. 395 to 401): Why Francis's algorithm works

**5.1 Subspace iteration (page 395)**
- Power method in k dimensions: S, AS, A²S, ... for a k-dimensional subspace S.
- Assume A diagonalizable with |λ₁| ≥ ... ≥ |λₙ|. Then Aʲx = c₁λ₁ʲv₁ + ... + cₙλₙʲvₙ. If |λₖ| > |λₖ₊₁|, the directions v₁, ..., vₖ dominate, and the sequence **converges to the invariant subspace span{v₁, ..., vₖ}, linearly with ratio |λₖ₊₁/λₖ|.**
- To speed it up, replace A by **p(A)**: S, p(A)S, p(A)²S, ... Each step equals m steps with the shifts ρ₁, ..., ρₘ. The eigenvalues of p(A) are p(λᵢ), so the rate becomes **|p(λₖ₊₁)/p(λₖ)|**. A wise choice of shifts can make this ratio small.

**5.2 Subspace iteration with changes of coordinate system (pages 396 to 397)**
1. Apply p(A) to the special subspace Eₖ = span{e₁, ..., eₖ}. Take an orthonormal basis q₁, ..., qₖ of p(A)Eₖ, complete it to an orthogonal Q = [q₁ ··· qₙ].
2. Change coordinates: Â = Q⁻¹AQ. Then Qᵀqᵢ = eᵢ, so **p(A)Eₖ is mapped back onto Eₖ.**
3. Repeat in the new coordinates. We always work with the **same subspace Eₖ** while **the matrix changes** (a sequence of orthogonally similar matrices Aⱼ).
4. **Convergence means:** Eₖ becomes nearly invariant under Aⱼ, i.e. the block A₂₁⁽ʲ⁾ → 0 **linearly with ratio |p(λₖ₊₁)/p(λₖ)|**, so the problem splits into smaller ones.
5. Done naively this is expensive. **Francis's algorithm does it cheaply on Hessenberg matrices, for k = 1, ..., n − 1 all at once.**
6. First glimpse: the iteration starts with p(A)e₁ (power method, k = 1) followed by a coordinate change with span{q₁} = p(A)E₁. That is exactly the case k = 1, so a₂₁⁽ʲ⁾ → 0 linearly with ratio |p(λ₂)/p(λ₁)|, leaving λ₁ in the top left.

**5.3 Krylov subspaces (pages 397 to 398)**
- **Kₖ(A, x) = span{x, Ax, ..., Aᵏ⁻¹x}.**
- **Theorem 4.** If A is properly upper Hessenberg, then **span{e₁, ..., eₖ} = Kₖ(A, e₁)** for k = 1, ..., n. (Easy exercise.)
- **Theorem 5.** If H = Q⁻¹AQ is properly upper Hessenberg with columns q₁, ..., qₙ of Q, then **span{q₁, ..., qₖ} = Kₖ(A, q₁)** for k = 1, ..., n. (Q only needs to be nonsingular.)
  - *Proof (induction):* write AQ = QH and compare k-th columns: **qₖ₊₁hₖ₊₁,ₖ = Aqₖ − Σᵢ₌₁ᵏ qᵢhᵢₖ** (eq. 7). Since qₖ ∈ Kₖ and hₖ₊₁,ₖ ≠ 0, qₖ₊₁ ∈ Kₖ₊₁(A, q₁). The vectors are independent, so the spaces are equal.
  - **Remark in the paper:** equation (7) is the central equation of the **Arnoldi process** (paper 06 on your list).
- **Key identity:** **p(A)Kₖ(A, x) = Kₖ(A, p(A)x)**, because Ap(A) = p(A)A. So one step of subspace iteration on a Krylov subspace gives another Krylov subspace, and the single power-method step x → p(A)x **contains a whole sequence of nested subspace iterations.**

**5.4 Back to Francis's algorithm (pages 398 to 399)**
Assume Â is properly Hessenberg. Combining Theorems 5, 3 and 4, for k = 1, ..., n:

span{q₁, ..., qₖ} = Kₖ(A, q₁) = Kₖ(A, p(A)e₁) = p(A)Kₖ(A, e₁) = **p(A) span{e₁, ..., eₖ}**.

So **Francis's algorithm performs subspace iteration with a change of coordinate system for all dimensions k = 1, ..., n − 1.** With a fixed p, a⁽ʲ⁾ₖ₊₁,ₖ → 0 linearly with rate |p(λₖ₊₁)/p(λₖ)|. **All** ratios |p(λₖ₊₁)/p(λₖ)| matter: if any one is small, one subdiagonal entry converges fast and the problem splits.

**5.5 Choice of shifts (pages 399 to 400)**
- **Thought experiment:** suppose m shifts each approximate a different eigenvalue well. Then exactly m values |p(λₖ)| are tiny, and the ratio |p(λₙ₋ₘ₊₁)/p(λₙ₋ₘ)| ≪ 1, so a_{n−m+1,n−m} converges to zero rapidly.
- The bottom m × m block (8) is then nearly separated from the rest, and **its eigenvalues are even better approximations**, so use them as **new shifts** (this shrinks the ratio further).
- **Empirical conclusions from decades of experiment:**
  - update the shifts **every iteration**, and it is fine to use the eigenvalues of the bottom m × m block **right from the start** (progress is slow at first, then speeds up);
  - this usually gives **quadratic convergence**: |a⁽ʲ⁺¹⁾| ≈ |a⁽ʲ⁾|², for example 10⁻³, 10⁻⁶, 10⁻¹², 10⁻²⁴;
  - then declare the entry zero, split off an m × m block (m eigenvalues) and **deflate.**
- **Caveats:** this strategy does **not always work**; all strategies in use are variants of it. The strategies in MATLAB and other software are good but **"might not be unbreakable. Certainly nobody has been able to prove that they are."** It is an **open question** to find a shifting strategy that provably always works and normally converges rapidly.
- Dynamic shifting makes convergence much faster **and the analysis much harder**.

**5.6 Next-to-last words (pages 400 to 401)**
**Theorem 6.** For a Francis iteration Â = Q⁻¹AQ with shift polynomial p, there is an upper triangular R such that **p(A) = QR.** So **Q is exactly the orthogonal factor in the QR decomposition of p(A).** (Proof in reference [17].) This also holds for a long sequence of iterations (the list of **all** shifts used, "m could be a million"), and it is the tool behind **all formal convergence proofs** for QR-type algorithms that Watkins knows. Eigenvectors and invariant subspaces can also be obtained from the algorithm.

### Section 6 (pp. 401 to 402): What became of John Francis?

- By about **1970** Francis's algorithm was the standard method. His two papers [3, 4] had hundreds of citations. In 2000, Dongarra and Sullivan listed **"the QR algorithm"** among the **top ten algorithms of the 20th century.**
- By 2000 nobody in the community knew what had become of Francis, and some thought he had died.
- **Gene Golub and Frank Uhlig** searched for him independently and found him **alive, retired in the south of England.** Golub visited in **August 2007** (a few months before Golub's death in November) and found that Francis was **completely unaware** of the impact of his work. Uhlig visited the next summer.
- **June 2009:** Uhlig persuaded Francis to speak at the Biennial Numerical Analysis conference in Glasgow (University of Strathclyde), in a minisymposium honoring Francis, Rutishauser and Kublanovskaya. Francis was about 75, in good shape, with a sharp mind.
- **The joke:** Randy LeVeque, looking at Francis's photo, said: **"Francis knows how to chase the bulge."**

---

## 3. Worked checks (verify by hand)

**Check 1: Theorem 1 with a small vector.** x = (3, 4), y = (5, 0) (same norm, y₁ = +‖x‖).
- x − y = (−2, 4), ‖x − y‖ = √20, so u ≈ (−0.447, 0.894).
- Q = I − 2uuᵀ = **[[0.6, 0.8], [0.8, −0.6]]**.
- Qx = (1.8 + 3.2, 2.4 − 2.4) = **(5, 0)** ✓. Same reflector as in the Householder notes.

**Check 2: the structure of x = p(A)e₁ (Section 4, step 2).** Take the 4 × 4 properly Hessenberg matrix

A = [[1, 2, 3, 4], [1, 1, 2, 3], [0, 1, 1, 2], [0, 0, 1, 1]]

and degree m = 2 with shifts ρ₁ = 0, ρ₂ = 1 (any shifts show the same pattern).
- (A − ρ₁I)e₁ = Ae₁ = **(1, 1, 0, 0)**: nonzero only in the first **2** positions ✓.
- (A − ρ₂I)(1, 1, 0, 0)ᵀ = A(1, 1, 0, 0)ᵀ − (1, 1, 0, 0)ᵀ = (3, 2, 1, 0) − (1, 1, 0, 0) = **(2, 1, 1, 0)**: nonzero only in the first **3 = m + 1** positions ✓.
- So x̃ = (2, 1, 1), ‖x̃‖ = √6, and Q₀ is the 3 × 3 reflector with Q̃₀x̃ = √6 e₁. Its first column is x̃/√6 = (0.816, 0.408, 0.408) (up to sign), as the paper says (Q₀e₁ = x/α).
- Then Q₀AQ₀ fills in row m + 2 = 4: this is the **bulge** (position (4,1)), which the next reflectors chase down.

**Check 3: how many reflectors for the Hessenberg reduction?** Theorem 2 says n − 2. For n = 5: 3 reflectors (zeroing 3, 2, then 1 entries in columns 1, 2, 3), which leaves exactly the Hessenberg pattern of the 5 × 5 example.

**Check 4: the quadratic convergence example.** If |a⁽ʲ⁾| = 10⁻³, squaring gives 10⁻⁶, then 10⁻¹², then 10⁻²⁴, which matches the paper's sequence. The number of correct digits doubles each step.

---

## 4. What this means for the notes on paper 03 (corrections to my earlier summary)

My earlier file `03_francis_1961_qr_algorithm.md` was written from memory. Compared with this paper:
1. **Citation details:** Watkins lists Francis's two parts as *Computer J.* **4 (1961)**, pp. **265–272** and **332–345**. My earlier file said 1961 for Part I (pp. 265–271) and **1962** for Part II. Please check the right years and pages on the Oxford Academic page of *The Computer Journal*.
2. **Kublanovskaya:** Watkins cites her paper as *USSR Comput. Math. and Math. Phys.* **1 (1962)**, 637–657. My earlier file said 1961. The Russian original may be dated differently from the translation, so check.
3. **How to explain convergence:** my earlier file used the traditional route "basic QR = power method on all vectors at once." Watkins argues you can skip the basic QR algorithm entirely and explain Francis's algorithm directly through the power method on e₁, **Krylov subspaces** and **subspace iteration with changing coordinates.** The new notes follow his route.
4. **Name:** the implicit algorithm contains **no QR decomposition**. The link to QR is only Theorem 6 (p(A) = QR).
5. **Convergence rate:** with dynamic shifts the usual behavior is **quadratic** (not "quadratic or cubic" as I wrote). The paper says it is an **open question** whether any shifting strategy is provably always convergent.
6. **My earlier reading suggestion** (Watkins, "Understanding the QR Algorithm," SIAM Review 1982) was from memory. The paper itself cites a different one, "The QR algorithm revisited," *SIAM Rev.* 50 (2008) 133–145, which I haven't checked. Look both up.

---

## 5. Modern remarks (not in the paper; check before citing)
- Current LAPACK/MATLAB codes use **small-bulge multishift** iterations with **aggressive early deflation** (Braman, Byers and Mathias, around 2002), which is an extension of the degree-m idea here to better use modern hardware. I am writing this from memory.
- For huge sparse matrices, Arnoldi-type methods are used instead (the paper's footnote 1).

---

## 6. Key formulas

| What | Formula |
|---|---|
| Reflector | Q = I − 2uuᵀ, u = (x − y)/‖x − y‖₂ |
| Theorem 1 | Qx = αe₁, α = ±‖x‖₂ |
| Hessenberg reduction | H = Q⁻¹AQ, Q = product of n − 2 reflectors |
| Shift polynomial | p(z) = (z − ρₘ)···(z − ρ₁) |
| Francis start vector | x = p(A)e₁ (nonzero only in the first m + 1 entries) |
| Theorem 3 | Qe₁ = βp(A)e₁ |
| Basic shifted QR | A_{j−1} − ρⱼI = QⱼRⱼ, RⱼQⱼ + ρⱼI = Aⱼ |
| Krylov space | Kₖ(A, x) = span{x, Ax, ..., Aᵏ⁻¹x} |
| Theorem 4 | span{e₁..eₖ} = Kₖ(A, e₁) (proper Hessenberg A) |
| Theorem 5 | span{q₁..qₖ} = Kₖ(A, q₁) |
| Arnoldi relation | qₖ₊₁hₖ₊₁,ₖ = Aqₖ − Σᵢ≤ₖ qᵢhᵢₖ |
| Key identity | p(A)Kₖ(A, x) = Kₖ(A, p(A)x) |
| Convergence rate (fixed shifts) | |p(λₖ₊₁)/p(λₖ)| |
| Theorem 6 | p(A) = QR |

---

## 7. Self-check questions

1. Why must every eigenvalue algorithm be iterative? (Use Abel/Galois.)
2. Why can the Hessenberg reduction not be continued to triangular form by a finite algorithm?
3. Why does the right multiplication in Q₁A → Q₁AQ₁ not destroy the zeros created in column 1?
4. Why does x = p(A)e₁ have only m + 1 nonzero entries when A is Hessenberg?
5. What creates the bulge, and why does it move one step right and down with each reflector?
6. Why does Qᵢe₁ = e₁ for i ≥ 1, and what does that imply for Qe₁?
7. Why does Francis use shifts in conjugate pairs? What happens to complex eigenvalues of a real matrix?
8. What is the convergence ratio of subspace iteration with p(A)?
9. Prove Theorem 4 for k = 2.
10. Why does p(A)Kₖ(A, x) = Kₖ(A, p(A)x)?
11. Explain in your own words why one Francis iteration does subspace iteration for all k = 1, ..., n − 1 at once.
12. Why is the choice "eigenvalues of the bottom m × m block" a good shift strategy? What is still unproved?
13. What does Theorem 6 say, and why does it help in proofs?

---

## 8. Suggested next reading
**From the paper's own reference list (so they exist as cited):**
- **Francis (1961), "The QR transformation," Parts I and II**, *The Computer Journal* 4 (upload them and I will write page-by-page notes).
- **Golub & Uhlig (2009)**, "The QR algorithm: 50 years later its genesis by John Francis and Vera Kublanovskaya and subsequent developments," *IMA J. Numer. Anal.* 29, 467–485.
- **Watkins (2008)**, "The QR algorithm revisited," *SIAM Review* 50, 133–145; and his book *The Matrix Eigenvalue Problem: GR and Krylov Subspace Methods* (SIAM, 2007).
- **Wilkinson (1965)**, *The Algebraic Eigenvalue Problem*.
- **Kublanovskaya (1962)**, *USSR Comput. Math. and Math. Phys.* 1, 637–657.

> I took these suggestions from the paper's reference list, but I have not looked up the publications themselves, so check the details on Google Scholar.