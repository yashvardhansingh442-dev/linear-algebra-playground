# Lee & Seung (1999): "Learning the Parts of Objects by Non-negative Matrix Factorization", Detailed Study Notes

> **Paper:** Daniel D. Lee and H. Sebastian Seung, "Learning the parts of objects by non-negative matrix factorization," *Nature*, Vol. 401, 21 October 1999, pp. 788-791 (a "Letter to Nature," 4 pages). Authors' affiliations: Bell Laboratories, Lucent Technologies, and MIT.
> **Source of these notes:** the PDF you uploaded. This is the **original paper**. The left column of PDF page 1 holds the end of a **different paper** (a sponge and silica study) that shares the journal page. I ignored it. The NMF paper starts in the right column of PDF page 1.
> **Level:** Needs matrices and basic probability ideas (Poisson noise, likelihood). Written in simple English.

---

## 0. The whole paper in 8 lines

1. **Question:** how could a brain or computer *learn* the **parts** of objects?
2. **Method:** factor a non-negative data matrix as **V ≈ WH** with **W ≥ 0 and H ≥ 0** (non-negative matrix factorization, NMF).
3. **Why parts appear:** non-negativity allows only **additive** combinations (no subtraction), so basis vectors must be pieces that add up to a whole.
4. **Comparison on 2,429 faces (19 × 19 pixels, r = 49):** **VQ** learns whole-face prototypes, **PCA** learns holistic "eigenfaces" with mixed signs, **NMF** learns localized features (mouths, noses, eyes).
5. **Algorithm (Fig. 2):** simple multiplicative update rules that **maximize a Poisson-style objective** F = Σ[V log(WH) − WH], converging to a **local maximum**.
6. **Second application (text):** 30,991 encyclopedia articles, 15,276 words, r = 200 give **semantic features** (topics). It even separates two meanings of the word "lead."
7. **Honest limits:** no claim that NMF learns parts from *any* data. Hard cases (extreme viewpoints, articulated objects) probably need hierarchical models.
8. **Brain link:** neurons' firing rates cannot be negative and synapses do not change sign, which may matter for parts-based perception.

---

## 1. Notation and key terms

| Term | Meaning |
|---|---|
| V (n × m) | data matrix, non-negative. Each **column** is one data item (a face with n pixels, or a document with n word counts) |
| W (n × r) | **basis images** (columns); for text, the **semantic features** |
| H (r × m) | **encodings** (columns); how much of each basis vector each item uses |
| r | rank (number of parts); chosen so that **(n + m)r < nm** (compression) |
| V ≈ WH | eq. (1): V_iμ ≈ (WH)_iμ = Σₐ W_ia H_aμ |
| **VQ** | vector quantization: each column of H is **unary** (one 1, other entries 0) |
| **PCA** | principal components analysis: columns of W **orthonormal**, rows of H **orthogonal**, entries of any sign |
| **NMF** | non-negative matrix factorization: W, H ≥ 0 |
| **ICA** | independent components analysis (a variant of PCA assuming independent hidden variables) |
| **sparse** | many entries are **exactly zero** |
| hidden / visible variables | H (hidden causes) and V (observed data) |
| F | objective function, eq. (2), maximized by NMF |
| **polysemy** | one word with several meanings (like "lead") |
| EM algorithm | expectation-maximization; used to prove monotonic convergence |

---

## 2. Page-by-page notes

### Page 788 (PDF page 1, right column): Abstract and the matrix framework

**Abstract in plain words**
- There is psychological and physiological evidence that the brain uses **parts-based representations**, and some computational theories of object recognition rely on them (refs 4, 5: Biederman, Ullman). But little was known about **how they could be learned**.
- The authors show an NMF algorithm that learns **parts of faces** and **semantic features of text**.
- PCA and VQ learn **holistic**, not parts-based, representations.
- What distinguishes NMF is the **non-negativity constraints**: they allow only **additive** combinations.
- If implemented as a neural network, parts-based representations emerge because **firing rates are never negative** and **synaptic strengths do not change sign**.

**The three methods in one framework**
- Data: an n × m matrix **V**; each column holds the n non-negative pixel values of one of m face images.
- All three methods build an approximate factorization **V ≈ WH**, with

  V_iμ ≈ (WH)_iμ = Σ_{a=1}^{r} W_ia H_aμ. (eq. 1)

