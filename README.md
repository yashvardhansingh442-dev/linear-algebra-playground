<img src="assets/banner.svg" alt="Linear Algebra Playground: every algorithm in plain Python, with no runtime dependencies" width="100%">

[![CI](https://github.com/yashvardhansingh442-dev/linear-algebra-playground/actions/workflows/ci.yml/badge.svg)](https://github.com/yashvardhansingh442-dev/linear-algebra-playground/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

This library shows how linear algebra works. All algorithms use plain Python.
The library has no runtime dependencies. The tests compare the results with NumPy.

Use this project to learn or to examine numerical methods.
Do not use it for production computing. NumPy is much faster.

**Contents:** [Quick start](#quick-start) · [Functions](#functions) ·
[Algorithms](#algorithms) · [Limits](#numerical-behavior-and-limits) ·
[Development](#development) · [Problems](#problems-and-solutions)

## Quick start

You need Python 3.10 or a later version, and Git.

### 1. Install

```bash
git clone https://github.com/yashvardhansingh442-dev/linear-algebra-playground.git
cd linear-algebra-playground
pip install -e .
```

### 2. Use the library

A matrix is a list of rows. Each row is a list of numbers.

```python
from linalg.core.determinant import determinant
from linalg.core.multiplication import matrix_multiply
from linalg.decompositions.eigen import eigen
from linalg.solvers.gaussian_elimination import solve
from linalg.solvers.matrix_inverse import inverse

A = [[2, 1], [1, 3]]

print(matrix_multiply(A, A))  # [[5, 5], [5, 10]]
print(determinant(A))  # 5
print(solve(A, [1, 2]))  # approximately [0.2, 0.6]
print(inverse(A))  # approximately [[0.6, -0.2], [-0.2, 0.4]]

values, vectors = eigen(A)
print(values)  # approximately [1.382, 3.618]
```

Floating-point results can have small rounding errors.

### 3. Run an example

Each algorithm module has a demonstration. Run it with the `-m` option.

```bash
python -m linalg.solvers.gaussian_elimination
```

You can replace the module name with one of these names:

- `linalg.core.addition_subtraction`
- `linalg.core.multiplication`
- `linalg.core.determinant`
- `linalg.solvers.matrix_inverse`
- `linalg.decompositions.eigen`

## Which function do I use?

| Task | Function |
|------|----------|
| Solve `Ax = b` | `solve(A, b)` |
| Find an exact determinant of a small integer matrix | `determinant(M)` |
| Find a determinant of a larger matrix | `determinant_elimination(M)` |
| Find an inverse | `inverse(A)` |
| Find eigenvalues of a 2×2 or 3×3 matrix | `eigen(A)` |
| Find the largest eigenvalue of a larger matrix | `power_iteration(A)` |

To solve `Ax = b`, do not calculate the inverse first.
`solve` does less work and is usually more accurate.

## Functions

All import paths start with `linalg`.

### Basic operations

| Module | Function | Result |
|--------|----------|--------|
| `core.addition_subtraction` | `matrix_add(A, B)` | `A + B` |
| `core.addition_subtraction` | `matrix_subtract(A, B)` | `A - B` |
| `core.multiplication` | `matrix_multiply(A, B)` | `AB`, by dot products |
| `core.multiplication` | `matrix_multiply_columns(A, B)` | `AB`, by columns |
| `core.multiplication` | `matrix_multiply_rows(A, B)` | `AB`, by rows |

The three multiplication functions give the same product.
They show three different views of the operation.

### Determinants and solvers

| Module | Function | Purpose |
|--------|----------|---------|
| `core.determinant` | `determinant(M)` | Cofactor expansion |
| `core.determinant` | `determinant_elimination(M, tol=None)` | Elimination |
| `core.determinant` | `get_minor(M, i, j)` | Remove one row and one column |
| `solvers.gaussian_elimination` | `solve(A, b, tol=None)` | Solve a square system |
| `solvers.gaussian_elimination` | `forward_elimination(A, b, tol=None)` | Make echelon form |
| `solvers.gaussian_elimination` | `back_substitution(aug)` | Solve from the last row up |
| `solvers.matrix_inverse` | `inverse(A, tol=None)` | Gauss-Jordan elimination |

### Eigenvalues and eigenvectors

These functions are in `decompositions.eigen`.

| Function | Result |
|----------|--------|
| `characteristic_polynomial(A)` | Coefficients, highest power first |
| `eigenvalues(A)` | Real eigenvalues in ascending order |
| `eigenspace(A, lam)` | Unit basis vectors for one eigenvalue |
| `eigenvector_for(A, lam)` | One unit eigenvector |
| `eigen(A)` | Eigenvalues and eigenvectors |
| `power_iteration(A)` | The dominant eigenvalue and its eigenvector |

A **defective** matrix does not have enough independent eigenvectors.
For such a matrix, `eigen` returns fewer pairs than the matrix size.

```python
from linalg.decompositions.eigen import eigen

values, vectors = eigen([[2, 1], [0, 2]])
print(values)  # [2.0]
```

### Input rules

- You can use lists, tuples, or NumPy arrays.
- The functions do not change your input.
- Empty, ragged, or non-numeric input causes a `ValueError`.
- `bool`, `NaN`, and infinity also cause a `ValueError`.
- Incorrect shapes cause a `ValueError`.

<img src="assets/methods.svg" alt="Gaussian elimination, power iteration and eigenvectors, drawn from the output of this library" width="100%">

## Algorithms

| Operation | Method | Time |
|-----------|--------|------|
| Add, subtract | Element by element | O(mn) |
| Multiply `m×n` by `n×p` | Three loops | O(mnp) |
| `determinant` | Recursive cofactor expansion | O(n!) |
| `determinant_elimination`, `solve`, `inverse` | Partial pivoting | O(n³) |
| `eigen`, symmetric | Jacobi rotations | Small matrices only |
| `eigen`, non-symmetric | Characteristic polynomial and null space | Small matrices only |
| `power_iteration` | Repeated matrix-vector products | O(kn²) |

`k` is the number of iterations.

**Partial pivoting** moves the largest available value into the pivot position.
This prevents division by zero and usually decreases rounding errors.

## Numerical behavior and limits

Read this section before you trust a result for an unusual matrix.

### Pivot tolerance

The default zero-pivot limit is `n × machine epsilon × largest absolute entry`.
A pivot at or below this limit counts as zero.

This relative limit can reject values that are mathematically non-zero:

- `determinant_elimination([[1, 0], [0, 1e-20]])` returns `0.0`.
- `inverse([[1e20, 0], [0, 1]])` reports a singular matrix.

Set `tol` to change the absolute limit. A small limit does not remove rounding errors.

```python
from linalg.core.determinant import determinant_elimination

print(determinant_elimination([[1, 0], [0, 1e-20]], tol=0))  # 1e-20
```

### Nearly equal eigenvalues

For non-symmetric matrices, `eigen` can combine eigenvalues that are very close.
For example, `[[1, 1], [0, 1 + 1e-8]]` has two distinct eigenvalues.
`eigen` returns only one. Do not use this result to prove that a matrix is defective.

### Other limits

- `eigenvalues` and `eigen` support only 2×2 and 3×3 matrices.
- Complex eigenvalues cause a `ValueError`.
- `solve` needs a square matrix that is not singular.
- `determinant` becomes slow quickly as the matrix size increases.
- `power_iteration` can fail to converge if two dominant eigenvalues have equal size.
- Eigenvectors are not always orthogonal.

## Development

### Set up

```bash
pip install -e ".[dev]"
```

### Do the checks

Run these commands before you open a pull request. CI runs the same checks.

```bash
ruff check .
ruff format --check .
mypy src/
pytest
```

CI runs the tests on Python 3.10, 3.11, and 3.12.

### Other commands

| Command | Action |
|---------|--------|
| `pytest -k eigen` | Run the eigenvalue tests |
| `pytest --cov` | Measure test coverage |
| `python benchmarks/your_impl_vs_numpy.py` | Compare speed and accuracy |
| `make help` | Show all `make` commands |

Test warnings cause a failure. This helps you find numerical problems early.

### Design rules

1. Use only the Python standard library in `src/linalg/`.
2. Do not change the caller's data.
3. Validate input with the functions in `core/utils.py`.
4. Make default zero tolerances relative to the matrix values.
5. Add tests for correct input and for errors.

## Project layout

```text
src/linalg/
  core/              basic operations, determinants, validation
  solvers/           linear systems and inverses
  decompositions/    eigenvalues and eigenvectors
tests/unit/          automatic tests
benchmarks/          comparison with NumPy
curriculum/          study notes and lesson scripts
experimentation/     practice code that uses NumPy and SciPy
docs/                reference material
```

## Problems and solutions

| Problem | Solution |
|---------|----------|
| `No module named 'linalg'` | Run `pip install -e .` in the project folder. |
| `attempted relative import` | Run the module with `python -m`. |
| `No module named 'numpy'` | Run `pip install -e ".[dev]"`. |
| `Matrix is singular` | Examine the matrix. Then read [Pivot tolerance](#pivot-tolerance). |
| `complex eigenvalues` | This library supports only real eigenvalues. |
| `did not converge` | Increase `num_iterations`, or examine the dominant eigenvalues. |

## Planned work

- LU decomposition
- Row-reduced echelon form, rank, and the four fundamental subspaces
- QR iteration, least squares, and SVD
- Full type annotations

## Contribute

Bug reports and clear examples are welcome.
Read the [contribution guide](.github/CONTRIBUTING.md) before you open a pull request.

## Sources and license

The project follows MIT 18.06 and the books of Gilbert Strang.
The code and original documents use the [MIT License](LICENSE).
Third-party material in `docs/` is not covered by this license.