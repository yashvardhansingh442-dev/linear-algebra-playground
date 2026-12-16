# Benchmarks

How fast and how accurate is the from-scratch code compared with NumPy?

```bash
pip install -e ".[dev]"
make bench        # or: python benchmarks/your_impl_vs_numpy.py
```

## How we measure

- **Timing:** `timeit` picks the loop count, repeats 5 times, and we keep the fastest. Slower runs are mostly other programs interrupting.
- **Same input:** both sides get the same seeded random matrix. Ours takes lists, NumPy takes arrays, and the conversion is not timed. Our time does include input validation.
- **Correctness first:** a speed result is printed only if both answers agree (relative error below `1e-8`).
- **Relative error:** `||ours - NumPy|| / ||NumPy||`.

## What to look for

**1. Same Big-O, very different speed.** Both multiply in O(n³). NumPy runs compiled, vectorized BLAS with cache blocking; we run the Python interpreter for every scalar operation.

**2. Check the complexity yourself.** Doubling n should cost about 2³ = 8 times more for multiplication, solve and inverse. From 100 to 200 our times grow by roughly 8 to 11 times.

**3. The algorithm matters more than the language.** Cofactor expansion is O(n!). Going from n = 7 to n = 9 means 8 × 9 = 72 times more work in theory, and about 80 times in the results below. Elimination barely moves.

**4. Loop order matters.** The row view walks along rows of B, while the column view jumps between rows. At n = 200 the row view was fastest and the column view slowest here. At smaller n the differences are mostly noise.

**5. Fast is not the same as accurate.** Hilbert matrices are ill-conditioned. Rule of thumb: you lose about log10(condition number) of your roughly 16 digits. NumPy loses them too, because the problem itself is sensitive.

## Try it

1. Predict the time of `matrix_multiply` at n = 400, then measure it.
2. Remove partial pivoting from `forward_elimination` and compare the Hilbert errors, then try `[[1e-20, 1], [1, 1]]`.
3. Fit a line to log(time) against log(n). The slope is the measured exponent.

## Not covered

Memory use, addition/subtraction, eigenvalues and power iteration.

## Sample results

One run on a single-core x86_64 Linux sandbox. Your times will differ; compare ratios and growth, not milliseconds.

Python 3.12.3, NumPy 2.5.4, x86_64

### Matrix multiplication: three views

| operation | n | ours (ms) | NumPy (ms) | NumPy faster by | rel. error |
|---|---|---|---|---|---|
| matrix_multiply | 10 | 0.0926 | 0.0007 | 139x | 9.1e-17 |
| matrix_multiply_columns | 10 | 0.1272 | 0.0008 | 153x | 9.1e-17 |
| matrix_multiply_rows | 10 | 0.1211 | 0.0009 | 140x | 9.1e-17 |
| matrix_multiply | 50 | 5.6566 | 0.0050 | 1,142x | 1.0e-16 |
| matrix_multiply_columns | 50 | 5.6390 | 0.0057 | 991x | 1.0e-16 |
| matrix_multiply_rows | 50 | 5.9182 | 0.0058 | 1,020x | 1.0e-16 |
| matrix_multiply | 100 | 38.5071 | 0.0318 | 1,211x | 1.1e-16 |
| matrix_multiply_columns | 100 | 35.7629 | 0.0367 | 975x | 1.1e-16 |
| matrix_multiply_rows | 100 | 38.5434 | 0.0360 | 1,072x | 1.1e-16 |
| matrix_multiply | 200 | 307.8850 | 0.2797 | 1,101x | 9.5e-17 |
| matrix_multiply_columns | 200 | 392.2323 | 0.3059 | 1,282x | 9.5e-17 |
| matrix_multiply_rows | 200 | 296.1184 | 0.2428 | 1,220x | 9.5e-17 |

### Solve and inverse

| operation | n | ours (ms) | NumPy (ms) | NumPy faster by | rel. error |
|---|---|---|---|---|---|
| solve | 10 | 0.0867 | 0.0039 | 22x | 1.0e-16 |
| inverse | 10 | 0.1359 | 0.0055 | 25x | 2.3e-16 |
| solve | 50 | 3.0220 | 0.0185 | 164x | 3.0e-16 |
| inverse | 50 | 10.0934 | 0.0493 | 205x | 4.1e-16 |
| solve | 100 | 18.2165 | 0.0575 | 317x | 4.5e-16 |
| inverse | 100 | 82.0558 | 0.2262 | 363x | 5.0e-16 |
| solve | 200 | 181.1728 | 0.2902 | 624x | 8.4e-16 |
| inverse | 200 | 703.4828 | 1.2007 | 586x | 7.0e-16 |

### Determinant: O(n!) cofactor vs O(n^3) elimination

| operation | n | ours (ms) | NumPy (ms) | NumPy faster by | rel. error |
|---|---|---|---|---|---|
| determinant | 3 | 0.0071 | 0.0021 | 3x | 1.1e-16 |
| determinant_elimination | 3 | 0.0095 | 0.0019 | 5x | 1.1e-16 |
| determinant | 5 | 0.0713 | 0.0018 | 40x | 3.3e-15 |
| determinant_elimination | 5 | 0.0193 | 0.0022 | 9x | 1.2e-15 |
| determinant | 7 | 2.2949 | 0.0025 | 901x | 4.3e-16 |
| determinant_elimination | 7 | 0.0271 | 0.0023 | 12x | 4.3e-16 |
| determinant | 9 | 182.2025 | 0.0024 | 75,030x | 2.8e-16 |
| determinant_elimination | 9 | 0.0577 | 0.0031 | 19x | 0.0e+00 |

### Accuracy on ill-conditioned (Hilbert) matrices

| n | condition number | our error | NumPy error |
|---|---|---|---|
| 4 | 1.6e+04 | 9.6e-14 | 3.4e-14 |
| 6 | 1.5e+07 | 1.9e-10 | 4.1e-11 |
| 8 | 1.5e+10 | 3.6e-08 | 6.7e-08 |
| 10 | 1.6e+13 | 8.2e-05 | 1.2e-05 |
