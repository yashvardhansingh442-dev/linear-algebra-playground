import math
import random
import warnings

from ..core.determinant import determinant
from ..core.utils import (
    as_square_matrix,
    as_vector,
    mat_vec,
    max_abs,
    norm,
    print_matrix,
)

# Relative tolerance used to decide when roots of a polynomial coincide.
_ROOT_TOL = 1e-12


def _trace(M):
    """Sum of the diagonal entries."""
    return sum(M[i][i] for i in range(len(M)))


# ---------------------------------------------------------------------------
# Characteristic polynomial (small matrices only: n = 2 or 3)
# ---------------------------------------------------------------------------


def characteristic_polynomial(A):
    """
    Return the coefficients [c_n, c_{n-1}, ..., c_0] of the characteristic
    polynomial det(lambda*I - A), highest power first, normalised so the
    leading coefficient is +1.

    Derived by hand from known identities (not by symbolically expanding
    the determinant), which is only practical for n = 2 or 3:
        n = 2: lambda^2 - trace(A)*lambda + det(A)
        n = 3: lambda^3 - trace(A)*lambda^2
               + (sum of principal 2x2 minors)*lambda - det(A)
    """
    A = as_square_matrix(A, "Eigen computations")
    n = len(A)

    if n == 2:
        return [1, -_trace(A), determinant(A)]

    if n == 3:
        # Sum of the three principal 2x2 minors (delete row i and column i)
        minors_sum = 0
        for i in range(3):
            sub = [[A[r][c] for c in range(3) if c != i] for r in range(3) if r != i]
            minors_sum += determinant(sub)
        return [1, -_trace(A), minors_sum, -determinant(A)]

    raise NotImplementedError(
        "characteristic_polynomial is only implemented for 2x2 and 3x3 matrices. "
        "Use power_iteration for larger matrices."
    )


_COMPLEX_MSG = "Matrix has complex eigenvalues; this repo only handles the real case."


def _solve_quadratic(coeffs):
    """
    Real roots of x^2 + b*x + c = 0, ascending.

    Computes the larger-magnitude root first and gets the other from the
    product of the roots (c), which avoids cancellation.
    """
    _, b, c = coeffs
    discriminant = b * b - 4 * c
    scale = max(b * b, abs(4 * c))
    if discriminant < -_ROOT_TOL * scale:
        raise ValueError(_COMPLEX_MSG)
    if discriminant <= 1e-14 * scale:  # double root, up to rounding
        return [-b / 2, -b / 2]
    big = -(b + math.copysign(math.sqrt(discriminant), b)) / 2
    return sorted([big, c / big])


def _outer_root(b, c, d):
    """
    The most isolated real root of x^3 + b*x^2 + c*x + d, by bisection.

    It lies on the side of the inflection point -b/3 where the sign changes.
    """

    def f(x):
        return ((x + b) * x + c) * x + d

    inner = -b / 3
    bound = 1 + max(abs(b), abs(c), abs(d))  # Cauchy bound on every root
    positive = f(inner) <= 0  # is the root to the right of the inflection?
    outer = bound if positive else -bound
    while True:
        mid = (inner + outer) / 2
        if mid in (inner, outer):
            return mid
        if (f(mid) > 0) == positive:
            outer = mid
        else:
            inner = mid


def _solve_cubic(coeffs):
    """
    Real roots of x^3 + b*x^2 + c*x + d = 0, ascending, with multiplicity.

    Find the most isolated root r, divide it out, and solve the remaining
    quadratic. Raises ValueError if that quadratic has complex roots.
    """
    _, b, c, d = coeffs
    shift = -b / 3
    p = c - b * b / 3
    q = 2 * b**3 / 27 - b * c / 3 + d
    size = max(abs(b), math.sqrt(abs(c)), abs(d) ** (1 / 3))
    if abs(p) <= _ROOT_TOL * size**2 and abs(q) <= _ROOT_TOL * size**3:
        return [shift] * 3  # triple root

    r = _outer_root(b, c, d)
    if r != 0 and abs(r) >= abs(shift):
        # Vieta's formulas: accurate even when the other two roots are tiny.
        product = -d / r
        total = (c - product) / r
        quadratic = [1, -total, product]
    else:
        quadratic = [1, b + r, c + r * (b + r)]
    return sorted([r, *_solve_quadratic(quadratic)])


