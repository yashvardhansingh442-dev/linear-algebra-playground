# Hestenes & Stiefel (1952): "Methods of Conjugate Gradients for Solving Linear Systems", Detailed Study Notes

> **Paper:** Magnus R. Hestenes and Eduard Stiefel, "Methods of Conjugate Gradients for Solving Linear Systems," *Journal of Research of the National Bureau of Standards*, Vol. 49, No. 6, December 1952, pp. 409-436 (Research Paper 2379). Dated Los Angeles, May 8, 1952.
> **Affiliations:** Hestenes: UCLA and the National Bureau of Standards (Institute for Numerical Analysis). Stiefel: ETH Zurich (Institute for Applied Mathematics) and UCLA. Work done on an NBS contract sponsored in part by the Office of Naval Research.
> **Source of these notes:** the PDF you uploaded. This is the **original paper**, 28 pages (PDF page p = journal page 408 + p). The scan is an image and many formulas were garbled in reading. Where a formula is unclear I either derived it myself (and say so) or describe it in words.
> **Level:** Needs linear algebra (symmetric positive definite matrices, inner products). Written in simple English.

---

## 0. The whole paper in 10 lines

1. **Problem:** solve Ax = k for a **symmetric positive definite** matrix A (nonsymmetric cases are handled by extensions).
2. **Algorithm (cg-method):** start with x₀, set p₀ = r₀ = k − Ax₀, then repeat: aᵢ = |rᵢ|²/(pᵢ,Apᵢ), xᵢ₊₁ = xᵢ + aᵢpᵢ, rᵢ₊₁ = rᵢ − aᵢApᵢ, bᵢ = |rᵢ₊₁|²/|rᵢ|², pᵢ₊₁ = rᵢ₊₁ + bᵢpᵢ.
3. **Finite termination:** if there were no rounding errors, the solution is reached in **at most n steps**.
4. **Orthogonality:** the residuals are mutually **orthogonal** and the directions pᵢ are mutually **conjugate** (A-orthogonal).
5. **Optimality:** xᵢ minimizes the error function f(x) = (h − x, A(h − x)) over the whole i-dimensional plane through x₀ spanned by p₀, ..., pᵢ₋₁.
6. **Error vs residual:** the **error vector's length decreases at every step**, but the **residual can increase**, so the residual is not a reliable measure of progress.
7. **Bigger picture:** the cg-method is a special case of the **method of conjugate directions (cd-method)**, which also contains **Gaussian elimination**.
8. **Rounding errors** destroy exact orthogonality, so the paper analyzes stability, suggests starting with a smooth residual, and recommends continuing past n steps or **restarting** (the (n+1)st and (n+2)nd estimates are often far better than the nth).
9. **Theory:** cg corresponds to **orthogonal polynomials**, **Gauss quadrature** and **continued fractions**, and it reproduces Lanczos's characteristic polynomial method.
10. **Tests:** from 4 × 4 hand examples up to a **106-equation** system solved on the Zuse relay computer in Zurich (good accuracy by the 90th step).

---

## 1. Notation dictionary

| Paper | Meaning | Today's usual name |
|---|---|---|
| A, A\* | the matrix and its transpose | A, Aᵀ |
| (x, y) | scalar product Σ xᵢyᵢ | xᵀy |
| \|x\| | length (Euclidean norm) | ‖x‖₂ |
| h | the exact solution of Ax = k | x\* |
| r = k − Ax | residual of x | r |
| y = h − x | error vector | e |
| f(x) = (h − x, A(h − x)) | **error function** | ‖e‖²_A (energy norm squared) |
| (x, Ay) = 0 | x and y are **conjugate** (A-orthogonal) | A-conjugate |
| aᵢ, bᵢ | step length and direction-update scalar | αₖ, βₖ |
| pᵢ | direction vectors | pₖ |
| μ(z) = (z, Az)/\|z\|² | **Rayleigh quotient** | μ(z) |
| cg-method | conjugate **gradient** method (pᵢ built from residuals) | CG |
| cd-method | conjugate **direction** method (pᵢ any conjugate set) | |
| Pᵢ | the i-dimensional plane through x₀ spanned by p₀..pᵢ₋₁ | affine Krylov plane (for cg) |
| πᵢ | the (n−i)-dimensional plane through xᵢ conjugate to p₀..pᵢ₋₁ | |
| Eᵢ | ellipsoid cut by Pᵢ from f(x) = f(x₀) | |
| x̄ᵢ | the **second set of estimates** ("smoother" than xᵢ) | |
| dᵢ | optional scale factor in the modified formulas | |
| Rᵢ(λ), Pᵢ(λ) | orthogonal polynomials attached to the process | Lanczos/CG polynomials |
| m(λ) | mass distribution (step function) | spectral measure |

**Note:** the paper numbers steps from 0 (x₀, r₀, p₀, a₀, b₀). Sections 12 and 13 use 1..n.

---

## 2. Section-by-section notes

### Section 1 (p. 409 to 410): Introduction

**What makes a good "machine method"** (a "machine method" = one for sequence-controlled machines, not a desk calculator):
1. **Simple**, a repetition of elementary routines needing **minimum storage**.
2. **Rapid convergence** if the number of steps needed is infinite; a method that (without rounding errors) gives the solution in **finitely many steps** is preferred.
3. **Stable** with respect to rounding errors; it should be possible to repeat the routine, starting with the previous result, to reduce rounding errors.
4. Each step should give **information and a better estimate** than the previous one.
5. Use as much of the **original data** as possible, and **preserve special properties** (such as many zero coefficients).

**Two methods fit best:** the **Gauss elimination method** and the **conjugate gradient method**. The authors' view: cg is better as a machine method, because
- (a) like elimination, it gives the solution in **n steps** if there is no rounding error;
- (b) it is **simpler to code** and needs **less storage**;
- (c) the matrix is **never altered**, so zeros are preserved, which suits systems from **difference equations for boundary value problems**;
- (d) at every step there is an **estimate**, an improvement on the previous one;
- (e) at any step one can **start anew** from the last estimate.

**Scope:** theory mostly for **positive definite symmetric** A; real matrices (the complex case is a simple extension). The paper shows that cg and elimination are both special cases of a method of **conjugate directions**.

**History given by the authors**
- The method was developed **independently by Stiefel** (ETH Zurich) and **by Hestenes** (with J. B. Rosser, G. Forsythe and L. Paige at the Institute for Numerical Analysis). This account was prepared jointly during Stiefel's stay at the NBS.
- First papers: Stiefel (1952) and Hestenes (1951 report). Reports by Stiefel and Rosser at a symposium on **23-25 August 1951**.
- **C. Lanczos** developed a closely related routine from his earlier eigenvalue paper.
- Tests and examples by R. Hayes, U. Hochstrasser, M. Stein.

### Section 2 (p. 410): Notation and terminology

- Solve **Ax = k**, A nonsingular, with solution **h**.
- Scalar product (x, y) = Σ xᵢyᵢ; length |x| = (x, x)^½; Cauchy–Schwarz (x, y)² ≤ (x, x)(y, y) (2:2); (x, Ay) = (A\*x, y).
- **Symmetric** (A = A\*), **positive definite** ((x, Ax) > 0 for x ≠ 0). Vectors x, y are **conjugate** (A-orthogonal) if (x, Ay) = 0, an extension of orthogonality.
- Eigenvalues and eigenvectors are defined as usual.
- **Unless stated otherwise A is symmetric positive definite.** For a nonsymmetric A, Bx = l with B = A\*A, l = A\*k is equivalent, but **numerically** different because forming A\*A introduces rounding errors; the applications in the paper do **not** compute A\*A.
- Residual r = k − Ax; **squared residual** |r|²; **error vector** h − x.

### Section 3 (p. 410 to 412): The cg-method

**Behavior described in words**
- An **iterative** method that **terminates in at most n steps if no rounding errors occur**. From x₀ it produces x₁, x₂, ..., each **closer to h** than the previous one.
- The residual rᵢ = k − Axᵢ is computed at each step, but it is **not a reliable measure of "goodness"**: one can construct cases in which the squared residual |rᵢ|² **increases at each step** (except the last) while the length of the error vector h − xᵢ **decreases monotonically**.
- If no rounding error occurs you reach xₘ (m ≤ n) with rₘ = 0, and that is the solution (normally m = n).
- With rounding, xₙ is only a good approximation. "Our experience indicates that frequently **xₙ₊₁ is considerably better than xₙ**." One should not continue too far, but **start anew** with the last estimate as the initial one. "This flexibility is one of the principal advantages of the method."

