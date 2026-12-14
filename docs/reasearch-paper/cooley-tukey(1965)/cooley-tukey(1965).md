# Cooley & Tukey: "An Algorithm for the Machine Calculation of Complex Fourier Series", Detailed Study Notes

> **Paper:** James W. Cooley and John W. Tukey, "An Algorithm for the Machine Calculation of Complex Fourier Series," pp. 297-301 (5 pages). Received August 17, 1964. Affiliations on the last page: IBM Watson Research Center, Bell Telephone Laboratories, Princeton University.
> **Source of these notes:** the PDF you uploaded. This is the **original paper** (an image scan, but readable). The scan has no title page, so the journal name, volume and year are not printed in it. Page numbers 297-301 match my earlier citation, but check journal, volume and year (I believe *Mathematics of Computation*, 1965) on the publisher's site.
> **Level:** Needs complex numbers and roots of unity. Written in simple English.

---

## 0. The whole paper in 8 lines

1. **Goal:** compute the complex Fourier series **X(j) = Σₖ A(k) Wʲᵏ**, for j = 0, ..., N−1, where W = e^(2πi/N).
2. **Direct method:** N² "operations" (one complex multiplication plus one complex addition each).
3. **Key idea:** if **N = r₁·r₂**, write the indices as j = j₁r₁ + j₀ and k = k₁r₂ + k₀. Then the sum splits into **two smaller steps**, costing **N(r₁ + r₂)** instead of N².
4. Repeat: if **N = r₁r₂···rₘ**, the cost is **N(r₁ + r₂ + ··· + rₘ)**.
5. Best factors are small (formally r = 3 is best, but **r = 2 or 4** is best for binary computers). With N = rᵐ the cost is **T = rN log_r N**.
6. For **r = 2** the indices become **binary digits**, and each step touches only **pairs of storage locations**, so the whole computation happens **in place** (no extra storage).
7. **Price of in-place:** the output comes out in **bit-reversed order**. If you need two Fourier sums (like solving a difference equation), the bit reversal can be avoided.
8. **Test:** an IBM 7094 program for 3D Fourier sums with up to 2¹³ points takes about 0.02 to 0.13 minutes.

---

## 1. Notation dictionary

| Paper | Meaning |
|---|---|
| N | number of data points (and coefficients) |
| A(k), k = 0..N−1 | given complex Fourier **coefficients** (input) |
| X(j) | the Fourier **sums** (output) |
| **W = e^(2πi/N)** | principal N-th root of unity (note the **plus** sign in the exponent) |
| "operation" | one complex multiplication followed by one complex addition |
| r₁, r₂, ..., rₘ | factors of N (N = r₁r₂···rₘ) |
| j₀, j₁ (and k₀, k₁) | "digits" of the indices j and k |
| A₁, A₂, ..., Aₘ | the intermediate arrays after step 1, 2, ..., m |
| T | total number of operations |
| m | number of steps (m = log_r N when all factors equal r) |
| bits j_ν, k_ν | binary digits (0 or 1) of the indices when r = 2 |
| "bit-inverted order" | output stored at the index obtained by reversing the bits |

**Note on conventions.** The paper uses W = e^(**+**2πi/N). Many textbooks and software packages use the opposite sign, e^(−2πi/N), for the forward transform. This changes only the sign of i in the formulas. My earlier file `11_cooley_tukey_1965_fft.md` used e^(−2πi/N).

---

## 2. Page-by-page notes

### Page 297 (PDF page 1): Introduction and the two-factor idea

**Historical context given by the authors**
- An efficient method for the interactions in a **2ᵐ factorial experiment** was introduced by **Yates**.
- The generalization to **3ᵐ** was given by **Box et al.** [1].
- **Good [2]** generalized these methods and gave elegant algorithms. One class of applications is the calculation of Fourier series.
- In full generality, Good's methods apply to problems where you must **multiply an N-vector by an N × N matrix that can be factored into m sparse matrices, where m is proportional to log N**. This gives a cost proportional to **N log N rather than N²**.
- This paper applies the idea to **complex Fourier series**, derives it "in a rather different form," discusses the **choice of N**, and shows how a **binary computer with N = 2ᵐ** gives special advantages, with the whole calculation done **within the N storage locations** of the input array.