def _is_symmetric(A):
    n = len(A)
    return all(A[i][j] == A[j][i] for i in range(n) for j in range(i))


def _jacobi(A, max_sweeps=50):
    """
    Eigenpairs of a symmetric matrix by Jacobi rotations, ascending.

    Each rotation zeroes one off-diagonal entry; repeating this drives A to a
    diagonal matrix, and the accumulated rotations hold the eigenvectors.
    Unlike the characteristic polynomial, this stays accurate when eigenvalues
    repeat or differ widely in size.
    """
    n = len(A)
    D = [[float(x) for x in row] for row in A]
    V = [[float(i == j) for j in range(n)] for i in range(n)]
    for _ in range(max_sweeps):
        rotated = False
        for i in range(n):
            for j in range(i + 1, n):
                off = D[i][j]
                # Skip entries too small to change either diagonal entry.
                if abs(off) <= 1e-17 * (abs(D[i][i]) + abs(D[j][j])):
                    continue
                rotated = True
                theta = (D[j][j] - D[i][i]) / (2 * off)
                t = math.copysign(1.0, theta) / (abs(theta) + math.hypot(theta, 1))
                c = 1 / math.hypot(t, 1)
                s = t * c
                for M in (D, V):  # rotate columns i and j
                    for row in M:
                        row[i], row[j] = (
                            c * row[i] - s * row[j],
                            s * row[i] + c * row[j],
                        )
                D[i], D[j] = (  # rotate rows i and j
                    [c * x - s * y for x, y in zip(D[i], D[j], strict=True)],
                    [s * x + c * y for x, y in zip(D[i], D[j], strict=True)],
                )
                D[i][j] = D[j][i] = 0.0
        if not rotated:
            break
    pairs = sorted((D[k][k], [row[k] for row in V]) for k in range(n))
    return [value for value, _ in pairs], [vector for _, vector in pairs]


def eigenvalues(A):
    """
    Compute the eigenvalues of a 2x2 or 3x3 matrix, ascending, repeated
    according to algebraic multiplicity. Symmetric matrices use Jacobi
    rotations; others use the characteristic polynomial. Real roots only.
    """
    A = as_square_matrix(A, "Eigen computations")
    if len(A) in (2, 3) and _is_symmetric(A):
        return _jacobi(A)[0]
    # Scale entries to at most 1 so squares and cubes cannot overflow.
    # A power of two keeps the scaling exact.
    scale = 2.0 ** math.frexp(max_abs(A))[1]
    coeffs = characteristic_polynomial([[x / scale for x in row] for row in A])
    solver = _solve_quadratic if len(coeffs) == 3 else _solve_cubic
    return [root * scale for root in solver(coeffs)]


# ---------------------------------------------------------------------------
# Eigenvectors: solve (A - lambda*I)v = 0 by hand via Gauss-Jordan elimination
# ---------------------------------------------------------------------------


def _null_space_basis(M, tol):
    """
    Basis for the null space of a square matrix M, via reduced row echelon
    form: one basis vector per free column (free variable set to 1, the
    pivot variables read off from the reduced rows).

    A pivot with magnitude at or below `tol` counts as zero.
    """
    n = len(M)
    aug = [[float(x) for x in row] for row in M]

    pivot_cols = []
    row = 0
    for col in range(n):
        if row == n:
            break
        pivot_row = max(range(row, n), key=lambda r: abs(aug[r][col]))
        if abs(aug[pivot_row][col]) <= tol:
            continue  # no usable pivot in this column -> it's a free column

        aug[row], aug[pivot_row] = aug[pivot_row], aug[row]
        pivot_val = aug[row][col]
        aug[row] = [x / pivot_val for x in aug[row]]

        for r in range(n):
            if r != row:
                factor = aug[r][col]
                aug[r] = [aug[r][k] - factor * aug[row][k] for k in range(n)]

        pivot_cols.append(col)
        row += 1

    basis = []
    for free_col in (c for c in range(n) if c not in pivot_cols):
        v = [0.0] * n
        v[free_col] = 1.0
        for i, pc in enumerate(pivot_cols):
            v[pc] = -aug[i][free_col]
        basis.append(v)
    return basis


