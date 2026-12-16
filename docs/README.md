# Study Resources & References (`docs/`)

> **Educational Use Notice:** The books and research papers in this folder are collected **strictly for personal educational study and academic reference**. They are **not** covered by the repository's root MIT License—see [`docs/LICENSE`](LICENSE) for full copyright and usage terms.

---

## What's in `docs/`

### 1. Textbooks (`docs/books/`)

| Resource | Author | Used For |
|----------|--------|----------|
| *Introduction to Linear Algebra* | Gilbert Strang | Core curriculum (MIT 18.06): elimination, inverses, determinants, eigenvalues |
| *Linear Algebra Done Right* | Sheldon Axler | Theoretical foundations: vector spaces, linear maps, eigenstructure |

### 2. Research Papers & Reading Notes (`docs/reasearch-paper/`)

Foundational papers in numerical linear algebra, matrix factorization, and spectral methods, paired with Markdown study notes:

| Topic / Paper | Authors | Notes Included |
|---------------|---------|----------------|
| Fast Fourier Transform (1965) | Cooley & Tukey | `cooley-tukey(1965)/cooley-tukey(1965).md` |
| Low-Rank Matrix Approximation / SVD (1936) | Eckart & Young | `eckart-young(1936)/Eckart-&-Young-(1936).md` |
| Conjugate Gradient Method (1952) | Hestenes & Stiefel | `Hestenes-stiefel(1952)/Hestenes-stiefel (1952).md` |
| Unitary Triangularization / Reflections (1958) | Householder | `householder(1958)/householder(1958).md` |
| Non-negative Matrix Factorization (1999) | Lee & Seung | `lee-seung(1999)/lee-seung(1999).md` |
| Francis's QR Eigenvalue Algorithm (2011) | David S. Watkins | `Watkins(2011)-francis's-algo/Watkins(2011)-francis's-algo.md` |
| Singular Value Decomposition | Gander & Joss | `SVd/Gander-&-joss-SVD(2024).md` |
| PageRank Citation Ranking | Page, Brin, Motwani, Winograd | `Page,Brin,Motwani,Winograd- The PageRank Citation Ranking_ Bringing Order to the Web.pdf` |
| Numerical Error Analysis | J. H. Wilkinson | `Wilkinson.pdf` |

### 3. Python Requirements (`docs/requirements/`)

- `requirements.txt` and `requirements-dev.txt` — pinned/reference dependency lists alongside `pyproject.toml`.

---

## How to Use These Materials

1. **Follow the code alongside the theory:** Start with the root [`README.md`](../README.md) and `src/linalg/` modules, then read the corresponding Strang lectures or papers here to understand *why* algorithms like partial pivoting and scaled tolerances behave the way they do.
2. **Respect copyright:** Use these files solely for your own learning. Do not redistribute them commercially or outside educational study; see [`docs/LICENSE`](LICENSE) for details.