**The problem (eqs. 1 and 2)**

X(j) = Σ_{k=0}^{N−1} A(k) · Wʲᵏ, j = 0, 1, ..., N−1, with W = e^(2πi/N).

A straightforward calculation needs **N² operations**. The new algorithm needs **less than 2N log₂N operations** and **no more storage than the given array A**.

**The factoring trick (eqs. 3 and 4).** Suppose N = r₁·r₂. Write

- **j = j₁r₁ + j₀**, with j₀ = 0..r₁−1 and j₁ = 0..r₂−1,
- **k = k₁r₂ + k₀**, with k₀ = 0..r₂−1 and k₁ = 0..r₁−1.

Then

X(j₁, j₀) = Σ_{k₀} Σ_{k₁} A(k₁, k₀) · W^(j k₁ r₂) · W^(j k₀). (4)

(This is like writing a number in a mixed base: the index is split into a "high part" and a "low part.")

### Page 298 (PDF page 2): The two-step algorithm and the operation count

**Why the sum separates**
- Since j = j₁r₁ + j₀ and r₁r₂ = N, we have W^(j₁r₁·k₁r₂) = W^(j₁k₁N) = 1. Therefore

  **W^(j k₁ r₂) = W^(j₀ k₁ r₂)**. (5)

- So the **inner sum over k₁ depends only on j₀ and k₀**, and defines a new array:

  **A₁(j₀, k₀) = Σ_{k₁} A(k₁, k₀) · W^(j₀ k₁ r₂)**. (6)

- The result is then

  **X(j₁, j₀) = Σ_{k₀} A₁(j₀, k₀) · W^((j₁r₁ + j₀) k₀)**. (7)

**Operation counts**
- A₁ has N elements, each needing r₁ operations: **N·r₁**.
- Computing X from A₁: **N·r₂**.
- Two-step total: **T = N(r₁ + r₂)**. (8)
- Applying the trick again and again (starting with eq. 6) gives an **m-step algorithm**:

  **T = N(r₁ + r₂ + ··· + rₘ)**, with **N = r₁r₂···rₘ**. (9), (10)

**Choosing the factors**
- If rⱼ = sⱼtⱼ with sⱼ, tⱼ > 1, then **sⱼ + tⱼ < rⱼ unless sⱼ = tⱼ = 2**, where sⱼ + tⱼ = rⱼ.
- So **use as many (small) factors as possible**. Factors of 2 can be combined in pairs without loss.
- **If N is highly composite, the gains are very large.**
- If all rⱼ = r: **m = log_r N** (11) and **T(r) = rN log_r N** (12).
- For N = rᵐ sⁿ tᵖ ···: T/N = m·r + n·s + p·t + ··· and log₂N = m·log₂r + n·log₂s + p·log₂t + ···. So **T/(N log₂N) is a weighted mean of r/log₂r, s/log₂s, t/log₂t, ...** (13)

### Page 299 (PDF page 3): Which radix is best, and the binary form

**The table of r / log₂ r (as printed)**

| r | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| r / log₂ r (paper) | 2.00 | 1.88 | 2.00 | 2.15 | 2.31 | 2.49 | 2.67 | 2.82 | 3.01 |
| my recomputation | 2.00 | 1.89 | 2.00 | 2.15 | 2.32 | 2.49 | 2.67 | 2.84 | 3.01 |

> ⚠️ **Small discrepancies:** the printed values for r = 3 (1.88) and r = 9 (2.82) differ slightly from my recomputation (3/log₂3 = 1.893 and 9/log₂9 = 2.839). This may be rounding in the original or a scan issue. The conclusions below are not affected.

