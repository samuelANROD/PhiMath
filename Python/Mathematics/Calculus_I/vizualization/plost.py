#here I am importing libraries
import matplotlib
matplotlib.use("QtAgg")

import matplotlib.pyplot as plt
import numpy as np

#=========================================================
#linear and quadratic
#quadratic have curve 

def plot_linear_intercepts(x, y, x_intercept, y_intercept):
    fig, (ax1, ax2) = plt.subplots(1, 2)
    ax1.plot(x, y)
    ax1.set_title("Linear Function")
    ax1.set_xlabel("x")
    ax1.set_ylabel("f(x)")
    ax1.grid(True)

    ax2.plot(
        [x_intercept[0], y_intercept[0]],
        [x_intercept[1], y_intercept[1]]
    )
    ax2.scatter(*x_intercept)
    ax2.scatter(*y_intercept)
    ax2.set_title("Linear - Important Points")
    ax2.set_xlabel("x")
    ax2.set_ylabel("f(x)")
    ax2.grid(True)

    plt.show()


def plot_quadratic(a, b, c, x, y, roots, y_intercept, vertex):
    fig, (ax1, ax2) = plt.subplots(1, 2)

    ax1.plot(x, y)
    ax1.set_title("Quadratic Function")
    ax1.set_xlabel("x")
    ax1.set_ylabel("f(x)")
    ax1.grid(True)

    vertex_type, vertex_point = vertex

    x_curve = np.linspace(vertex_point[0] - 10, vertex_point[0] + 10, 200)
    y_curve = a * x_curve**2 + b * x_curve + c

    ax2.plot(x_curve, y_curve)
    ax2.set_title("Quadratic - Important Points")
    ax2.set_xlabel("x")
    ax2.set_ylabel("f(x)")
    ax2.grid(True)

    if roots is not None:
        for root in roots:
            ax2.scatter(root, 0)

    ax2.scatter(*y_intercept)
    ax2.scatter(*vertex_point)

    plt.tight_layout()
    plt.show()


#=========================================================
#Here is the Matplotlib configuration for exponential and logarithmic plots.
#The graphs don't have any curvature yet.

def plot_exponential(x, y, y_intercept, asymptote):
    fig, (ax1, ax2) = plt.subplots(1, 2)

    ax1.plot(x, y)
    ax1.set_title("Exponential Function")
    ax1.set_xlabel("x")
    ax1.set_ylabel("f(x)")
    ax1.grid(True)

    ax2.plot(x, y)
    ax2.set_title("Exponential - Important Points")
    ax2.set_xlabel("x")
    ax2.set_ylabel("f(x)")
    ax2.grid(True)

    ax2.scatter(*y_intercept)

    if asymptote is not None:
        ax2.axhline(y=asymptote)

    plt.tight_layout()
    plt.show()

def plot_logarithmic(x, y, x_intercept, base, asymptote):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Graph 1 
    ax1.plot(x, y, label=f"log base {base}")
    ax1.axvline(x=asymptote, color="red", linestyle="--",
                label="Vertical asymptote")

    ax1.scatter(x_intercept[0], x_intercept[1],
                color="green", label="X-intercept")

    ax1.set_title("Logarithmic Function")
    ax1.set_xlabel("x")
    ax1.set_ylabel("f(x)")
    ax1.grid(True)
    ax1.legend()

    # Graph 2 
    ax2.axis("off")
    ax2.set_title("Function Properties")

    properties = (
        f"Base: {base}\n\n"
        f"X-intercept: {x_intercept}\n\n"
        f"Vertical asymptote: x = {asymptote}\n\n"
        f"Domain: x > 0\n\n"
        f"Range: (-∞, +∞)\n\n"
        f"Behavior: {'Increasing' if base > 1 else 'Decreasing'}"
    )

    ax2.text(
        0.1, 0.85, properties,
        fontsize=12,
        verticalalignment="top",
        transform=ax2.transAxes
    )

    plt.tight_layout()
    plt.show()

#=========================================================
#The Matplotlib plots for trigonometry will go here.

def plot_sine(x, y, A, B, C, D):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    # Generating a smooth curve
    x_curve = np.linspace(min(x), max(x), 500)
    y_curve = A * np.sin(B * x_curve + C) + D

    # Graph 1 - Sine Function
    ax1.plot(x_curve, y_curve, color="blue", label="Sine Function")

    ax1.axhline(D, color="gray", linestyle="--", label="Midline")
    ax1.axhline(D + abs(A), color="red", linestyle=":", label="Maximum")
    ax1.axhline(D - abs(A), color="green", linestyle=":", label="Minimum")

    ax1.set_title("Sine Function")
    ax1.set_xlabel("x")
    ax1.set_ylabel("f(x)")
    ax1.grid(True)
    ax1.legend()

    # Graph 2 - Important Points
    ax2.plot(x_curve, y_curve, color="blue", alpha=0.5, label="Sine Curve")

    ax2.scatter(x, y, color="red", zorder=3, label="User Points")

    ax2.set_title("Important Points")
    ax2.set_xlabel("x")
    ax2.set_ylabel("f(x)")
    ax2.grid(True)
    ax2.legend()

    plt.tight_layout()
    plt.show()

def plot_cos(x, y, A, B, C, D):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    # Generating a smooth curve
    x_curve = np.linspace(min(x), max(x), 500)
    y_curve = A * np.cos(B * x_curve + C) + D

    # Graph 1 - cosine Function
    ax1.plot(x_curve, y_curve, color="blue", label="Cosine Function")

    ax1.axhline(D, color="gray", linestyle="--", label="Midline")
    ax1.axhline(D + abs(A), color="red", linestyle=":", label="Maximum")
    ax1.axhline(D - abs(A), color="green", linestyle=":", label="Minimum")

    ax1.set_title("Cos Function")
    ax1.set_xlabel("x")
    ax1.set_ylabel("f(x)")
    ax1.grid(True)
    ax1.legend()

    # Graph 2 - Important Points
    ax2.plot(x_curve, y_curve, color="blue", alpha=0.5, label="Cosine Curve")

    ax2.scatter(x, y, color="red", zorder=3, label="User Points")

    ax2.set_title("Important Points")
    ax2.set_xlabel("x")
    ax2.set_ylabel("f(x)")
    ax2.grid(True)
    ax2.legend()

    plt.tight_layout()
    plt.show()