**The cg formulas (3:1)**

| | Formula |
|---|---|
| (a) | p₀ = r₀ = k − Ax₀ (x₀ arbitrary) |
| (b) | aᵢ = \|rᵢ\|² / (pᵢ, Apᵢ) |
| (c) | xᵢ₊₁ = xᵢ + aᵢpᵢ |
| (d) | rᵢ₊₁ = rᵢ − aᵢApᵢ |
| (e) | bᵢ = \|rᵢ₊₁\|² / \|rᵢ\|² |
| (f) | pᵢ₊₁ = rᵢ₊₁ + bᵢpᵢ |

- **Alternative formulas (3:2):** aᵢ = (pᵢ, rᵢ)/(pᵢ, Apᵢ) and bᵢ = −(rᵢ₊₁, Apᵢ)/(pᵢ, Apᵢ). They are slightly more complicated but let scale factors be changed during the computation.
- **Properties (3:3):** (rᵢ, rⱼ) = 0 and (pᵢ, Apⱼ) = 0 for i ≠ j. These can be used as **checks**.

**Using a full conjugate set.** Once you have n mutually conjugate vectors p₀..pₙ₋₁, the solution of Ax = k′ is

x = Σᵢ (pᵢ, k′)/(Apᵢ, pᵢ) · pᵢ (3:5),

and the (j, k) entry of A⁻¹ is Σᵢ pᵢⱼpᵢₖ/(pᵢ, Apᵢ). Two objections to formula (3:5): it needs **storing all the vectors**, and the results are **more affected by rounding errors** than the step-by-step routine (3:1).

**Three quantities, one that misbehaves:** in cg the **error vector** h − x and the **error function** f(x) both decrease every step, but the **squared residual** normally **oscillates and may even increase**. A modification (Section 7) makes all three decrease.

**By-product 1: characteristic roots.** With R₀ = P₀ = 1, Rᵢ₊₁ = Rᵢ − λaᵢPᵢ, Pᵢ₊₁ = Rᵢ₊₁ + bᵢPᵢ (3:6), the last polynomial Rₘ(λ) is a factor of the characteristic polynomial (equal to it when m = n). Roots can be found by Newton's method λ_{k+1} = λₖ − Rₘ(λₖ)/R′ₘ(λₖ) (3:7), without computing the polynomial's coefficients.

**By-product 2: determinant.** If m = n, **det A = 1/(a₀a₁···aₙ₋₁)**.

**Nonsymmetric A (3:8).** For a general nonsingular A: r₀ = k − Ax₀, p₀ = A\*r₀, aᵢ = |A\*rᵢ|²/|Apᵢ|², xᵢ₊₁ = xᵢ + aᵢpᵢ, rᵢ₊₁ = rᵢ − aᵢApᵢ, bᵢ = |A\*rᵢ₊₁|²/|A\*rᵢ|², pᵢ₊₁ = A\*rᵢ₊₁ + bᵢpᵢ. (Discussed in Section 10.)

### Section 4 (p. 412 to 414): The method of conjugate directions (cd-method)

**The idea.** cg is a **special case** of a general method in which the directions p₀, p₁, ... are only required to be **mutually conjugate** (4:2). Footnote: this method was presented from a different viewpoint by Fox, Huskey and Wilkinson (1948).

**cd routine (4:1)**
- Choose x₀, r₀ = k − Ax₀, and a direction p₀.
- aᵢ = (pᵢ, rᵢ)/(pᵢ, Apᵢ), xᵢ₊₁ = xᵢ + aᵢpᵢ, rᵢ₊₁ = rᵢ − aᵢApᵢ. The next pᵢ₊₁ is any vector conjugate to p₀..pᵢ.
- The cd-method does not say how to choose the p's. Different choices give different methods: choosing pᵢ₊₁ by (3:1f) gives **cg**; A-orthogonalizing the unit vectors (1,0,...), (0,1,0,...), ... gives **Gaussian elimination** (Section 12).

**Theorem 4:1.** The pᵢ are mutually conjugate; **rᵢ is orthogonal to p₀..pᵢ₋₁**; and (pᵢ, r₀) = (pᵢ, r₁) = ... = (pᵢ, rᵢ). Hence aᵢ = (pᵢ, r₀)/(pᵢ, Apᵢ) (4:4), so the estimates can be computed **without computing the residuals** when the p's don't depend on them.