**Conclusions the authors draw**
- **r = 3 is formally most efficient**, but the gain is only **about 6%** over r = 2 or 4 (2.00/1.88 ≈ 1.06), and r = 2 or 4 have **other advantages**.
- If necessary, using rⱼ **up to 10** increases the number of computations by **no more than 50%** (3.01/2.00 ≈ 1.5). So one can find "highly composite" values of N **within a few percent of any large number**.
- **Whenever possible use N = rᵐ with r = 2 or 4.** They offer important advantages for **binary computers**, in both **addressing** and **multiplication economy**.

**The binary algorithm (r = 2), eqs. (14) to (19)**
- Write the indices in binary:
  - j = j_{m−1}·2^{m−1} + ··· + j₁·2 + j₀,
  - k = k_{m−1}·2^{m−1} + ··· + k₁·2 + k₀,

  where each j_ν, k_ν is 0 or 1 (the bits). **All arrays are now functions of the bits of their indices.**
- Then (15): X(j_{m−1}, ..., j₀) = Σ_{k₀} Σ_{k₁} ··· Σ_{k_{m−1}} A(k_{m−1}, ..., k₀) · W^(j k_{m−1} 2^{m−1} + ··· + j k₀).
- Because W^(j k_{m−1} 2^{m−1}) = W^(j₀ k_{m−1} 2^{m−1}) (16), the **innermost sum over k_{m−1}** depends only on j₀ and the other k's:

  **A₁(j₀, k_{m−2}, ..., k₀) = Σ_{k_{m−1}} A(k_{m−1}, ...) · W^(j₀ k_{m−1} 2^{m−1})**. (17)
- Proceed to the next-innermost sum (over k_{m−2}), and so on, using

  **W^(j · k_{m−l} · 2^(m−l)) = W^((j_{l−1}2^{l−1} + ··· + j₀) · k_{m−l} · 2^(m−l))**. (18)
- This gives successive arrays, for l = 1, 2, ..., m (19):

  A_l(j₀, ..., j_{l−1}, k_{m−l−1}, ..., k₀) = Σ_{k_{m−l}} A_{l−1}(j₀, ..., j_{l−2}, k_{m−l}, ..., k₀) · W^((j_{l−1}2^{l−1} + ··· + j₀)·k_{m−l}·2^(m−l)).

*Reading it in plain words:* at step l one "k bit" is replaced by a "j bit." After m steps, all k bits have become j bits.

### Page 300 (PDF page 4): In-place computation, bit reversal and an application

**The butterfly (eq. 20).** Since k_{m−l} takes only the values 0 and 1, the sum has two terms:

A_l(..., j_{l−1}, ...) = A_{l−1}(..., **0**, ...) + (−1)^(j_{l−1}) · i^(j_{l−2}) · A_{l−1}(..., **1**, ...) · W^((j_{l−3}2^{l−3} + ··· + j₀)·2^(m−l)), for j_{l−1} = 0, 1.

- The factors (−1) and i come from W^(N/2) = −1 and W^(N/4) = i.
- Each step is a series of **independent two-term combinations**.

**In-place storage (eq. 21).** According to the indexing convention, the new value is stored at index

j₀·2^{m−1} + ··· + j_{l−1}·2^(m−l) + k_{m−l−1}·2^(m−l−1) + ··· + k₀.

- Only **two storage locations**, the ones whose indices have 0 and 1 in the 2^(m−l) bit position, are involved in each computation. So the two new values **overwrite the two old values**, and no extra memory is needed.
- **Parallel computation** is possible, since (20) can be done **for all values of j₀, ..., j_{l−2}, k₀, ..., k_{m−l−1} simultaneously.**
- Combining A_l and A_{l−2} gives what is equivalent to **r = 4**. The footnote says a **multiple-processing circuit** using this algorithm was designed by **R. E. Miller and S. Winograd** (IBM Watson Research Center), and r = 4 was found to be most practical there.

**Output order: bit reversal (eq. 22)**

X(j_{m−1}, ..., j₀) = A_m(j₀, ..., j_{m−1}).

The last array holds the Fourier sums **in such an order that the index of an X must have its binary bits reversed** to give its index in A_m.

