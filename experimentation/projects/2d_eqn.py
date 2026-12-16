
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor
)

# ==========================================
# 1. MATHEMATICAL VARIABLES
# ==========================================

x, y = sp.symbols("x y")

transformations = standard_transformations + (
    implicit_multiplication_application,
    convert_xor
)

# ==========================================
# 2. PROGRAM INTRODUCTION
# ==========================================

print("\n" + "=" * 45)
print("       UNIVERSAL 2D EQUATION PLOTTER")
print("=" * 45)

print("\nSupported notation:")
print("  2x + 3y = 7")
print("  x^2 + y^2 = 25")
print("  3xy = 10")
print("  sin(x) = y")
print("  2(x + y) = 8")

# ==========================================
# 3. GET EQUATIONS FROM USER
# ==========================================

equations = []
parsed = []

while True:

    try:
        n = int(input("\nHow many equations do you want to plot? "))

        if n > 0:
            break

        print("Enter at least one equation.")

    except ValueError:
        print("Please enter a valid number.")

print("\nEnter your equations:")

for i in range(n):

    while True:

        equation = input(f"Equation {i + 1}: ").strip()

        try:

            if "=" not in equation:
                raise ValueError("Equation must contain '='.")

            left, right = equation.split("=", 1)

            left_expr = parse_expr(
                left,
                local_dict={"x": x, "y": y},
                transformations=transformations
            )

            right_expr = parse_expr(
                right,
                local_dict={"x": x, "y": y},
                transformations=transformations
            )

            expression = sp.simplify(left_expr - right_expr)

            if not expression.free_symbols.issubset({x, y}):
                raise ValueError("Only x and y are supported.")

            equations.append(equation)
            parsed.append(expression)

            break

        except Exception as error:

            print("\nInvalid equation. Try again.")
            print("Reason:", error)

# ==========================================
# 4. GET GRAPH BOUNDARIES
# ==========================================

print("\n" + "=" * 45)
print("             GRAPH SETTINGS")
print("=" * 45)

def get_number(message, default):

    value = input(f"{message} [{default}]: ").strip()

    if not value:
        return default

    try:
        return float(value)

    except ValueError:
        print("Invalid value. Using default:", default)
        return default


xmin = get_number("Minimum X", -10)
xmax = get_number("Maximum X", 10)
ymin = get_number("Minimum Y", -10)
ymax = get_number("Maximum Y", 10)

if xmin >= xmax or ymin >= ymax:
    raise ValueError("Minimum must be smaller than maximum.")

# ==========================================
# 5. COLOR SETTINGS
# ==========================================

print("\n" + "=" * 45)
print("             COLOR SETTINGS")
print("=" * 45)

print("\nExamples:")
print("red, blue, green, purple")
print("#FF5733, #00AEEF, #9C27B0")
print("Press ENTER for automatic colors.")

auto_colors = plt.get_cmap("turbo", n)

colors = []

for i in range(n):

    while True:

        color = input(
            f"\nColor for Equation {i + 1}: "
        ).strip()

        if color == "":
            colors.append(auto_colors(i))
            break

        if mcolors.is_color_like(color):
            colors.append(color)
            break

        print("Invalid color! Try again.")

# ==========================================
# 6. FIND COMMON SOLUTIONS
# ==========================================

print("\n" + "=" * 45)
print("              SOLUTIONS")
print("=" * 45)

solutions = []

try:

    solutions = sp.solve(
        parsed,
        (x, y),
        dict=True
    )

    if solutions:

        print("\nPossible common solutions:")

        for solution in solutions:
            print(solution)

    else:

        print("\nNo common solution found by the symbolic solver.")

except Exception as error:

    print("\nSymbolic solver could not solve this system.")
    print("Reason:", error)

# ==========================================
# 7. CREATE COORDINATE GRID
# ==========================================

X, Y = np.meshgrid(
    np.linspace(xmin, xmax, 600),
    np.linspace(ymin, ymax, 600)
)

# ==========================================
# 8. PLOT EQUATIONS
# ==========================================

plt.figure(figsize=(12, 8))

for i, expression in enumerate(parsed):

    function = sp.lambdify(
        (x, y),
        expression,
        modules="numpy"
    )

    try:

        Z = np.asarray(function(X, Y))

        if Z.ndim == 0:
            Z = np.full_like(X, Z, dtype=float)

        Z = np.real(Z).astype(float)

        Z[~np.isfinite(Z)] = np.nan

        plt.contour(
            X,
            Y,
            Z,
            levels=[0],
            colors=[colors[i]],
            linewidths=2.5
        )

    except Exception as error:

        print(f"Could not plot equation {i + 1}: {error}")

# ==========================================
# 9. PLOT COMMON INTERSECTION POINTS
# ==========================================

for solution in solutions:

    if x in solution and y in solution:

        try:

            sx = complex(solution[x].evalf())
            sy = complex(solution[y].evalf())

            if abs(sx.imag) < 1e-9 and abs(sy.imag) < 1e-9:

                sx = sx.real
                sy = sy.real

                if xmin <= sx <= xmax and ymin <= sy <= ymax:

                    plt.scatter(
                        sx,
                        sy,
                        color="black",
                        edgecolors="white",
                        s=110,
                        zorder=5
                    )

                    plt.annotate(
                        f"({sx:.2f}, {sy:.2f})",
                        (sx, sy),
                        xytext=(9, 9),
                        textcoords="offset points",
                        fontsize=10,
                        fontweight="bold"
                    )

        except Exception:
            pass

# ==========================================
# 10. GRAPH CUSTOMIZATION
# ==========================================

plt.xlim(xmin, xmax)
plt.ylim(ymin, ymax)

plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)

plt.grid(
    True,
    linestyle="--",
    alpha=0.35
)

plt.xlabel("X Axis", fontsize=12)
plt.ylabel("Y Axis", fontsize=12)

plt.title(
    "Universal 2D Equation Plotter",
    fontsize=16,
    fontweight="bold"
)

# ==========================================
# 11. EQUATION LEGEND
# ==========================================

for i in range(n):

    plt.plot(
        [],
        [],
        color=colors[i],
        linewidth=2.5,
        label=equations[i]
    )

plt.legend(
    loc="best",
    fontsize=10,
    framealpha=0.9
)

plt.tight_layout()

# ==========================================
# 12. DISPLAY GRAPH
# ==========================================

plt.show()

print("\nGraph generated successfully!")