- The r columns of **W** are **basis images**. Each column of **H** is an **encoding**, in one-to-one correspondence with a face. The dimensions are n × r and r × m.
- r is chosen so that **(n + m)r < nm**, so WH is a **compressed form** of V.

**The three methods differ only in constraints on W and H**
- **VQ:** each column of H is a **unary vector** (one element 1, the rest 0). Every face is approximated by a **single** basis image, so VQ must learn **prototype faces**.

### Page 789 (PDF page 2): PCA vs NMF, the objective, Figure 1

**PCA**
- Columns of W **orthonormal**, rows of H **orthogonal**.
- Relaxes the unary constraint: each face is a combination of **all** the basis images ("eigenfaces"), a **distributed** encoding.
- Eigenfaces have a statistical meaning (directions of largest variance), but many have **no visual meaning**, because the entries of W and H can have **any sign**, so faces are built from "complex cancellations between positive and negative numbers."

**NMF**
- **No negative entries** in W and H.
- Unlike VQ, many basis images can be **combined**. Unlike PCA, **only additive combinations** are possible ("no subtractions can occur"). This matches the intuitive notion of **combining parts to form a whole**.
- Both **basis images and encodings are sparse** (a large fraction of coefficients vanish):
  - the basis images are **non-global** and contain several versions of mouths, noses and other parts, **in different locations or forms**;
  - the variability of a whole face comes from combining these parts;
  - every part is used by at least one face, but **any given face does not use all parts**. This gives a **sparsely distributed** encoding, in contrast to VQ's unary encoding and PCA's fully distributed encoding.

**The algorithm and objective**
- NMF is implemented with the update rules of **Fig. 2**. Iterating them **converges to a local maximum** of

  **F = Σ_{i=1}^{n} Σ_{μ=1}^{m} [ V_iμ log(WH)_iμ − (WH)_iμ ]** (eq. 2)

  subject to the non-negativity constraints.
- **Derivation:** interpret NMF as a probabilistic model in which each pixel V_iμ is generated by adding **Poisson noise** to the product (WH)_iμ. F is then related to the **likelihood** of generating the images V from the basis W and encodings H.
- **The exact objective is less crucial than the non-negativity constraints.** A **squared-error** objective can be optimized with *different* update rules (refs 10, 11). They give similar results but need a **learning-rate parameter** adjusted by trial and error, which is slow for large V. So the Fig. 2 rules may be better for large databases.

**Figure 1 (details):** m = **2,429** facial images, each n = **19 × 19** pixels. Each method learned **r = 49** basis images (7 × 7 montages). Positive values are black pixels, negative values red. One face is shown as a linear superposition of basis images, with the 7 × 7 grid of coefficients next to each montage.

### Page 790 (PDF page 3): The network view, text application, comparison with ICA, Figures 2 and 3

**The generative network (Fig. 3)**
- Top layer: encoding variables h₁, ..., h_r (a column of H). Bottom layer: image pixels v₁, ..., v_n (a column of V).
- **W_ia** is the influence of h_a on pixel v_i. Because W_ia ≥ 0, the influence is restricted to **coactivation** of pixels.
- Intuition: **pixels of the same part are active together** when the part is present, so a parts-based representation should be learnable from **coactivations**. NMF learns by adjusting W to generate the appropriate coactivations.
- More generally, NMF models how **visible variables V are generated from hidden variables H**. Each hidden variable coactivates a subset of visible variables (a "part"). Activating several hidden variables **combines parts additively into a whole**.

**Figure 2: the update rules (as printed)**

- **W_ia ← W_ia Σ_μ [ V_iμ / (WH)_iμ ] H_aμ**
- **W_ia ← W_ia / Σ_j W_ja**  (normalize each column of W to sum to 1)
- **H_aμ ← H_aμ Σ_i W_ia [ V_iμ / (WH)_iμ ]**

Caption facts: start from non-negative initial W and H; the fit enters only through the **quotient V_iμ/(WH)_iμ**; **monotonic convergence** can be proved with techniques like those for the **EM algorithm** (refs 22, 23); the rules **preserve non-negativity**; the sum-to-one constraint removes the **degeneracy** W → WΛ, H → Λ⁻¹H (Λ a diagonal matrix), under which WH is unchanged.