**Avoiding bit reversal (eqs. 23 to 25).** When Fourier sums are needed **twice**, programs can avoid the reversal. Example: solving the difference equation

a·X(j+1) + b·X(j) + c·X(j−1) = F(j). (23)

1. First compute the Fourier amplitudes of F: **B(k) = (1/N) Σⱼ F(j)·W^(−jk)**. (24)
2. The amplitudes of the solution are **A(k) = B(k) / (a·Wᵏ + b + c·W^(−k))**. (25)
3. Both B(k) and A(k) are in bit-inverted order, but "with an obvious modification of (20), A(k) can be used to yield the solution with correct indexing."

**The test program begins.** A computer program for the **IBM 7094** computes **three-dimensional Fourier sums** by this method. Timings for 2ᵃ × 2ᵇ × 2ᶜ arrays follow on the next page.

### Page 301 (PDF page 5): Timings and references

| a | b | c | No. of points | Time (minutes) |
|---|---|---|---|---|
| 4 | 4 | 3 | 2¹¹ | 0.02 |
| 11 | 0 | 0 | 2¹¹ | 0.02 |
| 4 | 4 | 4 | 2¹² | 0.04 |
| 12 | 0 | 0 | 2¹² | 0.07 |
| 5 | 4 | 4 | 2¹³ | 0.10 |
| 5 | 5 | 3 | 2¹³ | 0.12 |
| 13 | 0 | 0 | 2¹³ | 0.13 |

(The number of points is 2^(a+b+c); I checked that all seven rows match.) The longest run, 8192 points, took 0.13 minutes, which is about **8 seconds**. The paper does not comment on why the one-dimensional shapes (a, 0, 0) take longer than the balanced 3D shapes.

**References**
1. G. E. P. Box, L. R. Connor, W. R. Cousins, O. L. Davies (Ed.), F. R. Hirnsworth & G. P. Silitto, *The Design and Analysis of Industrial Experiments*, Oliver & Boyd, Edinburgh, 1954. (Names as read from the scan; check spelling.)
2. I. J. Good, "The interaction algorithm and practical Fourier series," *J. Roy. Statist. Soc. Ser. B*, v. 20, 1958, pp. 361-372; Addendum, v. 22, 1960, pp. 372-375.

**Acknowledgment (page 297):** research in part at Princeton under the sponsorship of the Army Research Office (Durham). The authors thank **Richard Garwin** "for his essential role in communication and encouragement."

---

## 3. Worked checks (verify every number)

**Check 1: the two-factor algorithm for N = 4 = 2 × 2 (r₁ = r₂ = 2, W = i).**
Take A = (1, 2, 3, 4), with k = 2k₁ + k₀.

*Direct method:* X(j) = Σ A(k)·iʲᵏ gives
X(0) = 10, X(1) = 1 + 2i − 3 − 4i = **−2 − 2i**, X(2) = 1 − 2 + 3 − 4 = **−2**, X(3) = **−2 + 2i**.

*Paper's method, eq. (6):* A₁(j₀, k₀) = A(k₀) + (−1)^(j₀)·A(2 + k₀) (because W^(j₀k₁r₂) = i^(2j₀k₁) = (−1)^(j₀k₁)):
- A₁(0,0) = 1 + 3 = 4, A₁(0,1) = 2 + 4 = 6,
- A₁(1,0) = 1 − 3 = −2, A₁(1,1) = 2 − 4 = −2.

*Eq. (7):* X(j) = A₁(j₀, 0) + A₁(j₀, 1)·iʲ, with j = 2j₁ + j₀:
- j = 0: 4 + 6 = **10** ✓
- j = 1: −2 + (−2)·i = **−2 − 2i** ✓
- j = 2: 4 + 6·i² = **−2** ✓
- j = 3: −2 + (−2)·i³ = −2 + 2i = **−2 + 2i** ✓

