# Householder (1958): Detailed Study Notes

> **Paper:** Alston S. Householder, "Unitary Triangularization of a Nonsymmetric Matrix," *Journal of the Association for Computing Machinery*, 1958. DOI: 10.1145/320941.320947. Oak Ridge National Laboratory.
> **Source of these notes:** the PDF you uploaded (a HAL open-archive copy: 1 cover page + 4 paper pages).
> **Level:** Needs basic matrix algebra (orthogonal matrices, norms). Written in simple English.
> **Note on the citation:** the HAL copy does not print the volume, issue or page numbers, so I cannot confirm them from this file. Check them on the ACM Digital Library before citing.

---

## 0. The whole paper in 6 lines

1. **Background:** Givens' method triangularizes a matrix using n(n−1)/2 plane rotations. It is very stable, but needs n(n−1)/2 square roots.
2. **Idea:** use one **reflection** per column instead of many rotations.
3. **Key tool (the Lemma):** for any vector a ≠ 0 and any unit vector v, there is a unit vector u with (I − 2uu\*)a = ‖a‖ v.
4. Choose v = e₁. Then one reflection zeroes everything in the first column below the first entry. Repeat on the smaller matrix. After at most n−1 steps, UA = R is upper triangular.
5. **Cost:** only about 2(n−1) square roots and about 2n³/3 multiplications for the triangularization.
6. **Stability:** the transformations are unitary, so the condition number does not get worse and the entries stay in range.

---

## 1. Notation dictionary (paper → modern)

| Paper | Meaning | Modern name |
|---|---|---|
| A = (a₁, a₂, ..., aₙ) | the matrix, written by columns | A |
| u\* | conjugate transpose of u (just uᵀ for real vectors) | uᴴ |
| I − 2uu\* with ‖u‖ = 1 | the transformation used | **Householder reflector** H |
| Uᵢ = I − 2uᵢuᵢ\* | reflector at step i | Hᵢ |
| U = Uₙ₋₁ ··· U₁ | product of all reflectors | Qᵀ (or Q\*) |
| UA = R | result | A = QR, with Q = U₁U₂···Uₙ₋₁ |
| "unitary" | U\*U = I (complex case) | orthogonal in the real case |
| γ(A) = ‖A‖‖A⁻¹‖ | condition number (spectral norm) | κ(A) |
| W | any orthogonal matrix | Q |
| α, μ | helper numbers in the Lemma | α = ‖a‖, μ = a normalizing factor |
| "Choleski square-root method" | factor a positive definite matrix as RᵀR | Cholesky factorization |

**Remember:** each Uᵢ is both **Hermitian** (Uᵢ\* = Uᵢ) and **unitary**, so Uᵢ⁻¹ = Uᵢ. That is why the inverse of U is just the same reflectors in reverse order.

---

## 2. Page-by-page notes

*(The PDF's page 1 is the HAL cover sheet. The paper's own pages 1 to 4 are PDF pages 2 to 5.)*

### Paper page 1 (PDF page 2): Introduction and motivation

**The starting point: Givens' method**
- J. W. Givens' method for inverting a nonsymmetric matrix was already in use at Oak Ridge.
- It is **highly stable numerically**, but it needs many operations, including **n(n−1)/2 square roots**.
- Strictly it only **triangularizes** the matrix. After that, any standard method can invert the triangle.
- The triangularization is done by **n(n−1)/2 plane rotations**. Their product is an orthogonal matrix. Each rotation needs one square root.

**Why orthogonal transformations are good**
- An orthogonal matrix is **perfectly conditioned**. So the condition of the matrix cannot get worse through successive transformations.
- Condition number: γ(A) = ‖A‖ ‖A⁻¹‖ (spectral norm).
- For orthogonal W: **γ(W) = 1** and **γ(WA) = γ(A)**.

**Link to Cholesky and Gaussian elimination**
- If WA = R with R upper triangular, then

  AᵀA = AᵀWᵀWA = RᵀR.

