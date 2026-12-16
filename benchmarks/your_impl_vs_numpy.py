"""Speed and accuracy of the from-scratch `linalg` code vs NumPy.

Run with `make bench` or `python benchmarks/your_impl_vs_numpy.py`.
"""

# ruff: noqa: B023  (each lambda is called within its own loop iteration)
import platform
import sys
import timeit
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from linalg.core.determinant import determinant, determinant_elimination
from linalg.core.multiplication import (
    matrix_multiply,
    matrix_multiply_columns,
    matrix_multiply_rows,
)
from linalg.solvers.gaussian_elimination import solve
from linalg.solvers.matrix_inverse import inverse

rng = np.random.default_rng(42)


def best_time(fn):
    """Best per-call seconds of 5 runs (the minimum has the least OS noise)."""
    timer = timeit.Timer(fn)
    loops, _ = timer.autorange()
    return min(timer.repeat(repeat=5, number=loops)) / loops


def rel_error(got, want):
    return np.linalg.norm(np.asarray(got) - want) / np.linalg.norm(want)


def row(name, n, ours, reference):
    """Time both, check they agree, print one table row."""
    error = rel_error(ours(), reference())
    assert error < 1e-8, f"{name} n={n} disagrees with NumPy: {error:.1e}"
    t_ours, t_np = best_time(ours), best_time(reference)
    print(
        f"| {name} | {n} | {t_ours * 1e3:.4f} | {t_np * 1e3:.4f} "
        f"| {t_ours / t_np:,.0f}x | {error:.1e} |"
    )


def header(title):
    print(f"\n## {title}\n")
    print("| operation | n | ours (ms) | NumPy (ms) | NumPy faster by | rel. error |")
    print("|---|---|---|---|---|---|")


def main():
    print(
        f"Python {platform.python_version()}, NumPy {np.__version__}, "
        f"{platform.machine()}"
    )

    header("Matrix multiplication: three views")
    for n in (10, 50, 100, 200):
        A, B = rng.random((n, n)), rng.random((n, n))
        a, b = A.tolist(), B.tolist()
        for f in (matrix_multiply, matrix_multiply_columns, matrix_multiply_rows):
            row(f.__name__, n, lambda: f(a, b), lambda: A @ B)

    header("Solve and inverse")
    for n in (10, 50, 100, 200):
        A, y = rng.random((n, n)) + n * np.eye(n), rng.random(n)
        a, v = A.tolist(), y.tolist()
        row("solve", n, lambda: solve(a, v), lambda: np.linalg.solve(A, y))
        row("inverse", n, lambda: inverse(a), lambda: np.linalg.inv(A))

    header("Determinant: O(n!) cofactor vs O(n^3) elimination")
    for n in (3, 5, 7, 9):
        A = rng.random((n, n)) + np.eye(n)
        a = A.tolist()
        for f in (determinant, determinant_elimination):
            row(f.__name__, n, lambda: f(a), lambda: np.linalg.det(A))

    print("\n## Accuracy on ill-conditioned (Hilbert) matrices\n")
    print("| n | condition number | our error | NumPy error |")
    print("|---|---|---|---|")
    for n in (4, 6, 8, 10):
        H = 1.0 / (np.arange(n)[:, None] + np.arange(n) + 1)
        x = np.ones(n)
        y = H @ x
        ours = rel_error(solve(H.tolist(), y.tolist()), x)
        theirs = rel_error(np.linalg.solve(H, y), x)
        print(f"| {n} | {np.linalg.cond(H):.1e} | {ours:.1e} | {theirs:.1e} |")


if __name__ == "__main__":
    main()