**Check 2: the in-place binary version for N = 4 (m = 2), including bit reversal.**
- After step l = 1, stored at index j₀·2 + k₀: **[4, 6, −2, −2]** (the same numbers as A₁ above).
- Step l = 2, eq. (20): A₂(j₀, j₁) = A₁(j₀, 0) + (−1)^(j₁)·i^(j₀)·A₁(j₀, 1):
  - A₂(0,0) = 4 + 6 = 10, A₂(0,1) = 4 − 6 = −2,
  - A₂(1,0) = −2 + i(−2) = −2 − 2i, A₂(1,1) = −2 − i(−2) = −2 + 2i.
- Stored at index j₀·2 + j₁: **[10, −2, −2 − 2i, −2 + 2i]**.
- Compare with the true outputs X(0), X(1), X(2), X(3) = 10, −2 − 2i, −2, −2 + 2i. The storage holds **X(0), X(2), X(1), X(3)**. This is exactly the **bit-reversed order**: index 01 holds X(10) = X(2), and index 10 holds X(01) = X(1). ✓ (eq. 22).
- Note that the factor **i^(j₀)** appears with a **plus** sign in the exponent, consistent with W = e^(+2πi/N), so W^(N/4) = +i.

**Check 3: the difference equation formula (25).** If X(j) = Σ A(k)Wʲᵏ and F(j) = Σ B(k)Wʲᵏ (the inverse of (24)), then aX(j+1) + bX(j) + cX(j−1) = Σ A(k)(aWᵏ + b + cW^(−k))Wʲᵏ. Matching with F(j) gives **A(k)(aWᵏ + b + cW^(−k)) = B(k)** ✓.

**Check 4: operation counts using the paper's formula T = rN log_r N (r = 2 gives 2N log₂N).**

| N | direct N² | FFT 2N log₂N | ratio |
|---|---|---|---|
| 8 | 64 | 48 | 1.3 |
| 64 | 4,096 | 768 | 5.3 |
| 1,024 | 1,048,576 | 20,480 | 51 |
| 8,192 | 67,108,864 | 212,992 | **315** |

For N = 4 the two methods tie (N² = 16 and N(r₁ + r₂) = 16): this is the case sⱼ + tⱼ = rⱼ with s = t = 2 mentioned on page 298.

**Check 5: why "less than 2N log₂N" while formula (12) gives exactly 2N log₂N for r = 2?** (My interpretation, not stated in the paper.) Formula (12) counts every r-term sum as r full operations. Some of those multiplications are by 1 or −1 (for example W⁰) and can be skipped, so the real count is smaller.

---

## 4. Corrections to my earlier file on paper 11

My earlier file `11_cooley_tukey_1965_fft.md` was written from memory. Compared with the real paper:
1. **Sign convention:** the paper uses W = e^(+2πi/N); my earlier file used e^(−2πi/N). Either is fine, but the formulas differ by the sign of i.
2. **How the paper derives it:** the paper does **not** introduce the even/odd split of samples. It splits the **indices** as j = j₁r₁ + j₀, k = k₁r₂ + k₀ (a mixed-radix argument), then specializes to bits for r = 2. In that binary form the first step pairs elements **N/2 apart** (the top bit of k), not even and odd samples. (From my own analysis, this matches what is usually called the "decimation in frequency" form, but I am not certain about the naming, so check a textbook.)
3. **Arbitrary N:** my earlier file said the simplest form needs N to be a power of 2 and listed mixed-radix as a later generalization. In fact the paper already handles **any composite N** (eq. 9), shows r = 3 is formally best, and says radices up to 10 cost at most about 50% more.
4. **Counting convention:** the paper counts an "operation" as one complex multiplication plus one complex addition, with **T = 2N log₂N** for r = 2. My earlier example (N = 10⁶: "about 2 × 10⁷ operations, speedup 50,000") used N log₂N instead. With the paper's count the figures are about 4 × 10⁷ operations and a speedup of about **25,000**.
5. **Gauss and history:** my earlier note about Gauss around 1805 is **not in this paper**. The paper credits **Yates, Box et al. and Good**. The "factoring into sparse matrices" idea is attributed to Good's methods.
6. **Missing points in the earlier file:** the paper's **in-place storage**, the **bit-reversed output**, the trick to **avoid bit reversal** (difference equation example), the **r = 4** remark, and the **IBM 7094 timings** are all new compared with my earlier file.
7. **Citation:** I cannot confirm the journal, volume and year from this scan (no title page). Pages 297-301 match.