**Text application (semantic analysis)**
- V_iμ = number of times word i appears in document μ.
- **VQ:** one hidden variable active per document, so each document gets **one topic** (automatic semantic indexing). Each column of W (a "semantic feature") is a list of word frequencies.
- **PCA:** allows several hidden variables, but gives hard-to-interpret features: **all** variables are used for every document and **negative values** are allowed.
- **NMF:** each document is associated with a **small subset** of many topics, which is the sparsely distributed representation that suits text.
- **Result (Fig. 4, on the next page):** r = 200 features. Related words are grouped together, and each article is an **additive combination** of several features. Example: the article "Constitution of the United States" activates the feature with "supreme," "court," ... and the one with "president," "congress," ...
- **Polysemy:** "lead" appears in two features, one with "metal," "copper," "steel" and one with "person," "rules," "law." So NMF uses context to **disambiguate two meanings** of "lead."

**Honest limits (stated by the authors)**
- Success on faces and text **does not imply** NMF learns parts from *any* database, for example **objects seen from very different viewpoints** or **highly articulated objects**. These probably need **hierarchical models** with several levels of hidden variables. Non-negativity may help such models, but "we do not claim that they are sufficient in themselves."
- NMF learns nothing about the **"syntactic" relationships** between parts.
- NMF assumes the hidden variables are non-negative but makes **no assumptions about their statistical dependencies**.

**Contrast with ICA**
- ICA assumes hidden variables are **statistically independent and non-Gaussian**.
- ICA applied to faces to make the **encodings** independent gives **holistic** basis images.
- The independence assumption is **ill-suited to parts**, because parts tend to **occur together**, which creates dependencies ICA cannot capture.

### Page 791 (PDF page 4): ICA continued, inference, neural interpretation, Methods, references, Figure 4

**ICA continued.** An alternative use of ICA (on the PCA basis images, ref 18) makes the **images** independent and gives a non-global basis, but all basis images are used in **cancelling combinations**, so the encodings are **not sparse**. In NMF both basis and encodings are naturally sparse (many entries **exactly zero**). **"Sparseness in both the basis and encodings is crucial for a parts-based representation."**

**Learning and inference together.** The algorithm of Fig. 2 **learns the basis** and **infers the hidden variables** at the same time. The generative model is **linear**, but inference is **nonlinear** because of the non-negativity constraints. The computation resembles **maximum likelihood reconstruction in emission tomography** (Shepp and Vardi, 1982) and **deconvolution of blurred astronomical images** (Richardson, 1972; Lucy, 1974).

**Neural interpretation (a proposal, not a proof)**
- The generative model uses **excitatory** connections. A network to *infer* hidden from visible variables needs added **inhibitory feedback** connections, and learning would be plasticity of synapses.
- Consequence of non-negativity: synapses are **either excitatory or inhibitory but do not change sign**, and firing rates **cannot be negative**.
- The authors propose that these **one-sided constraints** may be important for developing **sparsely distributed, parts-based** perception.

**Methods (details worth knowing)**
- **Faces:** frontal views, **hand-aligned** in a 19 × 19 grid. Greyscale intensities were scaled so that the **pixel mean and standard deviation were both 0.25**, then **clipped to [0, 1]**.
- **NMF:** random initial W and H. **Mostly converged in under 50 iterations**; the results shown are after **500 iterations**, which took **a few hours on a Pentium II**.
- **PCA:** by diagonalizing **VVᵀ**; the **49 eigenvectors** with the largest eigenvalues are shown.
- **VQ:** by the **k-means** algorithm from random initial conditions.
- **Text:** vocabulary = the **15,276 most frequent words** in Grolier encyclopedia articles after removing the **430 most common words** ("the," "and," ...). V is **extremely sparse**, which speeds up the algorithm. Results after **50 iterations** from random start.

**Figure 4 (details):** m = **30,991** articles, n = **15,276** words, V is 15,276 × 30,991; r = **200** features. For "Constitution of the United States," the top word counts are: president (148), congress (124), power (120), united (104), constitution (81), amendment (71), government (57), law (49). The word-count vector is approximated by a superposition that gives high weight to the upper two features (court/government/... and president/served/...) and none to the lower two (flowers/leaves/... and disease/behaviour/...).

**References and acknowledgments.** 23 references, including Turk & Pentland (1991, eigenfaces), Salton & McGill (1983), Landauer & Dumais (1997, latent semantic analysis), Dempster, Laird & Rubin (1977, EM), Paatero (1997), and Lee & Seung (1997, "Unsupervised learning by convex and conic coding"). The face database came from C. Papageorgiou and T. Poggio, the encyclopedia corpus from R. Sproat, and the authors thank L. Saul for "convincing us of the advantages of EM-type algorithms."

