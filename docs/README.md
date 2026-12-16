# Study Resources & References (`docs/`)

> **Educational Use Notice:** The books and research papers in this folder are collected **strictly for personal educational study and academic reference**. They are **not** covered by the repository's root MIT License—see [`docs/LICENSE`](LICENSE) for full copyright and usage terms.

---

## What's in `docs/`

### 1. Textbooks (`docs/books/`)

| Resource | Author | File | Used For |
|----------|--------|------|----------|
| *Linear Algebra and Its Applications* | Gilbert Strang | [PDF](<books/Gilbert_Strang_Linear_Algebra_and_Its_Applicatio_230928_225121.pdf>) | Core curriculum (MIT 18.06): elimination, inverses, determinants, eigenvalues |
| *Linear Algebra Done Right* | Sheldon Axler | [PDF](<books/linear algebra sheldon.pdf>) | Theoretical foundations: vector spaces, linear maps, eigenstructure |

### 2. Research Papers & Reading Notes (`docs/reasearch-paper/`)

Foundational papers in numerical linear algebra, matrix factorization, and spectral methods, paired with Markdown study notes:

| Topic / Paper | Authors | Paper (PDF) | Notes (Markdown) |
|---------------|---------|-------------|------------------|
| Fast Fourier Transform (1965) | Cooley & Tukey | [PDF](<reasearch-paper/cooley-tukey(1965)/cooley-tukey.pdf>) | [Notes](<reasearch-paper/cooley-tukey(1965)/cooley-tukey(1965).md>) |
| Low-Rank Matrix Approximation / SVD (1936) | Eckart & Young | [PDF](<reasearch-paper/eckart-young(1936)/eckart&young.1936.pdf>) | [Notes](<reasearch-paper/eckart-young(1936)/Eckart-&-Young-(1936).md>) |
| Conjugate Gradient Method (1952) | Hestenes & Stiefel | [PDF](<reasearch-paper/Hestenes-stiefel(1952)/hestenes-stiefel.pdf>) | [Notes](<reasearch-paper/Hestenes-stiefel(1952)/Hestenes-stiefel (1952).md>) |
| Unitary Triangularization / Reflections (1958) | Householder | [PDF](<reasearch-paper/householder(1958)/householder(1958).pdf>) | [Notes](<reasearch-paper/householder(1958)/householder(1958).md>) |
| Non-negative Matrix Factorization (1999) | Lee & Seung | [PDF](<reasearch-paper/lee-seung(1999)/LeeSeung1999.pdf>) | [Notes](<reasearch-paper/lee-seung(1999)/lee-seung(1999).md>) |
| Francis's QR Eigenvalue Algorithm (2011) | David S. Watkins | [PDF](<reasearch-paper/Watkins(2011)-francis's-algo/Francis.pdf>) | [Notes](<reasearch-paper/Watkins(2011)-francis's-algo/Watkins(2011)-francis's-algo.md>) |
| Singular Value Decomposition (2024) | Gander & Joss | [PDF](<reasearch-paper/SVd/SVDnew.pdf>) | [Notes](<reasearch-paper/SVd/Gander-&-joss-SVD(2024).md>) |
| PageRank Citation Ranking | Page, Brin, Motwani, Winograd | [PDF](<reasearch-paper/Page,Brin,Motwani,Winograd- The PageRank Citation Ranking_ Bringing Order to the Web.pdf>) | — |
| Numerical Error Analysis | J. H. Wilkinson | [PDF](<reasearch-paper/Wilkinson.pdf>) | — |
| Additional Reference Paper | — | [PDF](<reasearch-paper/paper.pdf>) | — |

### 3. Python Requirements (`docs/requirements/`)

- [`requirements.txt`](requirements/requirements.txt) — base requirements reference.
- [`requirements-dev.txt`](requirements/requirements-dev.txt) — development requirements reference (alongside [`pyproject.toml`](../pyproject.toml)).

---

## How to Use These Materials

1. **Follow the code alongside the theory:** Start with the root [`README.md`](../README.md) and `src/linalg/` modules, then read the corresponding Strang lectures or papers here to understand *why* algorithms like partial pivoting and scaled tolerances behave the way they do.
2. **Respect copyright:** Use these files solely for your own learning. Do not redistribute them commercially or outside educational study; see [`docs/LICENSE`](LICENSE) for details.
