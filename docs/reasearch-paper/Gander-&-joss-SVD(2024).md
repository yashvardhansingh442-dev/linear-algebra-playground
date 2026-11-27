# Gander & Joss (2024): "Computing the SVD", Detailed Study Notes

> **Paper:** Walter Gander and Johann Joss, *Computing the SVD*, 24 November 2024 (25 pages).
> **What kind of paper this is:** a **survey and history paper** about the first three SVD algorithms. It is **not** the original Golub–Kahan paper. It describes and re-tests the algorithms of **Golub–Kahan (1965)**, **Golub–Businger (1967)** and **Reinsch / Golub–Reinsch (1967, published 1970)**.
> **Why it matters for the list:** it is the best modern companion to paper 04 (Golub & Kahan 1965), because it explains what that paper really proposed and what came after it.
> **Source of these notes:** the PDF you uploaded. Matrices and code in the scan were partly garbled; I only use numbers I could read and check.
> **Level:** Needs SVD, Householder reflections and basic QR iteration. Written in simple English.

---

## 0. The whole paper in 8 lines

1. The SVD is A = UΣVᵀ. The question is how to **compute** it reliably.
2. **Bad idea:** take square roots of the eigenvalues of AᵀA. Squaring destroys the small singular values.
3. **Golub–Kahan (1965):** first reduce A to **bidiagonal** form J with Householder reflections, then find the singular values of J (two methods, both using **Sturm sequences / bisection**).
4. **Golub–Businger (1967):** applies the **QR algorithm** (with implicit shifts) to a special 2n × 2n tridiagonal matrix with a **zero diagonal**.
5. **Reinsch (1967):** applies the same QR idea directly to the **bidiagonal matrix B**, by "chasing the bulge." This is the version that became standard (**Golub–Reinsch**, 1970).
6. The authors show that **Golub–Businger and Golub–Reinsch do the same basic operations**, only with different data structures.
7. Golub–Businger was **not accepted** for the Handbook because it sometimes **failed** (infinite loops, NaN shifts). Golub–Reinsch handled all the failure examples.
8. The paper ends with the history of the "Handbook for Automatic Computation."

---

## 1. Notation and key terms

| Term | Meaning |
|---|---|
| A ∈ ℝ^(m×n), m ≥ n | the matrix |
| A = UΣVᵀ | the SVD, with σ₁ ≥ ... ≥ σₙ ≥ 0 |
| U (m×m), V (n×n) | orthogonal; columns are left and right singular vectors |
| rank r | the number of nonzero singular values |
| **J** or **B** | upper **bidiagonal** matrix (nonzeros on the diagonal and superdiagonal only) |
| a₁..aₙ, b₁..bₙ₋₁ | diagonal and superdiagonal of J (Golub–Kahan notation) |
| q₁..qₙ, e₂..eₙ | diagonal and superdiagonal of B (Reinsch notation) |
| **Ã** | augmented matrix [[0, A],[Aᵀ, 0]] |
| **S** (or **K₀**) | the 2n × 2n symmetric tridiagonal matrix with **zero diagonal** built from J |
| **K = JᵀJ** | the n × n tridiagonal matrix used in Golub–Kahan's second algorithm |
| γ₁, ..., γ₂ₙ₋₁ | the off-diagonal entries of S in the ALGOL code (a₁, b₁, a₂, b₂, ...) |
| Sturm sequence | a sign-count trick for counting eigenvalues of a tridiagonal matrix below a number λ |
| bisection | repeatedly halving an interval to locate an eigenvalue |
| Givens rotation / reflection | a 2D rotation (or reflection) that zeroes one entry |
| bulge | an unwanted nonzero entry created by a shifted QR step and then "chased" down |
| splitting / deflation | when an off-diagonal entry becomes negligible, the problem breaks into smaller ones |
| η, ε, eps | machine precision |

---

## 2. Section-by-section notes

### Sections 1 and 2 (pages 1): Introduction and the pioneers
- States the SVD theorem for m ≥ n and the names of its parts.
- **The pioneers:** Christian Reinsch (1934–2022, TU München), Gene H. Golub (1932–2007, Stanford), William M. Kahan (born 1933, Berkeley).

### Section 3 (page 2): Connection to eigenvalues, and why not to use AᵀA

