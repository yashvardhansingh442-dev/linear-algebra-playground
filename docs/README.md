# Study Resources & References (`docs/`)

> **Educational Use Notice:** The books and research papers in this folder are collected **strictly for personal educational study and academic reference**. They are **not** covered by the repository's root MIT License—see [`docs/LICENSE`](LICENSE) for full copyright and usage terms.

---

## What's in `docs/`

### 1. Textbooks (`docs/books/`)

| Resource | Author | Link | Used For |
|----------|--------|------|----------|
| *Linear Algebra and Its Applications* | Gilbert Strang | [Author page](https://math.mit.edu/~gs/books/books.html) | Core curriculum (MIT 18.06): elimination, inverses, determinants, eigenvalues |
| *Linear Algebra Done Right* | Sheldon Axler | [PDF](<books/linear algebra sheldon.pdf>) | Theoretical foundations: vector spaces, linear maps, eigenstructure |

*Linear Algebra Done Right*, fourth edition, © Sheldon Axler, is shared without changes under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Source: [linear.axler.net](https://linear.axler.net/).

### 2. Research Papers & Reading Notes (`docs/research-paper/`)

Foundational papers in numerical linear algebra, matrix factorization, and spectral methods, paired with Markdown study notes:

| Topic / Paper | Authors | Paper (PDF) | Notes (Markdown) |
|---------------|---------|-------------|------------------|
| Fast Fourier Transform (1965) | Cooley & Tukey | [PDF](<research-paper/cooley-tukey(1965)/cooley-tukey.pdf>) | [Notes](<research-paper/cooley-tukey(1965)/cooley-tukey(1965).md>) |
| Low-Rank Matrix Approximation / SVD (1936) | Eckart & Young | [PDF](<research-paper/eckart-young(1936)/eckart&young.1936.pdf>) | [Notes](<research-paper/eckart-young(1936)/Eckart-&-Young-(1936).md>) |
| Conjugate Gradient Method (1952) | Hestenes & Stiefel | [PDF](<research-paper/Hestenes-stiefel(1952)/hestenes-stiefel.pdf>) | [Notes](<research-paper/Hestenes-stiefel(1952)/Hestenes-stiefel (1952).md>) |
| Unitary Triangularization / Reflections (1958) | Householder | [PDF](<research-paper/householder(1958)/householder(1958).pdf>) | [Notes](<research-paper/householder(1958)/householder(1958).md>) |
| Non-negative Matrix Factorization (1999) | Lee & Seung | [PDF](<research-paper/lee-seung(1999)/LeeSeung1999.pdf>) | [Notes](<research-paper/lee-seung(1999)/lee-seung(1999).md>) |
| Francis's QR Eigenvalue Algorithm (2011) | David S. Watkins | [PDF](<research-paper/Watkins(2011)-francis's-algo/Francis.pdf>) | [Notes](<research-paper/Watkins(2011)-francis's-algo/Watkins(2011)-francis's-algo.md>) |
| Singular Value Decomposition (2024) | Gander & Joss | [PDF](<research-paper/SVd/SVDnew.pdf>) | [Notes](<research-paper/SVd/Gander-&-joss-SVD(2024).md>) |
| PageRank Citation Ranking | Page, Brin, Motwani, Winograd | [PDF](<research-paper/Page,Brin,Motwani,Winograd- The PageRank Citation Ranking_ Bringing Order to the Web.pdf>) | — |
| Numerical Error Analysis | J. H. Wilkinson | [PDF](<research-paper/Wilkinson.pdf>) | — |
| Additional Reference Paper | — | [PDF](<research-paper/paper.pdf>) | — |

### 3. Python Requirements (`docs/requirements/`)

- [`requirements.txt`](requirements/requirements.txt) — base requirements reference.
- [`requirements-dev.txt`](requirements/requirements-dev.txt) — development requirements reference (alongside [`pyproject.toml`](../pyproject.toml)).

---

## How to Use These Materials

1. **Follow the code alongside the theory:** Start with the root [`README.md`](../README.md) and `src/linalg/` modules, then read the corresponding Strang lectures or papers here to understand *why* algorithms like partial pivoting and scaled tolerances behave the way they do.
2. **Respect copyright:** Use these files solely for your own learning. Do not redistribute them commercially or outside educational study; see [`docs/LICENSE`](LICENSE) for details.
