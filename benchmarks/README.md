# Benchmarks

This page compares the speed and accuracy of this library with NumPy.

The library is for learning. The benchmark shows the cost of pure Python.
It also shows when a result can be inaccurate.

<img src="../assets/benchmarks.svg" alt="Speed of linalg compared with NumPy, and accuracy on Hilbert matrices" width="100%">

The figure shows one benchmark run. To draw it again with the results from your computer:

```bash
python benchmarks/draw_benchmarks.py
```

**Contents:** [Run](#run-the-benchmark) · [Tests](#what-the-benchmark-tests) ·
[Tables](#how-to-read-the-tables) · [Results](#what-the-results-show) ·
[Add a test](#add-a-test) · [Exercises](#exercises) · [Sample](#sample-results)

## Run the benchmark

```bash
pip install -e ".[dev]"
python benchmarks/your_impl_vs_numpy.py
```

You can also use `make bench`.

Run the command in the project folder. The largest tests take most of the time.

For more stable results:

- Close other programs that use much processor time.
- Connect a laptop to power.
- Run the benchmark two or three times.
- Compare results from the same computer only.

## What the benchmark tests

| Group | Functions | Sizes |
|-------|-----------|-------|
| Multiplication | `matrix_multiply` | 10, 50, 100, 200 |
| Multiplication | `matrix_multiply_columns` | 10, 50, 100, 200 |
| Multiplication | `matrix_multiply_rows` | 10, 50, 100, 200 |
| Systems | `solve` | 10, 50, 100, 200 |
| Inverses | `inverse` | 10, 50, 100, 200 |
| Determinants | `determinant` | 3, 5, 7, 9 |
| Determinants | `determinant_elimination` | 3, 5, 7, 9 |
| Accuracy | `solve` with Hilbert matrices | 4, 6, 8, 10 |

For `solve` and `inverse`, the script adds `n` to each diagonal entry.
This makes the matrices well-conditioned.

For determinants, the script adds the identity matrix to a random matrix.

The Hilbert matrix entry in row `i`, column `j` is `1 / (i + j + 1)`.
Indexes start at zero. The correct solution is a vector of ones.

## Method

- **Time:** `timeit` selects the number of loops. It does this 5 times. We keep the fastest result.
- **Input:** Both sides get the same random matrix. A fixed seed makes it repeatable.
- **Conversion:** We do not measure the change from NumPy arrays to lists.
- **Validation:** Our time includes the input checks.
- **Agreement:** Each timed result must agree with NumPy. If it does not, the script stops.
- **Relative error:** `||ours - NumPy|| / ||NumPy||`

## How to read the tables

| Column | Meaning |
|--------|---------|
| `operation` | The function in this library |
| `n` | The matrix is `n × n` |
| `ours (ms)` | Best time for one call, in milliseconds |
| `NumPy (ms)` | Best NumPy time for the same input |
| `NumPy faster by` | Our time divided by the NumPy time |
| `rel. error` | Difference between our result and the NumPy result |

An error near `1e-16` is about the size of double-precision rounding.

The Hilbert table is different. It compares each solution with the correct
solution, not with NumPy. It does not measure time.

A small difference from NumPy does not prove that a result is correct.
Both results can have a similar error.

## What the results show

**1. The same complexity can give very different speeds.**
Both libraries need O(n³) work to multiply. NumPy uses compiled, optimized code. Our code runs each operation in the Python interpreter.

**2. You can see the complexity.**
For O(n³), a matrix of double size needs about 8 times more work. From n = 100 to 200, our times increase about 6 to 9 times.

**3. The algorithm is important.**
Cofactor expansion is O(n!). From n = 7 to 9, the work increases about 72 times. The measured time increased about 70 times. Elimination increased very little.

**4. The loop order can change the speed.**
At n = 200, the row view was the fastest. The column view was the slowest. At smaller sizes, the differences were small.

**5. A fast result is not always accurate.**
Hilbert matrices are ill-conditioned. A small input error can cause a large output error. You can lose about log10(condition number) of 16 digits. This also occurs with NumPy.

## What to use

| Situation | Recommendation |
|-----------|----------------|
| You want to learn an algorithm | Use this library. Read the source. |
| You need speed | Use NumPy. |
| You need an exact determinant of a small integer matrix | Use `determinant`. |
| You need a determinant of a larger matrix | Use `determinant_elimination`. |
| You need to solve `Ax = b` | Use a solve function, not an inverse. |

## Add a test

The function `row` checks two results. Then it measures both functions.

Add this code at the end of `main()` in `your_impl_vs_numpy.py`:

```python
from linalg.core.addition_subtraction import matrix_add

header("Matrix addition")
for n in (10, 100):
    A, B = rng.random((n, n)), rng.random((n, n))
    a, b = A.tolist(), B.tolist()
    row("matrix_add", n, lambda: matrix_add(a, b), lambda: A + B)
```

Keep the conversion with `tolist()` outside the measured function.

## Exercises

1. Estimate the time of `matrix_multiply` at n = 400. Then measure it.
2. Remove partial pivoting from `forward_elimination`. Then solve `[[1e-20, 1], [1, 1]]` with `b = [1, 2]` and `tol=0`. The correct answer is near `[1, 1]`.
3. Plot log(time) against log(n). The slope shows the measured exponent.

## Not measured

Memory use, addition, subtraction, eigenvalues, and power iteration.

## Problems and solutions

| Problem | Solution |
|---------|----------|
| `No module named 'numpy'` | Run `pip install -e ".[dev]"`. |
| `make` is not recognized | Run the Python command directly. |
| `disagrees with NumPy` | Examine the named function and matrix size. |
| Times change between runs | Stop other programs. Run again. |

## Sample results

These results come from one run on a single-core Linux x86_64 system.
Your times will be different. Compare ratios and growth, not milliseconds.

Python 3.12.3, NumPy 2.5.5, x86_64

### Matrix multiplication: three views

| operation | n | ours (ms) | NumPy (ms) | NumPy faster by | rel. error |
|---|---|---|---|---|---|
| matrix_multiply | 10 | 0.1194 | 0.0009 | 127x | 9.1e-17 |
| matrix_multiply_columns | 10 | 0.1278 | 0.0009 | 136x | 9.1e-17 |
| matrix_multiply_rows | 10 | 0.1239 | 0.0010 | 129x | 9.1e-17 |
| matrix_multiply | 50 | 5.9015 | 0.0045 | 1,309x | 1.0e-16 |
| matrix_multiply_columns | 50 | 6.6045 | 0.0046 | 1,437x | 1.0e-16 |
| matrix_multiply_rows | 50 | 6.1909 | 0.0045 | 1,364x | 1.0e-16 |
| matrix_multiply | 100 | 41.3714 | 0.0265 | 1,562x | 1.1e-16 |
| matrix_multiply_columns | 100 | 46.0387 | 0.0267 | 1,726x | 1.1e-16 |
| matrix_multiply_rows | 100 | 42.2623 | 0.0268 | 1,578x | 1.1e-16 |
| matrix_multiply | 200 | 306.5545 | 0.2442 | 1,255x | 9.5e-17 |
| matrix_multiply_columns | 200 | 356.6984 | 0.2418 | 1,475x | 9.5e-17 |
| matrix_multiply_rows | 200 | 301.8074 | 0.2358 | 1,280x | 9.5e-17 |

### Solve and inverse

| operation | n | ours (ms) | NumPy (ms) | NumPy faster by | rel. error |
|---|---|---|---|---|---|
| solve | 10 | 0.1357 | 0.0049 | 28x | 1.0e-16 |
| inverse | 10 | 0.1440 | 0.0055 | 26x | 2.3e-16 |
| solve | 50 | 4.1007 | 0.0174 | 236x | 3.0e-16 |
| inverse | 50 | 9.1515 | 0.0479 | 191x | 4.1e-16 |
| solve | 100 | 22.0469 | 0.0610 | 361x | 4.5e-16 |
| inverse | 100 | 66.6962 | 0.2251 | 296x | 5.0e-16 |
| solve | 200 | 143.8453 | 0.2685 | 536x | 8.4e-16 |
| inverse | 200 | 586.3189 | 1.3198 | 444x | 7.0e-16 |

### Determinant: O(n!) cofactor vs O(n³) elimination

| operation | n | ours (ms) | NumPy (ms) | NumPy faster by | rel. error |
|---|---|---|---|---|---|
| determinant | 3 | 0.0076 | 0.0023 | 3x | 1.1e-16 |
| determinant_elimination | 3 | 0.0096 | 0.0023 | 4x | 1.1e-16 |
| determinant | 5 | 0.0775 | 0.0025 | 31x | 3.3e-15 |
| determinant_elimination | 5 | 0.0215 | 0.0025 | 8x | 1.2e-15 |
| determinant | 7 | 2.8680 | 0.0028 | 1,039x | 4.3e-16 |
| determinant_elimination | 7 | 0.0384 | 0.0027 | 14x | 4.3e-16 |
| determinant | 9 | 205.1166 | 0.0029 | 69,688x | 2.8e-16 |
| determinant_elimination | 9 | 0.0617 | 0.0028 | 22x | 0.0e+00 |

### Accuracy on ill-conditioned (Hilbert) matrices

| n | condition number | our error | NumPy error |
|---|---|---|---|
| 4 | 1.6e+04 | 9.6e-14 | 3.4e-14 |
| 6 | 1.5e+07 | 1.9e-10 | 4.1e-11 |
| 8 | 1.5e+10 | 3.6e-08 | 6.7e-08 |
| 10 | 1.6e+13 | 8.2e-05 | 1.2e-05 |