def _normalize(v):
    """Scale v to unit length."""
    length = norm(v)
    if length == 0:
        raise ValueError("Cannot normalize the zero vector.")
    return [x / length for x in v]


def eigenspace(A, lam, expected=1):
    """
    Unit-length basis vectors for the eigenspace of A at eigenvalue `lam`,
    found by solving (A - lam*I)v = 0. The basis has one vector per free
    variable, so a repeated eigenvalue can yield several independent vectors
    (e.g. the identity matrix has a full basis for lam = 1). The vectors are
    independent but not orthogonalised.

    The pivot tolerance starts strict and loosens until `expected` vectors
    are found, because `lam` carries rounding error.
    """
    A = as_square_matrix(A, "Eigen computations")
    n = len(A)
    shifted = [[A[i][j] - (lam if i == j else 0) for j in range(n)] for i in range(n)]
    size = max_abs(A)  # not max_abs(shifted), which may be pure rounding noise
    for relative in (1e-15, 1e-12, 1e-9, 1e-6):
        basis = _null_space_basis(shifted, relative * size)
        if len(basis) >= expected:
            break
    if not basis:
        raise ValueError(f"{lam} is not an eigenvalue of A (A - lam*I is invertible).")
    return [_normalize(v) for v in basis]


def eigenvector_for(A, lam):
    """Find one unit eigenvector of A for eigenvalue lam by solving (A - lam*I)v = 0."""
    return eigenspace(A, lam)[0]


def eigen(A):
    """
    Return (values, vectors) for a 2x2 or 3x3 matrix; vectors[i] is a unit
    eigenvector for values[i].

    A repeated eigenvalue appears once per independent eigenvector it has.
    If len(values) < n, the matrix is *defective*: some eigenvalue has fewer
    independent eigenvectors than its multiplicity, so A cannot be
    diagonalised (e.g. [[2, 1], [0, 2]]).
    """
    A = as_square_matrix(A, "Eigen computations")
    vals = eigenvalues(A)
    if len(A) in (2, 3) and _is_symmetric(A):
        return _jacobi(A)
    noise = 1e-14 * max_abs(A)  # how far apart two computed zeros can be

    # Group (numerically) equal eigenvalues, remembering their multiplicity.
    groups = []
    for lam in vals:
        previous = groups[-1][0] if groups else None
        if groups and abs(lam - previous) <= max(
            1e-7 * max(abs(lam), abs(previous)), noise
        ):
            groups[-1][1] += 1
        else:
            groups.append([lam, 1])

    out_vals, out_vecs = [], []
    for lam, multiplicity in groups:
        for v in eigenspace(A, lam, multiplicity)[:multiplicity]:
            out_vals.append(lam)
            out_vecs.append(v)
    return out_vals, out_vecs


# ---------------------------------------------------------------------------
# Power iteration: dominant eigenvalue/eigenvector for larger matrices
# ---------------------------------------------------------------------------


