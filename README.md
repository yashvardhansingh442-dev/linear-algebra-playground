<div align="center">

# Linear Algebra Playground

**Core linear algebra, built by hand in pure Python and verified against NumPy.**

[![CI](https://github.com/yashvardhansingh442-dev/linear-algebra-playground/actions/workflows/ci.yml/badge.svg)](https://github.com/yashvardhansingh442-dev/linear-algebra-playground/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Dependencies](https://img.shields.io/badge/runtime%20dependencies-none-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

</div>

A study and reference library built alongside Gilbert Strang's *Introduction to Linear Algebra* (MIT 18.06). Every algorithm in `src/linalg/` is written from scratch using plain Python lists and loops—with **zero runtime dependencies** and no `numpy.linalg`. NumPy and SciPy are used only in tests, benchmarks, and optional `__main__` self-checks to verify results.

Whether you are learning 18.06 for the first time or inspecting numerical edge cases, every module doubles as a runnable worked example.

**Contents:** [Quick start](#quick-start) · [Design principles](#design-principles) · [What's implemented](#whats-implemented) · [API reference](#api-reference) · [How the algorithms work](#how-the-algorithms-work) · [Developer setup & testing](#developer-setup--testing) · [Project layout](#project-layout) · [Limitations](#limitations) · [Roadmap](#roadmap) · [Troubleshooting](#troubleshooting) · [Contributing & license](#contributing-sources--license)

## Quick start

**1. Install** (Python 3.10+):

```bash
git clone https://github.com/yashvardhansingh442-dev/linear-algebra-playground.git
cd linear-algebra-playground

pip install -e .          # library only (pure Python, no dependencies)
pip install -e ".[dev]"   # library + pytest, numpy, scipy, hypothesis, ruff, mypy
```

**2. Use the library:**

```python
from linalg.core.addition_subtraction import matrix_add, matrix_subtract
from linalg.core.multiplication import matrix_multiply
from linalg.core.determinant import determinant, determinant_elimination
from linalg.solvers.gaussian_elimination import solve
from linalg.solvers.matrix_inverse import inverse
from linalg.decompositions.eigen import eigen, power_iteration

A = [[2, 1], [1, 3]]

matrix_add(A, A)             # [[4, 2], [2, 6]]
matrix_multiply(A, A)        # [[5, 5], [5, 10]]
determinant(A)               # 5
determinant_elimination(A)   # 5.0
solve(A, [1, 2])             # [0.2, 0.6]
inverse(A)                   # [[0.6, -0.2], [-0.2, 0.4]]
eigen(A)                     # ([1.382..., 3.618...], [[...], [...]])
power_iteration(A)           # (3.618..., [...])  dominant eigenpair
```

**3. Run the built-in worked examples:**

Every library module includes a `__main__` demo that prints intermediate results and compares against NumPy (if installed). Run with `-m` so relative imports resolve:

```bash
python -m linalg.core.addition_subtraction
python -m linalg.core.multiplication
python -m linalg.core.determinant
python -m linalg.solvers.gaussian_elimination
python -m linalg.solvers.matrix_inverse
python -m linalg.decompositions.eigen
```

---

## Design principles

If you are reading the source code to learn linear algebra or contribute, four rules shape every module:

1. **Pure Python first:** Library code in `src/linalg/` uses only lists, loops, and the Python standard library (`math`, `numbers`, `random`, `warnings`).
2. **Never mutate inputs:** Every public function copies and validates its arguments into fresh lists before performing row swaps or elimination.
3. **Fail loudly in one place:** All shape, type (`bool`, non-real), empty, ragged, and non-finite (`NaN`/`inf`) checks live in `core/utils.py`.
4. **Scale tolerances to the matrix:** Zero-pivot checks scale with matrix size and entry magnitude rather than hardcoding `== 0` or a fixed `1e-12`.

---

## What's implemented

| Topic | Module | Strang 18.06 |
|-------|--------|--------------|
| Matrix addition & subtraction | `src/linalg/core/addition_subtraction.py` | Lecture 1 |
| Matrix multiplication (dot, column & row views) | `src/linalg/core/multiplication.py` | Lectures 1–3 |
| Determinants (cofactor expansion & O(n³) elimination) | `src/linalg/core/determinant.py` | Lectures 18–19 |
| Gaussian elimination (`Ax = b`) | `src/linalg/solvers/gaussian_elimination.py` | Lecture 2 |
| Matrix inverse (Gauss-Jordan) | `src/linalg/solvers/matrix_inverse.py` | Lecture 3 |
| Eigenvalues & eigenvectors | `src/linalg/decompositions/eigen.py` | Lectures 21–22 |

Shared input validation, tolerance scaling, and formatting live in `src/linalg/core/utils.py`.

### Which function should I use?

- **Solving a linear system (`Ax = b`):** Use `solve(A, b)` (do not compute `inverse(A) @ b`—direct elimination is faster and more accurate).
- **Computing a determinant:** Use `determinant(M)` for small integer matrices (`n ≤ 6`) when you want exact integer results, and `determinant_elimination(M)` for anything larger.
- **Finding eigenvalues & eigenvectors:** Use `eigen(A)` for `2×2` or `3×3` matrices (returns all real eigenpairs and detects defective matrices), and `power_iteration(A)` for larger matrices when you need the dominant eigenpair.

---

## API reference

All public functions accept nested Python lists/tuples (or NumPy arrays, converted via `.tolist()`), **never mutate inputs**, and return plain Python lists and `float`/`int` values. Invalid inputs (empty, ragged, non-numeric, `bool`, `NaN`/`inf`, or mismatched shapes) raise `ValueError` with a descriptive message.

### `linalg.core.utils`

| Function | Purpose |
|----------|---------|
| `as_matrix(M, name="Matrix")` | Validate 2D rectangular real-finite input and return a fresh `list[list]`. |
| `as_vector(v, name="Vector")` | Validate 1D real-finite input and return a fresh `list`. |
| `as_square_matrix(M, operation, name)` | `as_matrix` plus a `rows == cols` check. |
| `shape(M)`, `identity(n)` | `(rows, cols)` tuple and `n × n` float identity matrix. |
| `pivot_tolerance(M, tol=None)` | Zero-pivot threshold: `n · ε · max|aᵢⱼ|` (or explicit `tol`). |
| `mat_vec(A, v)`, `norm(v)`, `max_abs(M)` | Pure-Python matrix-vector product, Euclidean 2-norm, and max entry. |
| `print_matrix(M, name=None, precision=4)` | Pretty-print one row per line without `-0`. |

### `linalg.core.addition_subtraction`

| Function | Returns |
|----------|---------|
| `matrix_add(A, B)` | `A + B`; raises `ValueError` if shapes differ. |
| `matrix_subtract(A, B)` | `A − B`; raises `ValueError` if shapes differ. |

### `linalg.core.multiplication`

For `A (m × n)` and `B (n × p)`, each function returns an `m × p` matrix and raises `ValueError` if `cols(A) != rows(B)`:

| Function | Linear Algebra View |
|----------|---------------------|
| `matrix_multiply(A, B)` | **Dot-product:** entry `(i, j)` is `row_i(A) · col_j(B)`. |
| `matrix_multiply_columns(A, B)` | **Column picture:** `col_j(AB)` is a linear combination of `A`'s columns weighted by `col_j(B)`. |
| `matrix_multiply_rows(A, B)` | **Row picture:** `row_i(AB)` is a linear combination of `B`'s rows weighted by `row_i(A)`. |

### `linalg.core.determinant`

| Function | Method | Complexity |
|----------|--------|------------|
| `determinant(M)` | Recursive cofactor expansion along row 0 (exact for integer inputs). | O(n!) |
| `determinant_elimination(M, tol=None)` | Partial-pivot elimination; product of pivots × `(−1)^swaps`; `0.0` if singular. | O(n³) |
| `get_minor(M, i, j)` | Submatrix of `M` with row `i` and column `j` removed. | O(n²) |

### `linalg.solvers.gaussian_elimination`

| Function | Purpose |
|----------|---------|
| `solve(A, b, tol=None)` | Solve `Ax = b` for square, non-singular `A` via forward elimination + back-substitution. |
| `forward_elimination(A, b, tol=None)` | Reduce `[A \| b]` to row echelon form using partial pivoting. |
| `back_substitution(aug)` | Solve an already-reduced augmented echelon matrix from bottom row up. |

### `linalg.solvers.matrix_inverse`

| Function | Purpose |
|----------|---------|
| `inverse(A, tol=None)` | Gauss-Jordan elimination on `[A \| I] → [I \| A⁻¹]`. Raises `ValueError` if singular or non-square. |

### `linalg.decompositions.eigen`

| Function | Purpose |
|----------|---------|
| `characteristic_polynomial(A)` | Monic coefficients `[1, −tr(A), …]` for `2×2` and `3×3` matrices (`NotImplementedError` for `n > 3`). |
| `eigenvalues(A)` | Real eigenvalues sorted ascending with algebraic multiplicity; raises `ValueError` on complex roots. |
| `eigenspace(A, lam)` | Unit-length basis vectors for `null(A − λI)` via RREF (independent, not orthogonalized). |
| `eigenvector_for(A, lam)` | First unit vector from `eigenspace(A, lam)`. |
| `eigen(A)` | Returns `(values, vectors)` for `2×2` and `3×3` matrices. |
| `power_iteration(A, num_iterations=1000, tol=1e-10, start=None)` | Dominant eigenpair for any square size using Rayleigh quotient; emits `RuntimeWarning` if unconverged. |

`eigen(A)` emits a repeated eigenvalue once per independent eigenvector—so **`len(values) < n` indicates a defective matrix**:

| Matrix | Output | Meaning |
|--------|--------|---------|
| `[[4, 1], [2, 3]]` | 2 values, 2 vectors | Distinct eigenvalues (diagonalizable) |
| `I₃` | `[1, 1, 1]` + 3 vectors | Repeated eigenvalue with full 3D eigenspace |
| `[[2, 1], [0, 2]]` | `[2]` + 1 vector | Defective (geometric multiplicity < algebraic multiplicity) |

---

## How the algorithms work

- **Three faces of multiplication:** Implementing dot-product, column-picture, and row-picture multiplication side by side connects the computational formula to column space (`AB` columns live in `C(A)`) and row space (`AB` rows live in `R(B)`).
- **Elimination & partial pivoting:** `solve`, `inverse`, and `determinant_elimination` all swap in the row with the largest `|entry|` in the current column before eliminating, preventing division by zero and reducing round-off amplification.
- **Scaled pivot tolerances (never `== 0`):** A pivot is treated as zero when `|pivot| <= n · ε · max|aᵢⱼ|` (`ε ≈ 2.22e-16`), mirroring LAPACK/NumPy rank heuristics. This rejects nearly parallel rows like `[[1, 2], [1, 2 + 4e-16]]` while still solving ill-conditioned Hilbert systems. Pass `tol=` to override.
- **Exact small-matrix eigenpairs vs. power iteration:** `2×2` and `3×3` matrices use exact trace/minor/determinant characteristic polynomials plus a discriminant-guarded quadratic/cubic solver (with tolerance around `D ≈ 0` so triple/double roots don't misclassify as complex). Larger matrices use `power_iteration`, stopping when `‖Av − λv‖ ≤ tol · max(1, |λ|)`.

### Overriding tolerances

Pass an explicit `tol=` to `solve`, `inverse`, or `determinant_elimination` when experimenting with near-singular matrices (e.g., `solve([[1, 2], [1, 2 + 1e-12]], [3, 3 + 1e-12], tol=1e-15)`).

### Complexity summary

| Routine | Time | Space |
|---------|------|-------|
| `matrix_add`, `matrix_subtract` | O(mn) | O(mn) |
| `matrix_multiply` (all 3 views) | O(mnp) | O(mp) |
| `determinant` (cofactor) | O(n!) | O(n²) call stack |
| `determinant_elimination`, `solve`, `inverse` | O(n³) | O(n²) |
| `power_iteration` | O(k · n²) | O(n²) |

---

## Developer setup & testing

Tests live in `tests/unit/` and run in GitHub Actions (`.github/workflows/ci.yml`) with a `quality` job (`ruff check .`, `ruff format --check .`, `mypy src/`) and a `test` matrix across Python `3.10`, `3.11`, and `3.12`. `.github/workflows/notebook.yml` also executes all `curriculum/` scripts. Note that `pyproject.toml` configures `filterwarnings = ["error"]`, so any unexpected `RuntimeWarning` fails the test suite.

**What the test suite verifies:**

1. **NumPy parity:** Seeded random matrices across shapes are compared against `np.matmul`, `np.linalg.det`, `np.linalg.inv`, `np.linalg.solve`, and `np.linalg.eigvalsh`.
2. **Algebraic identities:** `A · A⁻¹ = I`, `(AB)⁻¹ = B⁻¹A⁻¹`, `det(AB) = det(A) · det(B)`, and `Av = λv` with `‖v‖₂ = 1` for every returned eigenpair.
3. **Numerical edge cases:** Zero pivots requiring row swaps, repeated and defective eigenvalues, ill-conditioned Hilbert matrices, and nearly singular systems.
4. **Error contracts:** Empty, ragged, non-square, non-finite, singular, and complex-eigenvalue inputs must each raise the expected `ValueError` or `NotImplementedError`.

```bash
pytest                                   # run full test suite
pytest -k eigen                          # run tests matching "eigen"
pytest --cov                             # run with branch coverage (configured in pyproject.toml)
python benchmarks/your_impl_vs_numpy.py  # speed & Hilbert conditioning comparison
```

Available `Makefile` targets:

| Command | Action |
|---------|--------|
| `make install-dev` | Editable install with `[dev,notebooks]` + `pre-commit` hooks |
| `make test` / `make test-fast` | Run `pytest` / exclude `@pytest.mark.slow` tests |
| `make cov` | Run `pytest` with terminal + HTML branch coverage (`htmlcov/index.html`) |
| `make lint` / `make format` | Run `ruff check .` / auto-fix and `ruff format .` |
| `make typecheck` | Run `mypy src/` (`strict = false` in `pyproject.toml` until types are added) |
| `make check` | Run `lint`, `format-check`, `typecheck`, and `test` together |
| `make bench` | Benchmark pure-Python routines vs. NumPy |
| `make build` | Build source distribution and wheel via `hatchling` |

### Benchmarks

`benchmarks/your_impl_vs_numpy.py` measures runtime (`timeit.Timer.autorange`) and relative L2 error against NumPy across the three multiplication views (`n = 10..200`), `solve`/`inverse` (`n = 10..200`), cofactor vs. elimination determinants (`n = 3..9`), and ill-conditioned Hilbert matrices (`n = 4..10`).

## Project layout

```text
linear-algebra-playground/
├── src/linalg/                  # Pure-Python library (zero runtime dependencies)
│   ├── core/                    # utils, addition_subtraction, multiplication, determinant
│   ├── solvers/                 # gaussian_elimination, matrix_inverse
│   └── decompositions/          # eigen
├── tests/
│   ├── unit/                    # Unit tests verified against NumPy & math identities
│   ├── property/                # Reserved for Hypothesis property-based tests
│   └── numerical/               # Reserved for ill-conditioned / stability tests
├── benchmarks/                  # Speed & Hilbert accuracy comparison vs. NumPy
├── curriculum/                  # Topic-organized study scripts (factorization, stability with SciPy/NumPy)
├── experimentation/             # Exploratory `learning code/` & `projects/` prototypes using NumPy/SciPy
├── docs/                        # Books, papers & requirements (see `docs/README.md` & `docs/LICENSE`)
├── Makefile                     # Dev task runner
└── pyproject.toml               # Build, Ruff, Pytest, Mypy, and Coverage config
```

## Limitations

- `determinant()` is O(n!) and impractical past ~`6×6`; use `determinant_elimination()`.
- `characteristic_polynomial()`, `eigenvalues()`, and `eigen()` support only `2×2` and `3×3` matrices (`NotImplementedError` for larger `n`).
- Complex eigenvalues (e.g., rotation matrices) raise `ValueError`.
- `power_iteration()` finds only the dominant eigenpair and warns instead of converging when the two largest `|λ|` values tie (e.g., `+1` and `−1`).
- `eigenspace()` returns linearly independent unit vectors, not orthogonalized ones.
- `solve()` requires a square, non-singular matrix `A`.

## Roadmap

- [x] Shared validation, scaled tolerances, and formatting (`utils.py`)
- [x] Unit test suite verified against NumPy with GitHub Actions CI
- [x] O(n³) elimination determinant alongside cofactor expansion
- [x] Gauss-Jordan matrix inverse
- [ ] `PA = LU` decomposition (Lecture 4)
- [ ] RREF, rank, and the four fundamental subspaces (Lectures 6–10)
- [ ] QR iteration for general/larger matrices and least squares / SVD
- [ ] Type annotations across `src/linalg/` to satisfy strict `mypy`

## Troubleshooting

| Symptom | Cause & Fix |
|---------|-------------|
| `ImportError: attempted relative import with no known parent package` | Running a file directly (`python src/linalg/...`). Run as a module: `python -m linalg.decompositions.eigen`. |
| `ModuleNotFoundError: No module named 'linalg'` | Package is not installed in your environment. Run `pip install -e .` from the repo root. |
| `ModuleNotFoundError: No module named 'numpy'` | Tests/benchmarks require dev extras: `pip install -e ".[dev]"`. |
| `ValueError: Matrix is singular` | No pivot exceeded `pivot_tolerance`. Pass a smaller `tol=` only if the matrix is intentionally ill-conditioned rather than rank-deficient. |
| `ValueError` mentioning complex eigenvalues | The matrix has complex conjugate eigenvalues; only real eigenvalues are currently supported. |
| `eigen()` returns fewer than `n` pairs | Expected for defective matrices where geometric multiplicity < algebraic multiplicity. |
| `RuntimeWarning: power_iteration did not converge` | Dominant eigenvalues have equal/near-equal magnitude, or increase `num_iterations`. |

## Contributing, sources & license

Bug reports, edge cases, and clearer from-scratch implementations are welcome. See [`.github/CONTRIBUTING.md`](.github/CONTRIBUTING.md) before opening a PR:

1. Keep library code in `src/linalg/` pure Python (no NumPy/SciPy imports).
2. Add unit tests in `tests/unit/` covering both normal cases and `ValueError` error paths.
3. Run `pytest` and `ruff check .` before submitting.

- **Primary learning sources:** Gilbert Strang, *Introduction to Linear Algebra* (6th ed.) and MIT OCW 18.06.
- **Study books & papers:** Indexed in [`docs/README.md`](docs/README.md) (educational use only — see [`docs/LICENSE`](docs/LICENSE)).
- **License:** MIT (code & original docs) — see [`LICENSE`](LICENSE).