**Theorem 4:2.** The cd-method is an **m-step method (m ≤ n)**: xₘ = h. *Proof idea:* let m be the first integer such that the error y₀ = h − x₀ lies in the span of p₀..pₘ₋₁ (m ≤ n since the p's are linearly independent). Then y₀ = α₀p₀ + ... + αₘ₋₁pₘ₋₁, and computing (pᵢ, r₀) shows αᵢ = aᵢ.

**The error function and its geometry**
- **f(x) = (h − x, A(h − x)) = (x, Ax) − 2(x, k) + (h, k)** (4:5). f ≥ 0, with f = 0 only at x = h. It measures the "goodness" of x.
- For a direction p: **f(x + αp) = f(x) − 2α(p, r) + α²(p, Ap)** (4:6), minimized at **α = (p, r)/(p, Ap)** (4:7), a gain of **(p, r)²/(p, Ap)** (4:8).

**Theorem 4:3.** xᵢ minimizes f on the line x = xᵢ₋₁ + αpᵢ₋₁, with f reduced by (pᵢ₋₁, rᵢ₋₁)²/(pᵢ₋₁, Apᵢ₋₁) (4:9). In fact **xᵢ minimizes f on the whole i-dimensional plane Pᵢ of points x = x₀ + α₀p₀ + ... + αᵢ₋₁pᵢ₋₁** (4:10). *(This is the key optimality property.)*

**Geometry.** f(x) = const is an ellipsoid of dimension n − 1 centered at h. The plane Pᵢ cuts it in an (i−1)-dimensional ellipsoid Eᵢ. **Corollary 1:** xᵢ is the **center** of Eᵢ.

**Theorem 4:4 (bounds for f without knowing h).** With y = h − x, r = k − Ax and the **Rayleigh quotient μ(z) = (z, Az)/|z|²** (4:12):

|r|²/μ(r) ≤ f(x) ≤ |r|²/μ(y) (4:11), μ(y) ≤ μ(r) (4:13), |r|/μ(r) ≤ |y| ≤ |r|/μ(y) (4:14).

*Proof ingredients:* Schwarzian quotients (4:15) and Cauchy–Schwarz (4:16).

**Theorem 4:5.** Any cd-method contains within it the inverse A⁻¹ (the sum formula of Section 3).

**Theorem 4:6 (geometric picture).** Let πᵢ be the (n−i)-dimensional plane through xᵢ conjugate to p₀..pᵢ₋₁. It contains xᵢ, xᵢ₊₁, ..., xₘ = h and meets the ellipsoid f(x) = f(x₀) in an ellipsoid Eᵢ′ **whose center is the solution h**. The point **xᵢ₊₁ is the midpoint of the chord Cᵢ of Eᵢ′ through xᵢ parallel to pᵢ.** In the **cg-method** the chord is **normal** to Eᵢ′ at xᵢ, i.e. in the direction of the gradient of f at xᵢ in πᵢ. Check: f(xᵢ + t·aᵢpᵢ) − f(xᵢ) = −(2t − t²)aᵢ²(pᵢ, Apᵢ), the other end of the chord is at t = 2, and the midpoint t = 1 is xᵢ₊₁.

*Reading the picture:* at each step the dimension of the space in which the solution is sought drops by one, so the process ends in **at most n steps**.

### Section 5 (p. 414 to 415): Basic relations in the cg-method

**Condition (5:2).** (5:1e) and (5:1f) hold for all i exactly when pₖ = |rₖ|² Σⱼ₌₀ᵏ rⱼ/|rⱼ|².

**Theorem 5:1.** The cg residuals and directions satisfy
- (rᵢ, rⱼ) = 0 (i ≠ j); (pᵢ, Apⱼ) = 0 (i ≠ j) (5:3a, 5:3b);
- (pᵢ, rⱼ) = 0 (i < j) and (pᵢ, rⱼ) = |rⱼ|² (i ≥ j) (5:3c);
- (rᵢ, Apⱼ) = (pᵢ, Apⱼ), and (rᵢ, Apⱼ) = 0 for i ≠ j, i ≠ j + 1 (5:3d).

So **residuals are mutually orthogonal and directions mutually conjugate.** *Proof:* by induction, using (5:1) and (5:2).

**Theorem 5:2.** The cg-method **is** a cd-method in which the pᵢ are obtained by **A-orthogonalizing the residual vectors rᵢ**. Conversely, a cd-method in which the residuals are mutually orthogonal is "essentially" a cg-method (a term meaning we disregard iterations ending in fewer than n steps).

**Theorem 5:3 (lengths and angles).** (pᵢ, pⱼ) = |rⱼ|²|pᵢ|²/|rᵢ|² for i ≤ j (5:6a); |pᵢ|² = |rᵢ|² + b²ᵢ₋₁|pᵢ₋₁|² = |rᵢ|⁴ Σⱼ₌₀ⁱ 1/|rⱼ|² (5:6b); (rᵢ, Arⱼ) = 0 for |i − j| > 1 (5:6c); (rᵢ, Arᵢ) = (pᵢ, Apᵢ) + b²ᵢ₋₁(pᵢ₋₁, Apᵢ₋₁) (5:6d). Hence **rᵢ is shorter than pᵢ** and **pᵢ makes an acute angle with pⱼ**.

**Theorem 5:4 (three-term recurrences).**
- p₁ = (1 + b₀)p₀ − a₀Ap₀; pᵢ₊₁ = (1 + bᵢ)pᵢ − aᵢApᵢ − bᵢ₋₁pᵢ₋₁ (5:7);
- r₁ = r₀ − a₀Ar₀; rᵢ₊₁ = (1 + b′ᵢ₋₁)rᵢ − aᵢArᵢ − b′ᵢ₋₁rᵢ₋₁, with b′ᵢ₋₁ = (aᵢ/aᵢ₋₁)bᵢ₋₁ (5:8, 5:9).

**Theorem 5:5 (many formulas for the scalars).**
- aᵢ = |rᵢ|²/(pᵢ, Apᵢ) = (pᵢ, rᵢ)/(pᵢ, Apᵢ) = (pᵢ, r₀)/(pᵢ, Apᵢ) (5:10);
- bᵢ = |rᵢ₊₁|²/|rᵢ|² = −(rᵢ₊₁, Apᵢ)/(pᵢ, Apᵢ) and a third equivalent form with (rᵢ₊₁, Arᵢ) (5:11);
- **1/a₀ = μ(r₀) and μ(pᵢ) < 1/aᵢ < μ(rᵢ) for i > 0** (5:12). Hence the **reciprocal of aᵢ lies between the smallest and largest eigenvalues of A**.

### Section 6 (p. 416 to 418): Properties of the estimates xᵢ

**Theorem 6:1.** The estimates x₀, x₁, ..., xₘ are distinct; xᵢ minimizes f on the plane Pᵢ through x₀..xᵢ. In the i-th step

**f(xᵢ₋₁) − f(xᵢ) = aᵢ₋₁|rᵢ₋₁|² = μ(pᵢ₋₁)|xᵢ₋₁ − xᵢ|²** (6:1),

and **f(xᵢ₋₁) − f(xⱼ) = aᵢ₋₁|rᵢ₋₁|² + ... + aⱼ₋₁|rⱼ₋₁|²** for i < j (6:2). Also xᵢ = x₀ + Σ aⱼpⱼ (6:3).

**Theorem 6:2.** Let Sᵢ be the **convex closure** of x₀, ..., xᵢ. Then **xᵢ is the point of Sᵢ whose error vector h − x is the shortest.** *Proof idea:* for x in Sᵢ, x = α₀x₀ + ... + αᵢxᵢ with αⱼ ≥ 0 summing to 1, and (xⱼ − xᵢ, xᵢ − x) > 0 shows |xⱼ − xᵢ| < |xⱼ − x| for i < j.

**Theorem 6:3 (key result).** At each step the **error vector yᵢ = h − xᵢ is reduced in length**:

**|yᵢ₋₁|² − |yᵢ|² = (f(xᵢ) + f(xᵢ₋₁))/μ(pᵢ₋₁)** (6:5).

So cg is a **method of successive approximations** that can be stopped before the last step. When this is done, the estimate can be improved using the next theorems.

**Theorems 6:4 and 6:5 (extrapolation).** The projections of xᵢ₊₁, ..., xₘ = h onto the plane Pᵢ lie on a straight line through xᵢ₋₁ and xᵢ in the order of enumeration, and the point

x″ = xᵢ + (f(xᵢ)/|rᵢ₋₁|²) pᵢ₋₁ (6:8)

is the **point in Pᵢ closest to the solution h**; it lies on the line xᵢ₋₁xᵢ **beyond xᵢ**. Formulas (6:9) and (6:10): 1/f(x″) = 1/f(xᵢ) − 1/f(xᵢ₋₁).

**Theorem 6:6.** The projections x′₁, ..., x′ₘ₋₁ of the points onto the line joining x₀ to h lie in order of enumeration, so the process moves toward the solution.

**Theorem 6:7 (why the name "conjugate gradients").** The gradient of f(x) in the plane πᵢ at xᵢ is a **scalar multiple of pᵢ**. *Reading it:* the first step relaxes along p₀ = the gradient of f at x₀ (a steepest-descent step); the next step relaxes along p₁, the gradient of f in π₁ at x₁; and so on. The dimension drops by one each step, so after at most n steps the solution is reached.

### Section 7 (p. 418 to 419): The second set of estimates x̄ᵢ

In applications from difference equations, a **smoother** estimate than xᵢ is useful. Define

c₀ = 1, cᵢ₊₁ = 1 + bᵢcᵢ (7:2a); x̄₀ = x₀, x̄ᵢ₊₁ = (xᵢ₊₁ + bᵢcᵢx̄ᵢ)/cᵢ₊₁ (7:2b).

**Theorem 7:1.** **pᵢ = cᵢ(k − Ax̄ᵢ)**: the conjugate gradient pᵢ is proportional to the residual of x̄ᵢ. Also cᵢ = |rᵢ|² Σⱼ 1/|rⱼ|² = |pᵢ|²/|rᵢ|² (7:3a), and x̄ᵢ is a weighted average of x₀..xᵢ with weights 1/|rⱼ|² (7:3b), so the coefficients sum to one.

**Theorem 7:2.** **x̄ᵢ is the point of the convex closure Sᵢ that has the smallest squared residual |k − Ax|²** (on Pᵢ it has the least squared residual), with minimum value |r̄ᵢ|² = |rᵢ|²/cᵢ = |rᵢ|⁴/|pᵢ|² (7:4). Moreover **the squared residuals |r̄ᵢ|² diminish monotonically**, with the reduction at step i equal to |r̄ᵢ₋₁|²/cᵢ (7:5). *(I checked this reduction formula by algebra: |r̄ᵢ|² = |rᵢ|²/cᵢ, |rᵢ|²/|rᵢ₋₁|² = bᵢ₋₁, and cᵢ = 1 + bᵢ₋₁cᵢ₋₁.)*

**Theorem 7:3.** The Rayleigh quotient of r̄ᵢ (i > 0) is **smaller** than that of rᵢ: μ(r̄ᵢ) < μ(rᵢ). A small μ(r) measures a **smooth** vector, so **x̄ᵢ is smoother than xᵢ**.

**Theorem 7:4.** f(x̄ᵢ) = f(xᵢ) + |r̄ᵢ|⁴ Σⱼ₌₀ⁱ⁻¹ [f(xⱼ) − f(xⱼ₊₁)]/|rⱼ|⁴ (7:7), and **f(xᵢ) < f(x̄ᵢ) < f(x̄ᵢ₋₁)** (7:8), so f(x̄ᵢ) decreases monotonically.

**Theorem 7:5.** The error vector yᵢ is **shorter** than ȳᵢ = h − x̄ᵢ, and ȳᵢ is shorter than ȳᵢ₋₁. So x̄ᵢ is **smoother** than xᵢ (smaller residual) but **less accurate** in distance to h.

*Overall:* the x̄ᵢ are the estimates where **all three quantities** (error length, error function and squared residual) **decrease**, at the price of a slightly longer error vector.

### Section 8 (p. 419 to 422): Propagation of rounding-off errors

**Setup.** The orthogonality relations (rᵢ, rₖ) = 0 and (Apᵢ, pₖ) = 0 hold **only approximately** with rounding errors, and the errors grow with |k − i|, so xₙ may not be as good as desired. Two remedies: a **subsidiary calculation** to reduce the errors, and **repeating the iteration**.

**8.1 Basic propagation formulas.** From (8:1):
- (rᵢ, rᵢ₊₁) = bᵢ₋₁aᵢ(Apᵢ₋₁, pᵢ) (8:5), first formula.
- (Apᵢ, pᵢ₊₁) = (1/aᵢ)(rᵢ, rᵢ₊₁) (8:8), second formula.
- Combining: **(rᵢ, rᵢ₊₁) = (bᵢ₋₁aᵢ/aᵢ₋₁)(rᵢ₋₁, rᵢ)** (8:9a) and **(Apᵢ, pᵢ₊₁) = bᵢ₋₁(Apᵢ₋₁, pᵢ)** (8:9b). *(I verified by algebra that (8:9a) and (8:9b) follow from (8:5) and (8:8).)*
- In relative form (8:10): the ratio (rᵢ, rᵢ₊₁)/|rᵢ|² equals (aᵢ/aᵢ₋₁) times the same ratio one step earlier.

**8.2 A stability condition.** **The larger the ratios aᵢ/aᵢ₋₁, the more rapidly the rounding errors accumulate.**

- By Theorem 5:5, **1/λ_max < aᵢ < 1/λ_min**, so **ρ = λ_max/λ_min** bounds the critical ratio aᵢ/aᵢ₋₁.
- If A is near a multiple of the identity (ρ near 1), cg is relatively stable. Section 18 shows examples where aᵢ/aᵢ₋₁ can be **any preassigned positive numbers**, so stability can be low.
- **Remedy (a theorem):** for a symmetric positive definite A with distinct eigenvalues there always exists an initial residual r₀ with **aᵢ/aᵢ₋₁ < 1** (hence stable). Take r₀ = (α₀, α₁ε, α₂ε², ..., αₙ₋₁εⁿ⁻¹) in the eigenvector basis; then aᵢ = 1/λᵢ + ε²(·) and aᵢ/aᵢ₋₁ = λᵢ₋₁/λᵢ + ε²(·) < 1 for small ε, since λ_min = λ₀ < λ₁ < ... By-product: approximate eigenvalues of A, and the residuals rᵢ are approximate eigenvectors.
- **Rule:** *"The cg-process should start with a smooth residual distribution, that is, one for which μ(r₀) is close to λ_min."* If necessary, smooth the first estimate by a relaxation process. A simpler method: modify cg by setting **bᵢ = 0** (so pᵢ = rᵢ) and choose aᵢ = α/μ(rᵢ) with 0 < α < 1.

**8.3 The end-correction.** The system (8:12) Σₖ (Apᵢ, pₖ)a′ₖ = (r₀, pᵢ) expresses h = x₀ + Σ a′ₖpₖ. The computed aₖ are approximations to the true a′ₖ. A correction:

Δaᵢ = (1/(pᵢ, Apᵢ)){(rᵢ₊₁, pᵢ) − (Apᵢ, pᵢ₊₁)aᵢ₊₁ − (Apᵢ, pᵢ₊₂)aᵢ₊₂ − ... − (Apᵢ, pₙ₋₁)aₙ₋₁} (8:18).

- It is better to compute **aᵢ from (8:19): aᵢ = (pᵢ, rᵢ)/(pᵢ, Apᵢ)** rather than (8:1b), because then (rᵢ₊₁, pᵢ) = 0 drops out, and the correction depends only on products (Apᵢ, pₖ) with i < k (influenced only by rounding errors **after** step i). The rounding errors in the last ~10 steps are small enough to neglect.
- For the same reason compute **bᵢ from (3:2b)** rather than (8:1d) for ill-conditioned matrices, where aᵢ and bᵢ can become much larger than 1.
- **Practical end-correction (8:20):** Δaᵢ = (rₙ, pᵢ)/(Apᵢ, pᵢ), used when the final residual rₙ is not small enough.

**8.4 Refinement of the cg-algorithm.** After each step, compute (Apᵢ₋₁, pᵢ) (which should be zero) and replace aᵢ by **āᵢ = |rᵢ|²/((Apᵢ, pᵢ) − bᵢ₋₁(Apᵢ₋₁, pᵢ))**, chosen so that (rᵢ, rᵢ₊₁) = 0. With dᵢ = 1 − bᵢ₋₁(Apᵢ₋₁, pᵢ)/(Apᵢ, pᵢ), āᵢ = aᵢ/dᵢ and b̄ᵢ = bᵢdᵢ. The **refined routine (8:24)** is: p₀ = r₀ = k − Ax₀, d₀ = 1, aᵢ = |rᵢ|²/((pᵢ, Apᵢ)dᵢ), xᵢ₊₁ = xᵢ + aᵢpᵢ, rᵢ₊₁ = rᵢ − aᵢApᵢ, bᵢ = |rᵢ₊₁|²dᵢ/|rᵢ|², pᵢ₊₁ = rᵢ₊₁ + bᵢpᵢ, dᵢ₊₁ = 1 − bᵢ(Apᵢ, pᵢ₊₁)/(Apᵢ₊₁, pᵢ₊₁). A more laborious alternative **re-conjugates** the vectors: p̄ᵢ = pᵢ − ((Apᵢ, pₖ)/(Apₖ, pₖ))pₖ (8:25), which corrects a vector, not just numbers.

### Section 9 (p. 423 to 424): Modifications of the cg-process

Replace pᵢ by dᵢpᵢ in (3:1), where dᵢ is an arbitrary positive scale factor (not the same dᵢ as in Section 8). This gives the general formulas (9:1) with connections (9:2) (derived from |rᵢ|² = aᵢ(rᵢ, Apᵢ) and the orthogonality of rᵢ and rᵢ₊₁). Special choices:

| Case | Choice | Result |
|---|---|---|
| I | pᵢ = the smoothed residual r̄ᵢ | d₀ = 1, dᵢ₊₁ = 1 + bᵢ (9:3); x̄ᵢ₊₁ = (xᵢ₊₁ + bᵢx̄ᵢ)/(1 + bᵢ) (9:4) |
| II | pᵢ = Σⱼ rⱼ/\|rⱼ\|² | dᵢ = \|rᵢ\|²; very simple formulas (9:5): p₀ = r₀/\|r₀\|², xᵢ₊₁ = xᵢ + pᵢ/(pᵢ,Apᵢ), rᵢ₊₁ = rᵢ − Apᵢ/(pᵢ,Apᵢ), pᵢ₊₁ = pᵢ + rᵢ₊₁/\|rᵢ₊₁\|²; the p's may grow in length (\|pᵢ₊₁\|² = \|pᵢ\|² + 1/\|rᵢ₊₁\|²), fine with floating-point operations |
| III | pᵢ = the correction added to xᵢ | aᵢ = 1 (9:6); d₀ = μ(r₀), dᵢ₊₁ = μ(rᵢ₊₁) − bᵢ-type formula |
| IV | aᵢ = reciprocal of the Rayleigh quotient of rᵢ | aᵢ = \|rᵢ\|²/(rᵢ, Arᵢ), d₀ = 1, dᵢ₊₁ = 1 − bᵢaᵢ₊₁/aᵢ |

**Conclusion:** "For purposes of computation the choice dᵢ = 1 appears to be the simplest, all things considered."

### Section 10 (p. 424 to 425): Extensions of the cg-method

**Symmetric but only nonnegative A.** The routine (3:1) still works and terminates when
1. rₘ = 0 (the solution is found), or
2. rₘ ≠ 0 but (Apₘ, pₘ) = 0, hence Apₘ = 0. Then x̄ₘ is a **least-squares solution**: the point where |k − Ax|² is smallest. (Here pₘ ≠ 0, otherwise rₘ = −bₘ₋₁pₘ₋₁ would contradict rₘ ⊥ pₘ₋₁.)

**General nonsingular A.** A\*A is symmetric, and Ax = k is equivalent to **A\*Ax = A\*k** (10:1). Applying (3:1) to this system gives the iteration (10:2) (same as (3:8)). Although the two systems are equivalent in theory, **they are not equivalent numerically**: use (10:2) with the **original A**, not the computed A\*A (which contains rounding errors).

**General B.** Choose a matrix B such that **BA is symmetric positive definite** (necessarily B = A\*H with H symmetric positive definite). Apply cg to **BAx = Bk** (10:3), giving algorithm (10:4): r₀ = k − Ax₀, p₀ = Br₀, aᵢ = |Brᵢ|²/(pᵢ, BApᵢ), xᵢ₊₁ = xᵢ + aᵢpᵢ, rᵢ₊₁ = rᵢ − aᵢApᵢ, bᵢ = |Brᵢ₊₁|²/|Brᵢ|², pᵢ₊₁ = Brᵢ₊₁ + bᵢpᵢ. With **B = A\*** this is (10:2); with **B = I** (A symmetric positive definite) it is the original cg.

**Generalized cd-method.** Choose vectors p₀..pₙ₋₁ and q₀..qₙ₋₁ with (qᵢ, Apⱼ) = 0 for i ≠ j and (qᵢ, Apᵢ) > 0 (10:5); then aᵢ = (qᵢ, rᵢ)/(qᵢ, Apᵢ) (10:6). It is shown that qᵢ = B\*pᵢ (10:7) for a B with BA symmetric positive definite, so (10:4) is the **most general cg-algorithm for any linear system**.

### Section 11 (p. 425 to 426): Construction of mutually conjugate systems

Choose n linearly independent vectors u₀..uₙ₋₁ and make them conjugate by **successive A-orthogonalization** (a Gram–Schmidt-like process):
p₀ = u₀, p₁ = u₁ − α₁₀p₀, ..., pᵢ = uᵢ − αᵢ₀p₀ − ... − αᵢ,ᵢ₋₁pᵢ₋₁ (11:1) with **αᵢⱼ = (uᵢ, Apⱼ)/(pⱼ, Apⱼ)** (11:2). A second, systematic scheme (11:7) does the same by updating the remaining uᵢ.

**The key remarks at the end of the section**
- Choosing **u₀ = r₀, u₁ = r₁, ..., uₙ₋₁ = rₙ₋₁** gives **exactly the cg-method**.
- Choosing **u₀ = k, u₁ = Ak, ..., uₙ₋₁ = Aⁿ⁻¹k** gives the **same estimates x₁, x₂, ... as cg with x₀ = 0**, with the pᵢ multiplied by nonzero scalar factors. *(In today's language: the cg estimates lie in the **Krylov subspaces** of A and k. The paper does not use that name here.)*
- Choosing **u₀ = (1,0,...,0), u₁ = (0,1,0,...), ...** gives **Gaussian elimination** (next section).

### Section 12 (p. 426 to 427): Connection with Gauss elimination

Now indices run 1..n, with eᵢ the unit vectors. Use u⁽¹⁾ᵢ = eᵢ and update u⁽ʲ⁺¹⁾ᵢ = u⁽ʲ⁾ᵢ − αᵢⱼpⱼ with αᵢⱼ = (Au⁽ʲ⁾ᵢ, eⱼ)/(Apⱼ, eⱼ), pᵢ = u⁽ⁱ⁾ᵢ (12:1). The resulting estimates xᵢ = xᵢ₋₁ + aᵢpᵢ with aᵢ = (pᵢ, k)/(Apᵢ, eᵢ) generate mutually conjugate p₁..pₙ and the solution xₙ = h.

**Computation scheme.** Write A and the identity side by side with the right side k (12:2). Multiply the first row by α₍ᵢ₁₎ = aᵢ₁/a₁₁ and subtract from the i-th row; this is **ordinary elimination**, and the rows of the identity part become the vectors pᵢ. At the end (12:4) the matrix P\*A is **triangular** (zeros below the diagonal), P is triangular, and **P\*AP = D is diagonal** with entries a₁₁, a⁽²⁾₂₂, ..., a⁽ⁿ⁾ₙₙ. **det P = 1, so det A = a₁₁a⁽²⁾₂₂···a⁽ⁿ⁾ₙₙ**, the product of the pivots.

**Behavior.**
- f(x₀), f(x₁), ..., f(xₙ) = 0 **decreases monotonically** (it is a cd-method).
- **No such statement holds for the lengths |yᵢ| of the error vectors**: for elimination the sequence **can increase** (except for the last step). This cannot happen in cg (Theorem 6:3).
- **Nonsymmetric A:** the interpretation changes. One finds two triangular matrices P and Q with Q\*AP diagonal (row interchanges may be needed); the general procedure is equivalent to the system (10:3) with B of the form B\*P.

### Section 13 (p. 427 to 428): An example (geometric)

**Aim:** construct an example where the elimination estimates x₀, x₁, ... satisfy |h − xᵢ₋₁| < |h − xᵢ| (error lengths increase), and show the order of elimination can matter.

**Construction (in words):** start with an (n−1)-dimensional ellipsoid Eₙ with center xₙ = h and axes of unequal length. Draw a chord Cₙ through xₙ not orthogonal to an axis. Choose xₙ₋₁ on the chord and pass a hyperplane Pₙ₋₁ through xₙ₋₁ conjugate to Cₙ; it cuts Eₙ in an (n−2)-dimensional ellipsoid Eₙ₋₁ centered at xₙ₋₁. Continue to build chords Cₙ, Cₙ₋₁, ..., C₁ (mutually conjugate), planes Pₙ₋₁, ..., P₁, points xᵢ with xᵢ closer to h than xᵢ₊₁ (for i < n − 1), and orthogonal unit vectors eₙ, ..., e₁. Choosing a coordinate system with origin x₀ and these axes makes elimination produce these points.

**Conclusion:** "Given a set of mutually conjugate vectors p₁, ..., pₙ and a starting point x₀, one can always choose a coordinate system such that the elimination method will generate the vectors p₁, ..., pₙ (apart from scalar factors) and the same estimates x₁, ..., xₙ of h." (The result may have no practical value but clarifies the **relationship between elimination and the cd-method**.)

### Section 14 (p. 428 to 429): A duality between orthogonal polynomials and n-dimensional geometry

**Orthogonal polynomials.** Let m(λ) be a nonnegative, nondecreasing function on [0, l] (a **mass distribution**) and use the Stieltjes integral ∫f dm. Two cases: (a) infinitely many points of increase; (b) **only n points of increase**. Orthogonalizing 1, λ, λ², ... gives polynomials R₀, R₁, ..., Rₙ (14:1) with **∫RᵢRₖ dm = 0 (i ≠ k)** (14:2) and **Rᵢ(0) = 1** (14:3). In case (b), Rₙ has its zeros at the n points of increase; all zeros of each Rᵢ are real, distinct and inside (0, l).

**Gauss mechanical quadrature (14:4):** if λ₁, ..., λₙ are the zeros of Rₙ, there are positive weights m₁, ..., mₙ with **∫R dm = Σ mₖR(λₖ)** for every polynomial R of degree ≤ 2n − 1.

**The correspondence.** Let A be symmetric positive definite with eigenvalues λ₁..λₙ and normalized eigenvectors e₁..eₙ, and let **r₀ = α₁e₁ + ... + αₙeₙ** (14:5), with **αᵢ² = mᵢ** (14:6). Then **Aᵏr₀ = Σ αᵢλᵢᵏeᵢ** (14:7). The map **λᵏ → Aᵏr₀** (k = 0..n−1) (14:8) sends polynomials of degree ≤ n − 1 to vectors, one-to-one.

**Theorem 14:1.** With the norm [∫R² dm]^½, the correspondence is **isometric**: ∫RR′ dm = (r, r′). **Theorem 14:2.** ∫RR′λ dm = (Ar, r′) (14:9): **multiplication by λ ↔ applying A**. *(Proof: use Gauss' formula, since n + k ≤ 2n − 1.)*

**Theorem 14:3.** For a symmetric positive definite A with distinct eigenvalues and a vector r₀ **not perpendicular to any eigenvector**, there is a mass distribution m(λ) related to A as above (a step function with jumps mₖ = αₖ² at λₖ).

**Key point:** given A and r₀ we can establish the correspondence **without computing eigenvalues**, because the scalar products (r, r′) and (Ar, r′) give the integrals. So the orthogonal polynomials R₀..Rₙ can be built using only computations of the type (14:12), and the vectors r₀, r₁, ..., rₙ₋₁ build an **orthogonal basis** of Euclidean n-space.

### Section 15 (p. 429 to 430): An algorithm for orthogonalization

Any three consecutive orthogonal polynomials satisfy a **three-term recurrence**: **Rᵢ₊₁(λ) = (dᵢ − aᵢλ)Rᵢ(λ) − cᵢRᵢ₋₁(λ)**, R₀ = 1, c₀ = 0 (15:1), with the normalization **dᵢ − cᵢ = 1** (15:2), so Rᵢ₊₁ = (1 + cᵢ − aᵢλ)Rᵢ − cᵢRᵢ₋₁. Define **Pᵢ(λ) = −(Rᵢ₊₁ − Rᵢ)/(aᵢλ)** (15:3), a polynomial of degree i, and **bᵢ₋₁ = cᵢaᵢ₋₁/aᵢ** (15:4). Then

- **Pᵢ = Rᵢ + bᵢ₋₁Pᵢ₋₁** and **Rᵢ₊₁ = Rᵢ − aᵢλPᵢ** (15:5);
- ∫PᵢPₖλ dm = 0 for i ≠ k (15:6);
- **aᵢ = ∫Rᵢ² dm / ∫Pᵢ²λ dm** (15:7) and **bᵢ₋₁ = ∫Rᵢ² dm / ∫Rᵢ₋₁² dm** (15:8).

These formulas, with R₀ = 1, b₋₁ = 0, determine all the polynomials.

### Section 16 (p. 430 to 431): A new approach to the cg-method; eigenvalues

Apply the correspondence (λ ↔ A) to the recurrences of Section 15 with the vector r₀ = k − Ax₀:

**pᵢ = rᵢ + bᵢ₋₁pᵢ₋₁, rᵢ₊₁ = rᵢ − aᵢApᵢ** (16:1), with **pᵢ = Pᵢ(A)r₀ and rᵢ = Rᵢ(A)r₀** (i = 0..n−1).

Using the isometry (Theorems 14:1, 14:2): **aᵢ = |rᵢ|²/(Apᵢ, pᵢ)** and **bᵢ₋₁ = |rᵢ|²/|rᵢ₋₁|²**. So the cg formulas **and their properties** (Sections 3 and 5) follow from orthogonal polynomial theory. *Termination in n steps:* (rₙ, rᵢ) = (Rₙ, Rᵢ) integral = 0 for all i < n, so rₙ = 0.

**Link to Lanczos.** The method "reestablishes also the methods of C. Lanczos for computing the characteristic polynomial of a given matrix." The polynomials Rᵢ lead finally to Rₙ(λ), the **characteristic polynomial of A with respect to r₀** (when r₀ satisfies the conditions of Theorem 14:3), and R₀, ..., Rₙ form a **Sturm sequence** for the eigenvalues.

**A dictionary between vectors and polynomials.** The smoothing vector r̄ᵢ of Section 7 corresponds to the polynomial R̄ᵢ(λ) of degree i with R̄ᵢ(0) = 1 having the **least-squares integral** on (0, l): α₁²R̄ᵢ(λ₁)² + ... + αₙ²R̄ᵢ(λₙ)² = minimum. *Use:* to estimate the **lowest eigenvalue λ₁**, start with r₀ near the corresponding eigenvector; the first term dominates, and the smallest root of R̄ᵢ approximates λ₁ (if i is not too large).

### Section 17 (p. 431): Example: Legendre polynomials

Take the Legendre polynomials adapted to (0, 1): **Rᵢ₊₁(λ) = ((2i+1)/(i+1))(1 − 2λ)Rᵢ(λ) − (i/(i+1))Rᵢ₋₁(λ)**, Rᵢ(0) = 1. Then

**aᵢ = (4i + 2)/(i + 1), cᵢ = i/(i + 1), bᵢ₋₁ = (2i − 1)/(2i + 1)** (17:1).

Let A be symmetric with the roots of the Legendre polynomial Rₙ as eigenvalues and r₀ = Σ αᵢeᵢ with mᵢ = αᵢ² the Gauss weights. Then cg gives the aᵢ, bᵢ of (17:1), and

- **(rᵢ, rᵢ) = bᵢ₋₁···b₀(r₀, r₀) = (r₀, r₀)/(2i + 1)** for i < n (the residuals **decrease**);
- the Rayleigh quotient is **(rᵢ, Arᵢ)/|rᵢ|² = 1/aᵢ + bᵢ₋₁/aᵢ₋₁ = 1/2 for all i**.

**Meaning:** all residuals have the same Rayleigh quotient, which shows that, "unlike many other relaxation methods, the cg-process does not necessarily have the tendency of smoothing residuals." The **Chebyshev polynomials** give an example where aᵢ, bᵢ are **constant for i > 0**.

### Section 18 (p. 431 to 432): Continued fractions

For a mass distribution of type (b), let F(λ) = m₁/(λ − λ₁) + ... + mₙ/(λ − λₙ) (18:1). Expanding it as a **continued fraction** (18:2) gives the denominators Rᵢ via the same recurrence (18:3) (with dᵢ = cᵢ + 1), the numbers bᵢ by (15:4), and **F(λ) = Qₙ₋₁(λ)/Rₙ(λ)** with **Qₙ₋₁(λ) = Σ mᵢ Π_{j≠i}(λ − λⱼ)**.

**Geometry:** the eigenvalues of A **with respect to r₀** are the zeros of Qₙ₋₁; they are the reciprocals of the squared semi-axes of the (n−2)-dimensional ellipsoid cut from (r, Ar) = 1 by the hyperplane (r₀, r) = 0. Qₙ₋₁ is the **characteristic polynomial of A with respect to r₀**.

- **Theorem 18:1.** The numbers aᵢ, bᵢ of the cg-process of A and r₀ **can be computed by expanding into a continued fraction the quotient built from the characteristic polynomial of A with respect to r₀ and the ordinary characteristic polynomial of A.**
- **Theorem 18:2.** If r₀ is the sum of the normalized eigenvectors of A (all mᵢ = 1), the aᵢ, bᵢ come from expanding the **logarithmic derivative of the characteristic polynomial** into a continued fraction.
- **Theorem 18:3 (no restrictions).** Given any two sequences of **positive** numbers a₀..aₙ₋₁ and b₀..bₙ₋₂, there is a symmetric positive definite A and a vector r₀ such that cg produces exactly these aᵢ, bᵢ. *(Sketch: compute cᵢ, dᵢ, form the continued fraction, decompose into partial fractions, and show λᵢ > 0, mᵢ > 0 using the Sturm-sequence property and the fact that F is a decreasing function of λ.)*

**Consequences stated by the authors:** the aᵢ **can increase as desired** (used in Section 8.2), and since bᵢ = |rᵢ₊₁|²/|rᵢ|² there is **no restriction at all on the behavior of the residual length**: there are certainly examples where the residual vectors **increase in length** although the error vector h − x decreases at each step.

### Section 19 (p. 433 to 436): Numerical illustrations

**Which formulas?** Three sets for the symmetric case:
- **(19:1)** aᵢ = (pᵢ, rᵢ)/(pᵢ, Apᵢ), bᵢ = −(rᵢ₊₁, Apᵢ)/(pᵢ, Apᵢ);
- **(19:2)** aᵢ = |rᵢ|²/(pᵢ, Apᵢ), bᵢ = |rᵢ₊₁|²/|rᵢ|²;
- **(19:3)** the refined version with dᵢ.
- Nonsymmetric: only **(19:4)** aᵢ = |A\*rᵢ|²/|Apᵢ|², bᵢ = |A\*rᵢ₊₁|²/|A\*rᵢ|².

**Findings**
- **(19:1) gave the best results.** (19:2) was about as good except for very ill-conditioned matrices; most experiments used (19:2) because it is somewhat simpler.
- (19:3) was designed to improve (rᵢ, rᵢ₊₁) = 0 and (pᵢ, Apᵢ₊₁) = 0 (19:5), but it **disturbed** the relations (pᵢ, rᵢ₊₁) = 0 and (pᵢ, Apᵢ₊₁) = 0 (19:6). The geometric interpretation says to satisfy (19:6) rather than (19:5), so **(19:1) is superior to (19:3)**.
- A variant **(19:2′)** bᵢ = (|rᵢ₊₁|² − (rᵢ₊₁, rᵢ))/|rᵢ|² corrects rounding errors; a preliminary test says it is better than (19:2) and perhaps as good as (19:1).
- Floating operations should be used. **The (n+1)st and (n+2)nd iterations are normally far superior to the nth.**

**Example 1 (no rounding errors), the 4 × 4 matrix**

A = [[1, 2, −1, 1], [2, 5, 0, 2], [−1, 0, 6, 0], [1, 2, 0, 3]]

with k = (0, 2, −1, 1), x₀ = (1, 0, 0, 0) (Table 1). The residuals, steps and scalars are in Section 3 of these notes below (I rechecked every entry by hand). The solution is **h = (−65, 24, −11, 6)**. *Second version:* with h = (1, 1, 1, 1) (so k = (3, 9, 5, 6)) and x₀ = 0, Table 2 gives the same process in scaled integers, and Table 3 gives elimination on the same system. **Error lengths |yᵢ|:**

| i | cg-method | elimination |
|---|---|---|
| 0 | 2.0 | 2.00 |
| 1 | 0.7 | 2.65 |
| 2 | 0.67 | 4.69 |
| 3 | 0.65 | 6.48 |
| 4 | 0.0 | 0.00 |

*In cg the error decreases monotonically; in elimination it **increases** except at the last step.*

**Example 2 (well-conditioned 6 × 6).** A is symmetric positive definite with eigenvalues in .6035 ≤ λ ≤ 4.7357 (ratio ≈ 7.8). Run on an **IBM card programmed calculator** with about seven significant figures, with x₀ = 0 and h = (1, 1, 1, 1, 1, 1). Table 4: after **6 steps** the estimate is correct to about 6 decimals (x₆ ≈ 0.999998, ...), with the residual of the order 10⁻⁵ or smaller.

**Example 3 (ill-conditioned 3 × 3, built by Stiefel).**

6x + 13y − 17z = 1, 13x + 29y − 38z = 2, −17x − 38y + 50z = −3, solution **x = 1, y = −3, z = −2**.

Eigenvalues λ₁ = .0588, λ₂ = .2007, λ₃ = 84.7405, ratio λ₃/λ₁ = **1441**. The formulas (19:1), (19:2), (19:3) were used with **five significant figures** throughout, and again with ten digits for comparison (Table 5, starting at x₀ = (1, 0, 0)). In the third iteration (19:1) gave the better result; in the fourth, (19:1) and (19:2) were equally good and superior to (19:3). Results after the final step:

| | cg-method (19:1) | Elimination |
|---|---|---|
| x | .99424 | 1.06603 |
| y | −2.99518 | −3.00506 |
| z | −1.99328 | −2.00180 |

**Observation:** "the cg-method and elimination method appear to be equally effective. The cg-method has the advantage that an improvement can be made by taking one additional step." The example also shows that **the size of the residual is not a reliable criterion**: at step 3 the residuals in case 1 are smaller than in case 3, although the estimate in case 1 is far from the solution, while case 3 is close.

**Further examples (p. 436)**
- **Largest system solved:** a linear symmetric system of **106 difference equations**, on the **Zuse relay computer** at the Institute for Applied Mathematics in Zurich (Hochstrasser). The estimate at the **90th step** had acceptable accuracy.
- **Up to 12 unknowns** on the IBM card programmed calculator: when the ratio λ_max/λ_min was **4.9**, a satisfactory solution came **by the third step**; when it was **100**, **fifteen steps** were needed for six correct digits (floating operations were not used; six or seven significant figures were kept).
- **Nonsymmetric** small systems were solved on the **SWAC**. "The results indicate that the method is very suitable for high speed machines." A report was being prepared at the NBS in Los Angeles.

---

## 3. Worked checks (verify every number)

**Check 1: Example 1 step by step (all numbers verified by hand).** A, k and x₀ as above.
- **Step 0:** r₀ = k − Ax₀ = (0,2,−1,1) − (1,2,−1,1) = **(−1,0,0,0)**; p₀ = r₀; Ap₀ = **(−1,−2,1,−1)**; a₀ = |r₀|²/(p₀,Ap₀) = 1/1 = **1**; x₁ = x₀ + p₀ = **(0,0,0,0)**; r₁ = r₀ − Ap₀ = **(0,2,−1,1)**.
- **Step 1:** b₀ = |r₁|²/|r₀|² = 6/1 = **6**; p₁ = r₁ + 6p₀ = **(−6,2,−1,1)**; Ap₁ = **(0,0,0,1)**; a₁ = 6/1 = **6**; x₂ = (0,0,0,0) + 6p₁ = **(−36,12,−6,6)**; r₂ = r₁ − 6Ap₁ = **(0,2,−1,−5)**.
- **Step 2:** b₁ = |r₂|²/|r₁|² = 30/6 = **5**; p₂ = r₂ + 5p₁ = **(−30,12,−6,0)**; Ap₂ = **(0,0,−6,−6)**; a₂ = 30/36 = **5/6**; x₃ = x₂ + (5/6)p₂ = **(−61,22,−11,6)**; r₃ = r₂ − (5/6)Ap₂ = **(0,2,4,0)**.
- **Step 3:** b₂ = 20/30 = **2/3**; p₃ = r₃ + (2/3)p₂ = **(−20,10,0,0)**; Ap₃ = **(0,10,20,0)**; a₃ = 20/100 = **1/5**; x₄ = x₃ + (1/5)p₃ = **(−65,24,−11,6)**.
- **Direct check that x₄ = h:** A(−65,24,−11,6) = (−65+48+11+6, −130+120+12, 65−66, −65+48+18) = **(0,2,−1,1) = k** ✓. All entries match Table 1.

**Check 2: orthogonality and conjugacy (Theorem 5:1).**
- (r₀,r₁) = 0, (r₁,r₂) = 4+1−5 = 0, (r₂,r₃) = 4−4+0 = 0, (r₁,r₃) = 4−4 = 0 ✓.
- (p₀,Ap₁) = 0, (p₁,Ap₂) = 6−6 = 0, (p₂,Ap₃) = 120−120 = 0 ✓.

**Check 3: determinant formula det A = 1/(a₀a₁···aₙ₋₁).** The product of the aᵢ is 1 · 6 · (5/6) · (1/5) = **1**. Direct computation: eliminating gives pivots 1, 1, 1, 1, so det A = **1** ✓ (this also matches Table 3).

**Check 4: error function and Theorem 6:1.** f(xᵢ) = (yᵢ, rᵢ): f(x₀) = (−66,24,−11,6)·(−1,0,0,0) = 66; f(x₁) = 65; f(x₂) = 29; f(x₃) = 4; f(x₄) = 0.
- Differences 1, 36, 25, 4 = aᵢ|rᵢ|² = 1·1, 6·6, (5/6)·30, (1/5)·20 ✓ (eq. 6:1).
- Total: f(x₀) = **66 = 1 + 36 + 25 + 4** ✓ (eq. 6:2).

**Check 5: error length decreases, residual increases (Theorem 6:3 and Section 18).**
- Squared error lengths: |y₀|² = 5089, |y₁|² = 4958, |y₂|² = 1010, |y₃|² = 20, |y₄|² = 0: **strictly decreasing** ✓.
- Squared residuals: |r₀|² = 1, |r₁|² = 6, |r₂|² = 30, |r₃|² = 20, |r₄|² = 0: **they rise from 1 to 30 first**, exactly the effect the authors warn about.
- Theorem 6:3 at i = 1: |y₀|² − |y₁|² = 131 and (f(x₁) + f(x₀))/μ(p₀) = (65 + 66)/1 = **131** ✓ (μ(p₀) = (p₀,Ap₀)/|p₀|² = 1).

**Check 6: the second version (h = (1,1,1,1)).** A(1,1,1,1) = (3,9,5,6) = k ✓. With x₀ = 0: Ap₀ = (22,63,27,39) (matches Table 2), a₀ = 151/1002 (since |r₀|² = 151, (p₀,Ap₀) = 1002; matches the "β₁ = 1002, γ₁ = β₁/151" in the table), x₁ = (151/1002)(3,9,5,6) ≈ (0.452, 1.356, 0.753, 0.904), so y₁ ≈ (0.548, −0.356, 0.247, 0.096) and **|y₁| ≈ 0.705**, matching the table's 0.7 ✓.

**Check 7: Example 3 data.** Solution check: 6(1) + 13(−3) − 17(−2) = 1 ✓; 13 + 29(−3) − 38(−2) = 2 ✓; −17 − 38(−3) + 50(−2) = −3 ✓. The trace is 6 + 29 + 50 = 85 and λ₁ + λ₂ + λ₃ = 85.0000 ✓. det A = 1 (direct calculation), and λ₁λ₂λ₃ ≈ 1.000 ✓. The ratio 84.7405/.0588 = 1441 ✓.

**Check 8: Legendre example (Section 17).** (rᵢ, rᵢ)/(r₀, r₀) = bᵢ₋₁···b₀ = (2i−1)/(2i+1) · ... · 1/3 = 1/(2i+1) ✓. Rayleigh quotient: 1/aᵢ + bᵢ₋₁/aᵢ₋₁ = (i+1)/(4i+2) + i/(2(2i+1)) = (2i+1)/(2(2i+1)) = **1/2** ✓.

**Check 9: equivalence of the formulas for bᵢ.** From rᵢ₊₁ = rᵢ − aᵢApᵢ and (rᵢ₊₁, rᵢ) = 0: |rᵢ₊₁|² = −aᵢ(rᵢ₊₁, Apᵢ), and |rᵢ|² = aᵢ(pᵢ, Apᵢ). Dividing: |rᵢ₊₁|²/|rᵢ|² = −(rᵢ₊₁, Apᵢ)/(pᵢ, Apᵢ) ✓ (so (3:1e) = (3:2b)).

---

## 4. What this means for my earlier notes on paper 07 (corrections)

My earlier file `07_hestenes_stiefel_1952_conjugate_gradients.md` was written from memory. Compared with the real paper:
1. **Citation:** journal, volume, issue, year and pages (J. Res. NBS 49(6), 1952, pp. 409-436, 28 pages) are **confirmed** ✓.
2. **"Seen as a direct method and ignored":** my earlier file said the method was first seen as a direct method and neglected until the 1970s. That history is **not in this paper**. The paper itself already treats cg as a practical iteration: it says rounding errors destroy the n-step property, recommends **continuing beyond n steps or restarting**, shows the (n+1)st and (n+2)nd estimates are often far better, and analyzes stability (Section 8). The authors also solved a 106-equation system. (My statements about the 1970s rediscovery come from memory and I cannot check them here.)
3. **Convergence bound:** the bound ‖eₖ‖_A ≤ 2((√κ − 1)/(√κ + 1))ᵏ‖e₀‖_A in my earlier file is **not in this paper**. The paper has the Rayleigh-quotient bounds (4:11) to (4:14), the monotone decrease of error length (6:5), and the stability ratios aᵢ/aᵢ₋₁, but no Chebyshev-based rate. (The Chebyshev-type bound came from later analysis; I am recalling this from memory.)
4. **"Converges in at most m steps if A has m distinct eigenvalues":** not stated in this paper. The paper's finite-termination result is m ≤ n.
5. **Notation:** the paper uses aᵢ, bᵢ (my earlier file used αₖ, βₖ).
6. **Krylov subspaces:** the name does not appear, but Section 11 shows that choosing uᵢ = Aⁱk gives the cg estimates (with x₀ = 0), and Theorem 4:3 gives the optimality of xᵢ on the plane Pᵢ, which is the Krylov statement.
7. **Extensions:** my earlier file said general A needs GMRES, BiCGSTAB or MINRES. In this paper, nonsymmetric systems are handled through **A\*A** (formulas (3:8) and (10:2)) and a **general B with BA symmetric positive definite** (10:4). GMRES and the others came later.
8. **Preconditioning:** the word does not appear in this paper. Formula (10:4) with a general B is related, but I am not sure it should be called preconditioning in the modern sense.
9. **Things my earlier file missed:** the cd-method and the elimination connection (Sections 4, 11 to 13), the smoothed estimates x̄ᵢ (Section 7), the rounding-error analysis and stability condition (Section 8), the extrapolation theorems (6:4 to 6:6), the orthogonal polynomial and continued fraction theory (Sections 14 to 18), the determinant and characteristic-polynomial by-products, and the numerical tests.

---

## 5. Modern remarks (not in the paper; check before citing)
- **Names:** the method is now just called CG. The nonsymmetric formulas (3:8) and (10:2) are now usually called **CGNR / CGLS** (conjugate gradients on the normal equations). I am writing this from memory.
- **Preconditioned CG** and the convergence bound with √κ are standard in later literature, as are Lanczos-based interpretations. The paper's Section 16 already shows the link with **Lanczos** (his 1950 paper is reference [10] in this paper, which matches the citation in my earlier file on paper 05).
- Later codes use **restarting** and **residual replacement** to control rounding errors, which echo the ideas of Section 8.

---

## 6. Key formulas

| What | Formula |
|---|---|
| Start | p₀ = r₀ = k − Ax₀ |
| Step length | aᵢ = \|rᵢ\|²/(pᵢ, Apᵢ) = (pᵢ, rᵢ)/(pᵢ, Apᵢ) |
| Update x | xᵢ₊₁ = xᵢ + aᵢpᵢ |
| Update r | rᵢ₊₁ = rᵢ − aᵢApᵢ |
| Direction scalar | bᵢ = \|rᵢ₊₁\|²/\|rᵢ\|² = −(rᵢ₊₁, Apᵢ)/(pᵢ, Apᵢ) |
| Update p | pᵢ₊₁ = rᵢ₊₁ + bᵢpᵢ |
| Orthogonality | (rᵢ, rⱼ) = 0, (pᵢ, Apⱼ) = 0 (i ≠ j) |
| Error function | f(x) = (h − x, A(h − x)) |
| Gain per step | f(xᵢ₋₁) − f(xᵢ) = aᵢ₋₁\|rᵢ₋₁\|² |
| Rayleigh quotient | μ(z) = (z, Az)/\|z\|² |
| Bounds | \|r\|²/μ(r) ≤ f(x) ≤ \|r\|²/μ(y) |
| Eigenvalue range | 1/λ_max < aᵢ < 1/λ_min; μ(pᵢ) < 1/aᵢ < μ(rᵢ) |
| Error shrinks | \|yᵢ₋₁\|² − \|yᵢ\|² = (f(xᵢ) + f(xᵢ₋₁))/μ(pᵢ₋₁) |
| Determinant | det A = 1/(a₀a₁···aₙ₋₁) |
| Stability | large aᵢ/aᵢ₋₁ means fast accumulation of rounding errors |
| Smoothed estimate | x̄ᵢ₊₁ = (xᵢ₊₁ + bᵢcᵢx̄ᵢ)/cᵢ₊₁, c₀ = 1, cᵢ₊₁ = 1 + bᵢcᵢ |
| Nonsymmetric | aᵢ = \|A\*rᵢ\|²/\|Apᵢ\|², bᵢ = \|A\*rᵢ₊₁\|²/\|A\*rᵢ\|², pᵢ₊₁ = A\*rᵢ₊₁ + bᵢpᵢ |
| Polynomials | Rᵢ₊₁ = Rᵢ − aᵢλPᵢ, Pᵢ = Rᵢ + bᵢ₋₁Pᵢ₋₁; rᵢ = Rᵢ(A)r₀, pᵢ = Pᵢ(A)r₀ |

---

## 7. Self-check questions

1. List the five properties of a good "machine method." Which ones does cg satisfy better than elimination, according to the authors?
2. Why does the cg-method not change the matrix A, and why is that useful?
3. Show that (3:1e) and (3:2b) give the same bᵢ. (Check 9.)
4. Why can the squared residual increase while the error length decreases? Find such an example in Example 1.
5. Prove Theorem 4:2 (the cd-method terminates in m ≤ n steps).
6. Derive (4:7) and (4:8) from (4:6).
7. Why is xᵢ the center of the ellipsoid Eᵢ (Corollary 1)? Describe the chord picture of Theorem 4:6.
8. Why does Theorem 6:7 justify the name "conjugate gradients"?
9. Why do the aᵢ lie between 1/λ_max and 1/λ_min?
10. Explain the rule "start with a smooth residual distribution." What does it do to the ratios aᵢ/aᵢ₋₁?
11. What does the "end-correction" Δaᵢ do, and why is it better to compute aᵢ from (8:19)?
12. Choosing uᵢ = eᵢ in Section 11 gives elimination, uᵢ = rᵢ gives cg. What does uᵢ = Aⁱk give?
13. State the correspondence λᵏ ↔ Aᵏr₀ and explain why multiplication by λ corresponds to applying A.
14. Derive the termination of cg in n steps from the orthogonality of the polynomials Rᵢ.
15. What does Theorem 18:3 say about the behavior of the residual length?
16. Why did the authors prefer formulas (19:1) over (19:3)?

---

## 8. Suggested next reading
**From the paper's own reference list (verified from the document):**
- **Lanczos (1950)**, "An iteration method for the solution of the eigenvalue problem of linear differential and integral operators," *J. Res. NBS* 45, 255 (RP 2133). This is paper 05 on your list.
- **Lanczos (1951)**, "Solution of systems of linear equations by minimized iterations," NAML Report 52-13.
- **Stiefel (1952)**, "Über einige Methoden der Relaxationsrechnung," *Z. angew. Math. Physik* 3.
- **Hestenes (1951)**, "Iterative methods for solving linear equations," NAML Report 52-9, NBS.
- **Fox, Huskey & Wilkinson (1948)**, *Quarterly Journal of Mechanics and Applied Mathematics* 1, 149-173 (the cd-method viewpoint).
- **Szegő**, *Orthogonal Polynomials*, AMS Colloquium Publications 23 (1939); **Wall**, *Analytic Theory of Continued Fractions* (1948).
- **Hochstrasser**, thesis, ETH Zurich (the 106-equation computation).

**From memory (check before relying on them):**
- Golub & O'Leary (1989), "Some history of the conjugate gradient and Lanczos algorithms: 1948-1976," *SIAM Review* 31.
- Shewchuk (1994), "An Introduction to the Conjugate Gradient Method Without the Agonizing Pain."