- So R is exactly the triangle you would get by applying the **Cholesky method** to the positive definite matrix AᵀA.
- It is also the matrix that **von Neumann and Goldstine** reach when they study Gaussian elimination on a positive definite matrix.
- To get the exact triangle from Gaussian elimination on AᵀA, remove the diagonal of R: **R = DU**, where U has a unit diagonal.

**The purpose of the note:** get the same result with **fewer operations**. For inverting a matrix of order n, at most **2(n − 1) square roots** are needed instead of n(n − 1)/2.

**The saving in square roots (a check)**

| n | Givens: n(n−1)/2 | This paper: 2(n−1) | Difference |
|---|---|---|---|
| 4 | 6 | 6 | 0 |
| 5 | 10 | 8 | 2 |
| 10 | 45 | 18 | 27 |
| 100 | 4950 | 198 | 4752 |

> ⚠️ **Discrepancy to check:** the paper states the saving for n > 4 as "(n−4)(n−1)/4." My arithmetic gives n(n−1)/2 − 2(n−1) = **(n−1)(n−4)/2**, which matches the table above (for n = 10 that is 27, while the printed formula would give 13.5). This could be a printing error or a scan problem. Look at the original page to see which it is.

### Paper page 2 (PDF page 3): The Lemma and the algorithm (the core of the paper)

The author says it is as easy to treat the general **complex** case, and the method rests on an "almost self-evident" lemma.

**LEMMA.** For any vector a ≠ 0 and any unit vector v, there exists a unit vector u such that

**(I − 2uu\*) a = ‖a‖ v.**

The computation needs **two square roots and one reciprocation**.

**The proof (it is also the recipe)**

1. Let α = ‖a‖ > 0. (This is the first square root.) (1)
2. We need a − 2(u\*a)u = αv.
3. Let μ = 2u\*a. (2)
4. Then **μu = a − αv**. (3)
5. Taking lengths: **μ² = 2α(α − v\*a)**. (4) (This is the second square root.)
6. Since v\*a is the projection of a on the unit vector v, we have α − v\*a ≥ 0. So α and μ are real and can be taken non-negative.
7. If α = v\*a, the lemma holds with u = 0 (a already points along v). Otherwise take μ > 0 from (4) and u = (a − αv)/μ from (3).
8. The single reciprocation is 1/μ.

**Check of equation (4) in the real case:** from (3), μ² = ‖a − αv‖² = α² − 2α(v\*a) + α² = 2α(α − v\*a). ✓.

**Using it on a matrix**
- Let a = the first column of A and v = e₁ (the first column of the identity).
- The lemma gives a unitary matrix **U₁ = I − 2u₁u₁\***.
- The first column of U₁A is zero except for its first entry (which equals ‖a‖).
- This does the work of n − 1 plane rotations, with **one difference:** det(I − 2uu\*) = **−1**. So the transformation **reverses orientation** (it is a reflection, not a rotation).
- Then ignore the first row and column of the transformed matrix, and repeat on the smaller matrix.
- After at most n − 1 steps:

  **U = Uₙ₋₁ Uₙ₋₂ ··· U₁, UA = R** (upper triangular).

- **Determinant:** det A = (−1)ⁿ⁻¹ det R. (This counts one sign flip per reflection, assuming no step was skipped with u = 0.)

### Paper page 3 (PDF page 4): Consequences, operation counts, scaling

**Hadamard's inequality as a free by-product**

|det A| ≤ Π ‖aᵢ‖ (the product of the column lengths)

*Why:* unitary matrices preserve Euclidean length, and each diagonal entry of R is the length of the projection of one column onto a certain subspace. So |det A| = |product of diagonal entries of R|, which cannot exceed the product of the column lengths.

**Rectangular matrices (more rows than columns)**
- For a matrix with n columns and N > n rows, the reduction gives an upper triangle plus a block of zeros below it (a "trapezoid").
- The triangle is the factorization of the normal matrix A\*A needed for **least squares**. (This is the first hint of QR for least squares.)