**Two identities**
- AᵀA = V (ΣᵀΣ) Vᵀ, so the eigenvalues of AᵀA are σᵢ², with eigenvectors in V. (eq. 2)
- AAᵀ = U ΣΣᵀ Uᵀ, so its eigenvalues are σ₁², ..., σₙ² plus m − n zeros. (eq. 3)

**Why computing σᵢ = √λᵢ(AᵀA) is bad.** Golub and Kahan wrote that forming AᵀA in floating point "does serious violence to the smaller singular values."

**The authors' test (Hilbert matrix):** the 10 × 7 matrix made from the first 7 columns of hilb(10). Compare √eig(AᵀA) with svd(A):

| Singular value (approx.) | Relative error of the AᵀA method |
|---|---|
| 1.70 | 1.3e-16 |
| 0.30 | 9.1e-16 |
| 0.027 | 2.7e-14 |
| 1.6e-3 | 2.6e-13 |
| 6.0e-5 | −8.1e-9 |
| 1.5e-6 | −5.3e-5 |
| 2.1e-8 | **3.8e-2** (about 4% wrong) |

**My explanation of the pattern (not stated in the paper).** Forming AᵀA squares the condition number. Here κ(A) ≈ 1.7 / 2.1e-8 ≈ 8e7, so κ(AᵀA) ≈ 6e15, which is about 1/eps. A singular value smaller than roughly √eps · σ₁ ≈ 1.5e-8 · 1.7 ≈ 2.5e-8 is therefore lost. The smallest value, 2.1e-8, sits right at that limit, which matches the 4% error.

### Section 4 (pages 2 to 8): The algorithm of Golub–Kahan, 1965

**The augmented matrix**

Ã = [[0, A],[Aᵀ, 0]], of size (m+n) × (m+n). (eq. 4)

If Ã (x; y) = μ (x; y), then Ay = μx and Aᵀx = μy, so AᵀAy = μ²y. Hence the **eigenvalues of Ã are ±σₖ plus m − n zeros**. This turns a singular value problem into a symmetric eigenvalue problem **without forming AᵀA**.

**Orthogonal invariance:** singular values do not change under A → PᵀAQ with P, Q orthogonal.

**Step 1: Bidiagonalize.** Choose P and Q (Householder reflections) so that

PᵀAQ = [J; 0], where J is upper bidiagonal with diagonal a₁..aₙ and superdiagonal b₁..bₙ₋₁.

Signs of the entries of J may be changed to their absolute values (a sign change is an orthogonal transformation), so we may take J with non-negative entries.

**Step 2: Make the augmented matrix tridiagonal.** With Ā = [[0, J],[Jᵀ, 0]] and a permutation P that interleaves the rows, we get

S = a symmetric tridiagonal matrix with **zero diagonal** and off-diagonal entries **a₁, b₁, a₂, b₂, ..., bₙ₋₁, aₙ**. (eq. 5)

The singular values of A are the **non-negative eigenvalues of S**.