---

## 3. Worked checks (verify by hand)

**Check 1: the compression condition (n + m)r < nm.**
- Faces: n = 19 × 19 = 361, m = 2,429, r = 49. (n + m)r = 2,790 × 49 = **136,710**, and nm = **876,869**. So WH stores about **6.4 times fewer numbers** than V. ✓
- Text: n = 15,276, m = 30,991, r = 200. (n + m)r = 46,267 × 200 = **9,253,400**, and nm ≈ **473.4 million**, about **51 times** fewer. ✓

**Check 2: exact factorizations are fixed points of the Fig. 2 rules.**
If V = WH exactly, then V_iμ/(WH)_iμ = 1 everywhere, and W's columns sum to 1.
- H update: H_aμ ← H_aμ · Σ_i W_ia · 1 = H_aμ · (column sum of W) = **H_aμ**. ✓ (unchanged)
- W update: W_ia ← W_ia Σ_μ H_aμ, and after normalization W_ia / Σ_j W_ja is **again W_ia** (the common factor Σ_μ H_aμ cancels). ✓ (unchanged)

**Check 3: a full tiny run (rank-1 case, r = 1).**
Let V = [[2, 4], [1, 2]] (rank 1: the true factors are W = (2/3, 1/3)ᵀ with column sum 1, and H = (3, 6)). Start from W = (0.5, 0.5)ᵀ, H = (1, 1).
- WH = [[0.5, 0.5], [0.5, 0.5]], so V/(WH) = [[4, 8], [2, 4]].
- **W update:** row 1: 0.5 × (4·1 + 8·1) = 6; row 2: 0.5 × (2 + 4) = 3, so W = (6, 3). **Normalize** (sum 9): W = **(2/3, 1/3)** ✓ (the true W).
- **H update** with the new W = (2/3, 1/3), H = (1, 1): WH = [[2/3, 2/3], [1/3, 1/3]], V/(WH) = [[3, 6], [3, 6]].
  H₁ = 1 × (2/3·3 + 1/3·3) = 3; H₂ = 1 × (2/3·6 + 1/3·6) = 6, so H = **(3, 6)** ✓.
- Now WH = V exactly, so we have reached the exact factorization (and, by Check 2, we stay there).

**Check 4: the objective F increased (maximization, eq. 2).**
- At the start (WH = 0.5 everywhere): F = Σ V log 0.5 − Σ WH = 9 × (−0.693) − 2 = **−8.24**.
- At the end (WH = V): F = Σ V log V − Σ V = 2 ln 2 + 4 ln 4 + 1·ln 1 + 2 ln 2 − 9 = 1.386 + 5.545 + 0 + 1.386 − 9 = **−0.68**.
- F rose from −8.24 to −0.68 ✓. (It is the largest possible here, since WH = V.)

**Check 5: F is a Poisson log-likelihood up to a constant.** For a Poisson variable with mean λ, log P(V = v) = v log λ − λ − log v!. Summing over all pixels with λ = (WH)_iμ gives F minus a term (Σ log V_iμ!) that does not depend on W and H. So maximizing F = maximizing the likelihood ✓ (this is the statement on page 789).

---

## 4. Corrections to my earlier file on paper 14

My earlier file `14_lee_seung_1999_nmf.md` was written from memory. Compared with the real paper:
1. **Objective and updates:** I presented the **squared-error** objective ‖V − WH‖²_F and its multiplicative updates (H ← H ∘ WᵀV ⊘ WᵀWH, and so on) as the main algorithm. The **1999 paper's algorithm is different:** it **maximizes the Poisson-style objective F** (eq. 2), with the ratio-based updates of Fig. 2 (the quotient V/(WH)). The paper only mentions that a squared-error objective can be optimized with other update rules (refs 10, 11) that need a learning rate. The squared-error multiplicative updates are, as far as I remember, from the 2000 NIPS paper, which I could not check here.
2. **Maximization vs. minimization:** the paper's F is **maximized** (local maximum), not minimized.
3. **Column normalization:** the Fig. 2 rules also **normalize the columns of W to sum to 1**, to remove the scaling degeneracy W → WΛ, H → Λ⁻¹H. My earlier file did not mention this.
4. **Real numbers:** faces: 2,429 images, 19 × 19 pixels, r = 49. Text: 30,991 articles, 15,276 words, r = 200. My earlier text example was generic.
5. **Things I wrote that are not in this paper:** Hoyer's sparsity constraints, NNDSVD initialization, separability results (Arora et al.), and the sentence "the parts-based claim does not always hold." These came from later work or my own memory. (The authors themselves already state the limits on page 790, as noted above.)
6. **Details I had missed:** the comparison with **ICA**, the link to **emission tomography** and astronomical deconvolution, the **neural interpretation**, and the **Methods** details (500 iterations, a few hours on a Pentium II, k-means for VQ, pixel scaling to mean and SD 0.25).
7. **The word "lead":** the paper's polysemy example, which makes a good intuitive illustration, was not in my file.