**Operation counts for a square matrix** (storing the vectors uᵢ and applying them to the remaining columns):
- **n − 1** reciprocations
- **2(n − 1)** square roots
- About **(n−1)(2n² + 5n + 9)/3 ≈ 2n³/3** multiplications to form R

*(In the scan the denominator is garbled. Only /3 makes the total about 2n³/3 as the paper says.)*

**Inverting:**
- Inverting R and then multiplying by the Uᵢ in reverse order (A⁻¹ = R⁻¹Uₙ₋₁···U₁) gives a total for A⁻¹ of about **3n³/2 multiplications**.
- The paper compares this with about **5n³/2** for the alternative. In the scan this part of the sentence is cut off and partly unreadable, so I can't say exactly what the alternative method is. It looks like a route through the normal matrix.
- The scan of the exact polynomial for inverting R is not legible, so I leave it out.

**Ky Fan's remark (a square-root-saving trick)**
- Half of the square roots and **all** the reciprocations can be avoided in the triangularization if you use **μ²I − 2(μu)(μu)\*** instead of I − 2uu\*.
- This produces a **scalar multiple of R** instead of R.
- It is fine for **floating-point** computation, but probably **not for fixed-point**.

**Scaling (keeping numbers in range)**
- Scale A at the start so that ‖aᵢ‖ ≤ 1 for every column.
- Because unitary transformations keep the Euclidean norm, **all entries stay within range** during triangularization. So there are **no scaling problems** in the triangularization itself.

### Paper page 4 (PDF page 5): Last remarks and references