**Step 3, algorithm 1: Sturm sequences and bisection.** Golub–Kahan note that one of the most accurate methods for tridiagonal eigenvalues uses **Sturm sequences** (Wilkinson's ALGOL program, 1962). The authors translated Wilkinson's `tridibisection` into MATLAB (the code is on pages 3 to 5) and wrote `SVDGolubKahan1`.

**Test A: the 18 × 12 matrix of rank 6.** Built as A = [[B, 2B],[3B, −B]], where B is 9 × 6 with rank 6. After Householder bidiagonalization (the code `Bidiagonalize` on page 5), the bidiagonal has **six large entries** (about 9 to 52 in size) followed by entries of size about 1e-15. So the six remaining singular values should be zero.
- `SVDGolubKahan1` gives six correct singular values (72.2659, 49.6303, 44.2887, 36.4274, 30.4163, 25.0174) and six values of size about 1e-15, agreeing with MATLAB's `svd`.

**Step 3, algorithm 2: use K = JᵀJ.** K is n × n tridiagonal, with diagonal a₁², a₂² + b₁², ... and off-diagonal aᵢbᵢ. Golub–Kahan argue that although the small eigenvalues of AᵀA are poorly determined, the eigenvalues of K are as well determined as those of S, because "the computation of the Sturm sequences is algebraically the same for both." K needs fewer operations, so it is preferable.
- `SVDGolubKahan2` gives the six large singular values correctly but returns **4.1e-7 instead of 0** for the seventh. The authors say the implementation "seems to have a problem with zero eigenvalues."
- **My interpretation (not in the paper):** K squares the values, so a zero singular value becomes an eigenvalue of rounding-error size (about 1e-13 here), and taking the square root gives about 4e-7.

**Kahan's recollection (pages 7 to 8)**
- His first SVD programs ran on an IBM 7094 at the University of Toronto in spring 1964, written in Fortran. He used Householder reduction to bidiagonal form, then **QR iteration** for all singular values and vectors, or **Sturm sequences** for only the extreme ones.
- He and Golub discovered at Stanford that they had been working on the same problem. They **wrote the 1965 paper over a weekend plus Monday**.
- The original programs are **lost**.

### Section 5 (pages 8 to 11): The algorithm of Golub–Businger, 1967

- **Source:** Stanford Technical Report **CS73** (31 July 1967): Part 1 by Golub, "Least Squares, Singular Values and Matrix Computations"; Part 2 by Businger, an **ALGOL procedure** for the SVD. The report is missing from Stanford's collection. Åke Björck sent the authors a copy.
- The ALGOL code has two parts:
  1. `Householder_bidiagonalization`, giving diagonal `alpha` and superdiagonal `beta`.
  2. `QR_diagonalization`, which runs the QR algorithm on the 2n × 2n zero-diagonal tridiagonal matrix with off-diagonals `gamma`.
- **Sign choice in the code:** `alpha[k] := if a[k,k] < 0 then sqrt(s) else -sqrt(s)`. This is the **cancellation-avoiding Householder sign choice** (the same idea as in the Householder notes). The MATLAB `Bidiagonalize` does the same with `if A(i,i) > 0, q(i) = −s`.
- **Testing it:** the code has `goto` statements, even a `goto` into an `if` clause, which MATLAB does not allow. So the authors compiled it with Jan van Katwijk's public-domain ALGOL 60 compiler instead of translating it.
- **Stopping rule:** scan for tiny entries |γᵢ| ≤ ε = η ‖K‖∞ and deflate.

### Section 5 (pages 11 to 12): The idea of Golub and the QR step

- Apply **Francis's QR algorithm with implicit shifts** to S (called K₀).
- Because eigenvalues of S come in ± pairs, Golub factors the **product (K − sI)(K + sI) = K² − s²I** instead of K − sI.
- For a zero-diagonal tridiagonal K with off-diagonals γ₁, γ₂, ..., the matrix K² − s²I looks pentadiagonal, but the diagonal next to the main one is zero, so it has only **three nonzero diagonals**.
- The first Givens reflection Z₁ is chosen to zero the (3,1) entry γ₁γ₂ of K² − s²I. This reflection is applied to K and creates a **bulge** in positions (3,1) and (1,3). Reflections Zᵖ of the form [[cos, 0, sin],[0, 1, 0],[sin, 0, −cos]] chase the bulge down and **keep the diagonal zero**.

### Section 6 (page 12): Shift strategy

The shift s² is the square of the eigenvalue of the bottom 4 × 4 block that is closest to γₜ₋₁². For the block with off-diagonals γₜ₋₃, γₜ₋₂, γₜ₋₁, the characteristic polynomial gives a quadratic in λ²:

**λ⁴ − (γₜ₋₃² + γₜ₋₂² + γₜ₋₁²) λ² + γₜ₋₃² γₜ₋₁² = 0.**

**Details in the ALGOL code** (`g0, g1, g2, g3, kappa`):
- Solve for the **larger** root g2 first, then get the smaller root as g3 = g1/g2 (**Vieta's formula**), which avoids cancellation.
- Pick the root closer to γₜ₋₁².
- **Weaknesses the authors point out:** there is **no check for a negative discriminant** and no check that g2 is not zero.

### Section 7 (pages 13 to 15): Worked example, step by step

Take the 4 × 4 bidiagonal J with diagonal 1, 1, 1, 1 and superdiagonal 2, 4, 6. Then K₀ has off-diagonals γ = (1, 2, 1, 4, 1, 6, 1).

**Checks I verified**
- Diagonal of K₀²: γ₁² = 1, γ₁² + γ₂² = 5, γ₂² + γ₃² = 5, γ₃² + γ₄² = 17, 17, 37, 37, γ₇² = 1. This **matches the paper's matrix**.
- First rotation Z₁: it must zero the entry 2 below the leading entry 1, so r = √(1² + 2²) = √5, cos = 1/√5 = **0.4472**, sin = 2/√5 = **0.8944**. This **matches Z₁**.
- **Frobenius check:** ‖J‖²_F = 1 + 4 + 1 + 16 + 1 + 36 + 1 = **60**, and this must equal Σσᵢ². After the first QR step the γ values are 2.4083, 1.4948, 3.8669, 1.5423, 5.8850, 0.0031, 0.0182, and the sum of their squares is **60.00**. Rotations preserve it.

**Convergence of the bottom entry γ₆ (the key observation)**

| Moment | γ₆ |
|---|---|
| original | 6 |
| after QR step 1 (zero shift) | 0.0031 |
| after QR step 2 (zero shift) | 4.8e-08 |
| after QR step 3 (shift κ = 3.33e-04) | 8.9e-18 |

This is **very fast convergence** (a shift makes it nearly cubic here). Then the first singular value, **0.0182**, is read off and the matrix is **deflated** (the size goes down by 2).

**The big conclusion of the section.** Running the same shifts on the 4 × 4 bidiagonal matrix directly gives **the same γ values** (up to signs). So **Golub–Businger and Golub–Reinsch do the same basic operations.** They differ in data structure (a vector of 2n − 1 numbers versus an n × n bidiagonal), shift strategy, exception handling and stopping criteria. The sign differences do not matter, because entries can be replaced by their absolute values.

### Section 8 (pages 15 to 16): Examples where Golub–Businger works
- The 18 × 12 matrix: correct in **18 iterations** (the first 6 singular values agree with MATLAB to about 13 or 14 digits; the zero ones come out around 1e-15).
- The matrix from the Handbook (page 150) with 1 on the diagonal, −1 below it and an extra row of −1. For n = 30, Golub–Businger needs **66 QR steps** (about **2 steps per singular value**). Golub–Reinsch needs **40**. The relative difference from MATLAB is 6.7e-16.
- With diagonal entries aᵢᵢ = n + 1 − i, the singular values are **σₙ₊₁₋ₖ = √(k(k+1))**, and for n = 150 both procedures find **all 150 values in one QR step**.

### Section 9 (pages 16 to 21): Where Golub–Businger fails

| Test matrix | What happens | Cause given by the authors |
|---|---|---|
| **B₁**: singular values 2.0000001, 2, 1.0000001, 1 (two clusters, gap 1e-7) | Correct result, but only **linear** convergence | close singular values |
| **B₂**: same with gap **1e-8** | **Infinite loop**; the shift becomes **NaN** after step 9 | the **discriminant** in the shift formula is negative (−8.9e-16) |
| **B₃**: singular values [2, 2, 1, 1] | Works in 11 QR steps | (multiple values are not always a problem) |
| **B₄**: values [1, 1, 1, 2, 2, 2] | **Infinite loop** | stopping test: ε = 5.66e-16 is **smaller** than |γ₂| = 7.77e-16, which stays constant, so the iteration never ends |
| **Wilkinson matrix** (n = 21, diagonal 100, 90, ..., 10, 0, 10, ..., 100) | 7 eigenvalues are correct after 27 QR steps, then an **infinite loop** | the discriminant is negative (−1.86e-9) |

**Golub–Reinsch has no problem** with B₂, B₄ and the Wilkinson matrix. For the Wilkinson matrix its results agree with MATLAB to about 14 digits.

### Section 10 (pages 21 to 23): The algorithm of Reinsch, 1967

**Setup.** Bidiagonalize A = PBQᵀ, with B having diagonal q₁..qₙ and superdiagonal e₂..eₙ. Since λₖ(BᵀB) = σₖ(B)², one could run implicit-shift QR on T = BᵀB (tridiagonal).

**Reinsch's clever idea: never form T; work with B alone.**
1. Choose a Givens rotation G₁ from the first column of T − σI.
2. Form B G₁. This creates a bulge in B.
3. Remove the bulge with a left rotation P₁ᵀ, which makes a new bulge on the right.
4. Continue alternately (right rotation G, left rotation P) until bidiagonal form is restored:

   B̃ = Pₙ₋₁ᵀ ··· P₁ᵀ B G₁ ··· Gₙ₋₁.

5. By the **implicit Q theorem**, this is mathematically **the same as a QR step on T = BᵀB**, but it avoids forming BᵀB and so avoids squaring.

(Cleve Moler made a film of this "chasing the bulge" in 1976; the paper gives the link.)

**Special cases handled**
- **Splitting:** if eᵢ = 0, B splits into B₁ and B₂ and svd(B) = svd(B₁) ∪ svd(B₂). The two parts can be computed **independently (even in parallel)**.
- **Cancellation:** if qᵢ = 0, then one singular value is zero. A sequence of Givens rotations rotates eᵢ₊₁ to zero, so the matrix splits.
- **Convergence test:** |eᵢ₊₁|, |qᵢ| ≤ ε · max(|qᵢ| + |eᵢ|) = ε‖B‖₁.
- **Deflation:** if eₙ is negligible, qₙ is a singular value and the iteration continues on order n − 1.

**Result on the 18 × 12 example:** 15 iterations, six correct singular values and six of size about 1e-14 to 1e-15, agreeing with MATLAB.

### Section 11 (page 23): Singular vectors
- With Golub–Businger or Golub–Reinsch it is easy: **accumulate** all the Householder and Givens transformations.
- Wilkinson's observation: accumulating the Givens transformations with even numbers into X and those with odd numbers into Y diagonalizes the bidiagonal: **Σ = X J Yᵀ**.
- Test: ‖UΣVᵀ − A‖ ≈ **1.5e-15** for the authors' code versus 1.1e-15 for MATLAB.
- With the Golub–Kahan algorithms it is **harder**: they proposed inverse iteration, and the main difficulty is to obtain **orthogonal** vectors.

### Section 12 (pages 23 to 24): Historical remarks
- **Reinsch's algorithm** was developed in 1967 but only published in **1970** (Numerische Mathematik 14:403–420). Reinsch explains that the Handbook refereeing was slow (transatlantic mail took over two weeks).
- **The Handbook project** ("Handbook for Automatic Computation"): editors F. L. Bauer, A. S. Householder, H. Rutishauser, K. Samelson. Volume I (ALGOL 60) appeared in 1967. **Volume II, Linear Algebra**, edited by J. H. Wilkinson and Ch. Reinsch, appeared in **1971**. Every contribution had to be refereed and pre-published in *Numerische Mathematik*.
- **Complex version:** the complex SVD was programmed in Fortran by Businger and Golub and appeared **earlier** in *Communications of the ACM* (Algorithm 358, 1969) because the editor was on the Stanford campus.
- **Why Golub–Businger was rejected.** Reinsch's own words: the Golub–Kahan shift technique (shift s for one QR step, then −s for the next, to restore the zero diagonal) was "disastrous" for a class of tridiagonal matrices common in physics, since at that time the convergence theory of shifted QR was not well understood. Convergence could be slow or fail entirely.
- The editors then proposed that **Golub and Reinsch publish jointly**. The **Golub–Reinsch algorithm** is described by the authors as "one of the best, most elegant and most reliable algorithms in numerical linear algebra," with over **3000 citations** (as of June 2019).

---

## 3. Comparison table

| | Golub–Kahan 1 (1965) | Golub–Kahan 2 (1965) | Golub–Businger (1967) | Golub–Reinsch (1967 / 1970) |
|---|---|---|---|---|
| Works on | S (2n × 2n, zero diagonal) | K = JᵀJ (n × n) | S, stored as a vector γ of length 2n − 1 | B (n × n bidiagonal) |
| Eigen-solver | Sturm sequences / bisection | Sturm sequences / bisection | **implicit-shift QR** (shifts s, then −s) | **implicit-shift QR**, bulge chasing |
| Forms JᵀJ? | no | **yes** (it squares) | no | no (implicit) |
| Accuracy of small σ | good | **poor for zero σ** (the authors saw 4e-7) | good | good |
| Singular vectors | hard (inverse iteration) | hard | easy (accumulate) | easy (accumulate) |
| Robustness | n/a | n/a | **fails** on some matrices (NaN shift, bad stopping test) | handled all test cases |
| Status | paper | paper | rejected for the Handbook | **adopted** (Handbook, 1970) |

---

## 4. What this means for the list (corrections to my earlier summary of paper 04)

My earlier file `04_golub_kahan_1965_singular_values.md` was written from memory and **blended several algorithms together**. After reading this survey, the correct picture is:
1. **Golub–Kahan 1965 itself** proposed Householder bidiagonalization followed by **Sturm-sequence/bisection** methods (on S or on K = JᵀJ). It did **not** present the bulge-chasing QR iteration on B.
2. The **implicit-shift QR iteration on the bidiagonal matrix** is the contribution of **Reinsch (1967)**, published as **Golub–Reinsch (1970)**. That is the algorithm that became standard.
3. The idea of running QR on the zero-diagonal matrix S (with the ±s shift trick) belongs to **Golub–Businger (1967)**.
4. Page numbers: this paper's reference list gives the Golub–Kahan article as **SIAM J. Numer. Anal. 2:202–224**, while my earlier file said 205–224. Please check the right numbers on the SIAM site.

---

## 5. Modern remarks (not in the paper; check before citing)
- Newer SVD codes in LAPACK add other drivers (for example divide-and-conquer), and Demmel and Kahan (1990) showed how a **zero-shift QR** variant computes singular values of bidiagonal matrices with **high relative accuracy**.
- The key lesson of this paper still holds: **never form AᵀA** if you need small singular values accurately.

---

## 6. Key formulas

| What | Formula |
|---|---|
| SVD | A = UΣVᵀ |
| Relation to eigenvalues | eig(AᵀA) = σᵢ², eig(AAᵀ) = σᵢ² plus m − n zeros |
| Augmented matrix | Ã = [[0, A],[Aᵀ, 0]], eig(Ã) = ±σₖ and m − n zeros |
| Bidiagonalization | PᵀAQ = [J; 0] |
| Tridiagonal form | S has zero diagonal and off-diagonals a₁, b₁, a₂, ..., aₙ |
| QR step trick | QR of K² − s²I instead of K − sI |
| Shift equation | λ⁴ − (γₜ₋₃² + γₜ₋₂² + γₜ₋₁²)λ² + γₜ₋₃²γₜ₋₁² = 0 |
| Vieta | smaller root = (product of roots) / (larger root) |
| Convergence test | |eᵢ₊₁|, |qᵢ| ≤ ε‖B‖₁ |
| Accumulation | Σ = X J Yᵀ |

---

## 7. Self-check questions

1. Why does forming AᵀA lose the small singular values? Estimate the smallest singular value you can still trust in double precision.
2. Show that the eigenvalues of [[0, A],[Aᵀ, 0]] are ±σₖ plus zeros.
3. Why may we replace the entries of J by absolute values?
4. What is the shape of S, and why is its diagonal zero?
5. Why does the sum of squares of the γ's stay equal to ‖J‖²_F during the QR steps?
6. What is a Sturm sequence used for?
7. Why does Golub factor K² − s²I instead of K − sI?
8. Why does the ALGOL code solve the shift quadratic for the larger root first?
9. List two reasons why Golub–Businger can loop forever on a matrix.
10. What does Reinsch gain by working with B instead of BᵀB?
11. When does B split, and why is splitting useful for parallel computing?
12. Why is it harder to get orthogonal singular vectors from the Golub–Kahan methods?

---

## 8. Suggested next reading
- **Golub & Kahan (1965)**, the original paper (upload it and I will do page-by-page notes).
- **Golub & Reinsch (1970)**, "Singular value decomposition and least squares solutions," *Numerische Mathematik* 14.
- **Wilkinson & Reinsch (1971)**, *Handbook for Automatic Computation, Vol. II: Linear Algebra*.
- **Demmel & Kahan (1990)**, on accurate singular values of bidiagonal matrices.
- **Trefethen & Bau**, Lectures 31 and 32 (computing the SVD).

> I wrote the suggestions above from memory, so verify titles and details on Google Scholar.