---

## 5. Modern remarks (not in the paper; check before citing)
- Today's FFT libraries use many variants (split-radix, mixed-radix, and special methods for prime N). The simple count is about (N/2)·log₂N complex multiplications and N·log₂N complex additions.
- The "N × N matrix factored into m sparse matrices" statement on page 297 is the matrix view of the FFT. The same factorization appears in Strang's treatment of the Fourier matrix (my connection, not the paper's).
- Gauss's earlier use of the same idea is usually cited in the history of the FFT (from memory; for example, Heideman, Johnson and Burrus).

---

## 6. Key formulas

| What | Formula |
|---|---|
| Fourier sum | X(j) = Σₖ A(k)Wʲᵏ, W = e^(2πi/N) |
| Index splitting | j = j₁r₁ + j₀, k = k₁r₂ + k₀, N = r₁r₂ |
| Key identity | W^(j k₁ r₂) = W^(j₀ k₁ r₂) |
| First array | A₁(j₀, k₀) = Σ_{k₁} A(k₁, k₀)W^(j₀k₁r₂) |
| Second step | X(j₁, j₀) = Σ_{k₀} A₁(j₀, k₀)W^((j₁r₁ + j₀)k₀) |
| Cost (two factors) | T = N(r₁ + r₂) |
| Cost (m factors) | T = N(r₁ + ··· + rₘ), N = r₁···rₘ |
| Equal factors | T = rN log_r N |
| Binary butterfly | A_l = A_{l−1}(…0…) + (−1)^(j_{l−1}) i^(j_{l−2}) A_{l−1}(…1…) · W^(…) |
| Output order | X(j_{m−1}, …, j₀) = A_m(j₀, …, j_{m−1}) (bit-reversed) |
| Difference equation | A(k) = B(k) / (aWᵏ + b + cW^(−k)) |

---

## 7. Self-check questions

1. Why does W^(j₁r₁·k₁r₂) = 1? (Use N = r₁r₂.)
2. Why does the inner sum in (6) depend only on j₀ and k₀?
3. Compute N(r₁ + r₂) for N = 12 = 3 × 4, and compare it with 12².
4. Why is sⱼ + tⱼ < rⱼ unless sⱼ = tⱼ = 2? Try rⱼ = 6, 8, 9.
5. Why is r = 3 formally best, and why do the authors still prefer r = 2 or 4?
6. For N = 2ᵐ, why do only two storage locations take part in each butterfly, and why does that give in-place computation?
7. Where do the factors (−1)^(j_{l−1}) and i^(j_{l−2}) in eq. (20) come from?
8. Do the N = 4 example by hand and check that the output is stored in bit-reversed order.
9. Why can the bit reversal be avoided when you evaluate two Fourier sums (as in the difference equation)?
10. Derive (25) from (23) and (24).
11. Estimate the speedup N²/(2N log₂N) for N = 2¹³, and compare it with the 8-second timing.
12. What does "multiplying by a matrix factored into m sparse matrices, with m proportional to log N" mean, and why does it give N log N?

---

## 8. Suggested next reading
**From the paper's own reference list (verified from the document):**
- **I. J. Good (1958)**, "The interaction algorithm and practical Fourier series," *J. Roy. Statist. Soc. B* 20, 361-372 (and the 1960 addendum).
- **Box et al. (1954)**, *The Design and Analysis of Industrial Experiments* (Yates's 2ᵐ and the 3ᵐ designs).

**From memory (check before relying on them):**
- Heideman, Johnson & Burrus, "Gauss and the history of the fast Fourier transform."
- Strang, the FFT section of *Introduction to Linear Algebra*; Van Loan, *Computational Frameworks for the Fast Fourier Transform*.