- If R⁻¹ is scaled in the same way, no further scaling is needed when multiplying by the Uᵢ to form A⁻¹. Only **forming R⁻¹ itself** may need intermediate scaling.
- The unitary matrix used here was "obviously suggested by a somewhat more general one previously used [1]" (Householder's own earlier paper on a class of methods for inverting matrices). A similar form was used by **Steenrod [3]** for theoretical purposes (in topology).
- **References:** [1] Householder, "A class of methods for inverting matrices," J. SIAM 6 (1958), 189–195. [2] von Neumann & Goldstine, "Numerical inverting of matrices of high order," Bull. AMS 53 (1947). [3] Steenrod, *The Topology of Fibre Bundles*, Princeton (1951).

---

## 3. Worked example (check every number)

Take **A = [[3, 1], [4, 2]]**. Its first column is a = (3, 4).

**Step 1: The Lemma with v = e₁ (the paper's choice)**
- α = ‖a‖ = 5.
- μ² = 2α(α − v\*a) = 2·5·(5 − 3) = 20, so μ = 2√5 ≈ 4.472.
- u = (a − αv)/μ = (3−5, 4)/4.472 = (−2, 4)/4.472 ≈ **(−0.447, 0.894)**. Check: ‖u‖² = 0.2 + 0.8 = 1 ✓.

**Step 2: Build the reflector**
- uuᵀ = [[0.2, −0.4], [−0.4, 0.8]].
- U₁ = I − 2uuᵀ = **[[0.6, 0.8], [0.8, −0.6]]**.
- det U₁ = −0.36 − 0.64 = **−1** ✓ (a reflection).

**Step 3: Apply it**
- U₁a = (0.6·3 + 0.8·4, 0.8·3 − 0.6·4) = **(5, 0)** ✓ (equal to ‖a‖ e₁).
- U₁(1, 2)ᵀ = (0.6 + 1.6, 0.8 − 1.2) = (2.2, −0.4).

So **R = [[5, 2.2], [0, −0.4]]**.

**Checks against the paper's claims**
- **Determinant:** det A = 6 − 4 = 2. det R = −2. Formula: (−1)ⁿ⁻¹ det R = (−1)¹(−2) = 2 ✓.
- **Hadamard:** |det A| = 2 ≤ ‖a₁‖‖a₂‖ = 5·√5 ≈ 11.18 ✓.
- **Cholesky link:** AᵀA = [[25, 11], [11, 5]], and RᵀR = [[25, 11], [11, 4.84 + 0.16]] = [[25, 11], [11, 5]] ✓.
- **Meaning of R's entries:** R₁₂ = 2.2 is the projection of a₂ = (1, 2) on a₁'s direction (3·1 + 4·2)/5 = 11/5 ✓. The remainder has length √(5 − 4.84) = 0.4 = |R₂₂| ✓.

---

## 4. Modern remarks (not in the paper)

- **Sign choice.** The paper fixes v = e₁, so the result is +‖a‖e₁. When a₁ > 0 is close to ‖a‖, the term α − v\*a in (4) suffers **cancellation** (a tiny number from subtracting two nearly equal ones). Later numerical practice chooses **v = −sign(a₁) e₁**, so the result is −sign(a₁)‖a‖e₁ and no cancellation occurs. The paper does not discuss this.
- **Why it is called "QR."** Since each Uᵢ is its own inverse, A = U₁U₂···Uₙ₋₁R = QR. The paper never uses the name "QR" and does not form Q explicitly. It stores the vectors uᵢ.
- **What the paper mainly is.** It is a short note about **cheaper matrix inversion** (fewer square roots than Givens). The wider fame of Householder reflections for QR, least squares, and eigenvalue algorithms came from later work built on this idea (the paper itself points to the least-squares use only in one sentence).
- **Cost in modern terms.** The paper counts multiplications (≈ 2n³/3 for a square matrix). Counting additions too, this is the familiar ≈ 4n³/3 flops for Householder QR.
- **Givens vs. Householder today.** Givens rotations still win for sparse matrices or when only a few entries must be zeroed. Householder wins for dense matrices.

---

## 5. Key formulas to memorize

| What | Formula |
|---|---|
| Reflector | U = I − 2uu\*, ‖u‖ = 1 |
| Lemma | (I − 2uu\*)a = ‖a‖ v |
| Recipe | α = ‖a‖, μ² = 2α(α − v\*a), u = (a − αv)/μ |
| Triangularization | UA = R, U = Uₙ₋₁···U₁ |
| Determinant | det A = (−1)ⁿ⁻¹ det R |
| Condition | γ(WA) = γ(A) for orthogonal W |
| Cholesky link | AᵀA = RᵀR |
| Inverse | A⁻¹ = R⁻¹ U |
| Counts (square case) | 2(n−1) square roots, about 2n³/3 multiplications |
| Givens, for comparison | n(n−1)/2 rotations and square roots |

---

## 6. Self-check questions

1. Why does an orthogonal matrix keep the condition number unchanged?
2. Show that if WA = R, then R is the Cholesky factor of AᵀA.
3. Why is det(I − 2uu\*) = −1? (Hint: u is an eigenvector with eigenvalue −1, and every vector perpendicular to u has eigenvalue +1.)
4. Derive μ² = 2α(α − v\*a) from μu = a − αv.
5. Why is α − v\*a ≥ 0?
6. In the Lemma, what happens when a already points along v?
7. How many square roots does the paper need in total, and why 2 per step?
8. How does the paper obtain Hadamard's inequality from the reduction?
9. Why do no scaling problems appear if ‖aᵢ‖ ≤ 1 at the start?
10. Why is the sign choice v = e₁ risky numerically? What would you choose instead?

---

## 7. Suggested next reading
- Householder (1958), "A class of methods for inverting matrices" (reference [1] in this paper).
- Wilkinson, *The Algebraic Eigenvalue Problem* (1965), for the stability analysis of Householder transformations.
- Trefethen & Bau, *Numerical Linear Algebra*, Lecture 10 (Householder triangularization) for a clean modern treatment, including the sign choice.
- Golub & Van Loan, *Matrix Computations*, the section on Householder QR.

> I wrote these suggestions from memory, so check the details on Google Scholar or the publisher's site.