def power_iteration(A, num_iterations=1000, tol=1e-10, start=None):
    """
    Estimate the dominant eigenvalue and eigenvector of A using power iteration:
    repeatedly apply A to a vector and renormalize; it converges toward the
    eigenvector for the largest-magnitude eigenvalue. The eigenvalue is read
    off with the Rayleigh quotient (v^T A v) / (v^T v).

    Stops when the residual ||Av - lambda*v|| <= tol * max(1, |lambda|).
    If that doesn't happen within `num_iterations`, a RuntimeWarning is
    issued and the best estimate so far is returned -- this happens when the
    two largest |eigenvalues| are (nearly) equal, e.g. +1 and -1.

    `start` is the initial vector; by default a fixed pseudo-random one, so
    results are reproducible but it is (almost surely) not orthogonal to the
    dominant eigenvector, which would stall the method.
    """
    A = as_square_matrix(A, "Power iteration")
    n = len(A)
    if num_iterations < 1:
        raise ValueError("num_iterations must be at least 1.")

    if start is None:
        rng = random.Random(0)
        start = [rng.uniform(-1.0, 1.0) for _ in range(n)]
    else:
        start = as_vector(start, "start")
        if len(start) != n:
            raise ValueError(f"start has {len(start)} entries but A is {n}x{n}.")
    v = _normalize([float(x) for x in start])

    lam = 0.0
    for _ in range(num_iterations):
        Av = mat_vec(A, v)
        Av_norm = norm(Av)
        if Av_norm == 0:
            return 0.0, v  # v is in the null space: eigenvalue 0

        # Rayleigh quotient (v is unit length)
        lam = sum(vi * wi for vi, wi in zip(v, Av, strict=True))
        residual = norm([wi - lam * vi for vi, wi in zip(v, Av, strict=True)])
        if residual <= tol * max(1.0, abs(lam)):
            return lam, v
        v = [x / Av_norm for x in Av]

    warnings.warn(
        f"power_iteration did not converge in {num_iterations} iterations "
        f"(residual {residual:.2e}); the two largest |eigenvalues| may be equal.",
        RuntimeWarning,
        stacklevel=2,
    )
    return lam, v


# ---------------------- TEST ----------------------
if __name__ == "__main__":

    def check(M):
        print_matrix(M, "Matrix")
        vals, vecs = eigen(M)
        print("Eigenvalues:", [round(v, 4) for v in vals])
        for lam, vec in zip(vals, vecs, strict=True):
            rounded = [round(x, 4) + 0.0 for x in vec]
            print(f"  eigenvector for {round(lam, 4)}:", rounded)
        if len(vals) < len(M):
            print("  -> defective: fewer independent eigenvectors than n")

        # Verify our (value, vector) pairs actually satisfy A v = lambda v
        ok = all(
            all(
                abs(a - lam * x) < 1e-6
                for a, x in zip(mat_vec(M, vec), vec, strict=True)
            )
            for lam, vec in zip(vals, vecs, strict=True)
        )
        print("A v == lambda v for all pairs:", ok)
        try:
            import numpy as np

            np_vals = sorted(round(float(v), 4) for v in np.linalg.eigvals(M))
            print("NumPy eigenvalues:", np_vals)
        except ImportError:
            print("NumPy is not installed. Skipping verification.")
        print()

    check([[4, 1], [2, 3]])  # 2x2, distinct
    check([[2, -1, 0], [-1, 2, -1], [0, -1, 2]])  # 3x3, distinct
    check([[2, 0, 0], [0, 2, 0], [0, 0, 3]])  # repeated, full eigenspace
    check([[2, 1], [0, 2]])  # repeated, defective

    B = [[2, -1, 0], [-1, 2, -1], [0, -1, 2]]
    print("Power iteration on B (dominant eigenvalue/eigenvector):")
    dom_val, dom_vec = power_iteration(B)
    print("Dominant eigenvalue:", round(dom_val, 4))
    print("Dominant eigenvector:", [round(x, 4) + 0.0 for x in dom_vec])
    try:
        import numpy as np

        dom_np = round(float(max(np.linalg.eigvals(B), key=abs)), 4)
        print("NumPy largest |eigenvalue|:", dom_np)
    except ImportError:
        pass

    # Complex-eigenvalue case should raise a clear error
    try:
        eigenvalues([[0, -1], [1, 0]])  # rotation matrix: eigenvalues are +-i
        print("ERROR: should have raised")
    except ValueError as e:
        print("\nRaised correctly:", e)