---

## 5. Modern remarks (not in the paper; check before citing)
- The squared-error version with multiplicative updates, and many variants (alternating non-negative least squares, projected gradient, sparse NMF), came after this paper. In scikit-learn the `NMF` class supports different objectives. I am writing this from memory.
- NMF has no unique solution in general and depends on initialization. The paper itself mentions only convergence to a **local** maximum.
- The "parts-based" claim has been debated since. Whether NMF gives parts depends on the data and extra constraints such as sparsity.

---

## 6. Key formulas

| What | Formula |
|---|---|
| Factorization | V ≈ WH, V_iμ ≈ Σₐ W_ia H_aμ |
| Sizes | V: n × m, W: n × r, H: r × m, with (n + m)r < nm |
| VQ constraint | each column of H is unary |
| PCA constraint | columns of W orthonormal, rows of H orthogonal |
| NMF constraint | W ≥ 0, H ≥ 0 |
| Objective (maximize) | F = Σ_{i,μ} [V_iμ log(WH)_iμ − (WH)_iμ] |
| W update | W_ia ← W_ia Σ_μ [V_iμ/(WH)_iμ] H_aμ, then W_ia ← W_ia / Σ_j W_ja |
| H update | H_aμ ← H_aμ Σ_i W_ia [V_iμ/(WH)_iμ] |
| Degeneracy | WH unchanged under W → WΛ, H → Λ⁻¹H |
| Noise model | V_iμ = Poisson noise added to (WH)_iμ |

---

## 7. Self-check questions

1. What is the difference between VQ, PCA and NMF in terms of constraints on W and H?
2. Why do negative entries make PCA's eigenfaces hard to interpret?
3. Why does non-negativity force a parts-based representation? What does "additive only" mean?
4. What does "sparse" mean here, and why do the authors say sparseness in *both* basis and encodings is crucial?
5. Verify the compression condition for the face data.
6. Show that if V = WH and the columns of W sum to 1, the Fig. 2 rules do not change W and H.
7. Why do the update rules keep W and H non-negative?
8. Why does W need to be normalized (what degeneracy does it remove)?
9. Derive F from a Poisson model for the pixels (Check 5).
10. Why are the Fig. 2 rules attractive for big data, compared with the squared-error version in the paper?
11. How does NMF separate the two meanings of "lead"?
12. Why does ICA fail to learn parts, according to the authors?
13. List two limits of NMF that the authors state themselves.
14. What does the paper propose about neurons, and what is the evidence given?

---

## 8. Suggested next reading
**From the paper's own reference list (verified from the document):**
- **Turk & Pentland (1991)**, "Eigenfaces for recognition," *J. Cogn. Neurosci.* 3, 71-86.
- **Landauer & Dumais (1997)**, latent semantic analysis, *Psychol. Rev.* 104, 211-240.
- **Dempster, Laird & Rubin (1977)**, the EM algorithm, *J. Royal Stat. Soc.* 39, 1-38.
- **Paatero (1997)**, "Least squares formulation of robust non-negative factor analysis," *Chemometr. Intell. Lab.* 37, 23-35.
- **Lee & Seung (1997)**, "Unsupervised learning by convex and conic coding," *Adv. Neural Info. Proc. Syst.* 9, 515-521.
- **Olshausen & Field (1996)**, sparse coding, *Nature* 381, 607-609.

**From memory (check before relying on them):**
- **Lee & Seung (2000)**, "Algorithms for non-negative matrix factorization," NIPS 13, which gives the convergence proofs for the multiplicative rules.