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

#=======================================================
# tangent matplotlib is litlle different

def plot_tangent(x, y, A, B, C, D):
    # Creating two graphs side by side
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    # Generating 2000 equally spaced X valuess
    # A larger number of points helps create a smoother curve
    x_curve = np.linspace(min(x), max(x), 2000)

    # Calculating the angle for each X value
    # The tangent function is defined as A * tan(Bx + C) + D
    angle_curve = B * x_curve + C

    # Calculating the corresponding Y values
    y_curve = A * np.tan(angle_curve) + D

    # Avoiding incorrect connections near vertical asymptotes
    # When cosine approaches zero, tangent grows significantly
    # Replacing these values with NaN creates gaps in the plotted curve
    y_curve[np.abs(np.cos(angle_curve)) < 0.05] = np.nan

    # Calculating the minimum and maximum angles
    # This allows us to identify all asymptotes inside the X interval
    angle_min = min(B * min(x) + C, B * max(x) + C)
    angle_max = max(B * min(x) + C, B * max(x) + C)

    # Finding the integer values of k that produce asymptotes
    # The tangent function has asymptotes at pi/2 + k*pi
    k_min = int(np.ceil((angle_min - np.pi / 2) / np.pi))
    k_max = int(np.floor((angle_max - np.pi / 2) / np.pi))

    # Creating a list to store the calculated asymptotes
    asymptotes = []

    # Calculating each vertical asymptote inside the interval
    for k in range(k_min, k_max + 1):
        asymptote = (np.pi / 2 - C + k * np.pi) / B
        asymptotes.append(asymptote)

    # Graph 1 - Tangent Function
    # Plotting the smooth tangent curve
    ax1.plot(x_curve, y_curve, color="blue", label="Tangent Function")

    # Drawing the vertical asymptotes
    for asymptote in asymptotes:
        ax1.axvline(
            asymptote,
            color="red",
            linestyle="--",
            label="Vertical Asymptote" if asymptote == asymptotes[0] else None
        )

    # Configuring the first graph
    ax1.set_title("Tangent Function")
    ax1.set_xlabel("x")
    ax1.set_ylabel("f(x)")
    ax1.grid(True)
    ax1.legend()

    # Graph 2 - Important Points
    # Displaying the same curve with lower opacity
    ax2.plot(
        x_curve,
        y_curve,
        color="blue",
        alpha=0.5,
        label="Tangent Curve"
    )

    # Highlighting the points entered by the user
    ax2.scatter(
        x,
        y,
        color="red",
        zorder=3,
        label="User Points"
    )

    # Displaying the vertical asymptotes in the second graph
    for asymptote in asymptotes:
        ax2.axvline(
            asymptote,
            color="red",
            linestyle="--",
            alpha=0.6
        )

    # Configuring the second graph
    ax2.set_title("Important Points")
    ax2.set_xlabel("x")
    ax2.set_ylabel("f(x)")
    ax2.grid(True)
    ax2.legend()

    # Adjusting the spacing between the graphs
    plt.tight_layout()

    # Displaying the final figure
    plt.show()
 
 #=======================================================
 #inverse trigonometric functions


def plot_cosecant(x, y, A, B, C, D):
    # Creating two graphs side by side
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    # Generating a smooth curve
    x_curve = np.linspace(min(x), max(x), 2000)

    # Calculating the angle for each X value
    angle_curve = B * x_curve + C

    # Calculating the cosecant curve
    y_curve = A * (1 / np.sin(angle_curve)) + D

    # Avoiding incorrect connections near vertical asymptotes
    # When sine approaches zero, cosecant becomes undefined
    y_curve[np.abs(np.sin(angle_curve)) < 0.05] = np.nan

    # Calculating the angle interval
    angle_min = min(B * min(x) + C, B * max(x) + C)
    angle_max = max(B * min(x) + C, B * max(x) + C)

    # Finding the asymptotes inside the X interval
    # Cosecant asymptotes occur when sin(angle) = 0
    # Therefore, angle = k * pi
    k_min = int(np.ceil(angle_min / np.pi))
    k_max = int(np.floor(angle_max / np.pi))

    # Creating a list to store the asymptotes
    asymptotes = []

    # Calculating each vertical asymptote
    for k in range(k_min, k_max + 1):
        asymptote = (k * np.pi - C) / B
        asymptotes.append(asymptote)

    # Graph 1 - Cosecant Function
    ax1.plot(x_curve, y_curve, color="blue", label="Cosecant Function")

    # Drawing the vertical asymptotes
    for asymptote in asymptotes:
        ax1.axvline(
            asymptote,
            color="red",
            linestyle="--",
            label="Vertical Asymptote" if asymptote == asymptotes[0] else None
        )

    ax1.set_title("Cosecant Function")
    ax1.set_xlabel("x")
    ax1.set_ylabel("f(x)")
    ax1.grid(True)
    ax1.legend()

    # Graph 2 - Important Points
    ax2.plot(
        x_curve,
        y_curve,
        color="blue",
        alpha=0.5,
        label="Cosecant Curve"
    )

    # Highlighting the points entered by the user
    ax2.scatter(x, y, color="red", zorder=3, label="User Points")

    # Drawing the vertical asymptotes
    for asymptote in asymptotes:
        ax2.axvline(
            asymptote,
            color="red",
            linestyle="--",
            alpha=0.6
        )

    ax2.set_title("Important Points")
    ax2.set_xlabel("x")
    ax2.set_ylabel("f(x)")
    ax2.grid(True)
    ax2.legend()

    # Adjusting the spacing between the graphs
    plt.tight_layout()

    # Displaying the final figure
    plt.show()

def plot_secant(x, y, A, B, C, D):
    # Creating two graphs side by side
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    # Generating a smooth curve
    x_curve = np.linspace(min(x), max(x), 2000)

    # Calculating the angle for each X value
    angle_curve = B * x_curve + C

    # Calculating the secant curve
    y_curve = A * (1 / np.cos(angle_curve)) + D

    # Avoiding incorrect connections near vertical asymptotes
    # When cosine approaches zero, secant becomes undefined
    y_curve[np.abs(np.cos(angle_curve)) < 0.05] = np.nan

    # Calculating the angle interval
    angle_min = min(B * min(x) + C, B * max(x) + C)
    angle_max = max(B * min(x) + C, B * max(x) + C)

    # Finding the asymptotes inside the X interval
    # Secant asymptotes occur when cos(angle) = 0
    # Therefore, angle = pi/2 + k*pi
    k_min = int(np.ceil((angle_min - np.pi / 2) / np.pi))
    k_max = int(np.floor((angle_max - np.pi / 2) / np.pi))

    # Creating a list to store the asymptotes
    asymptotes = []

    # Calculating each vertical asymptote
    for k in range(k_min, k_max + 1):
        asymptote = (np.pi / 2 + k * np.pi - C) / B
        asymptotes.append(asymptote)

    # Graph 1 - Secant Function
    ax1.plot(x_curve, y_curve, color="blue", label="Secant Function")

    # Drawing the vertical asymptotes
    for asymptote in asymptotes:
        ax1.axvline(
            asymptote,
            color="red",
            linestyle="--",
            label="Vertical Asymptote" if asymptote == asymptotes[0] else None
        )

    ax1.set_title("Secant Function")
    ax1.set_xlabel("x")
    ax1.set_ylabel("f(x)")
    ax1.grid(True)
    ax1.legend()

    # Graph 2 - Important Points
    ax2.plot(
        x_curve,
        y_curve,
        color="blue",
        alpha=0.5,
        label="Secant Curve"
    )

    # Highlighting the points entered by the user
    ax2.scatter(x, y, color="red", zorder=3, label="User Points")

    # Drawing the vertical asymptotes
    for asymptote in asymptotes:
        ax2.axvline(
            asymptote,
            color="red",
            linestyle="--",
            alpha=0.6
        )

    ax2.set_title("Important Points")
    ax2.set_xlabel("x")
    ax2.set_ylabel("f(x)")
    ax2.grid(True)
    ax2.legend()

    # Adjusting the spacing between the graphs
    plt.tight_layout()

    # Displaying the final figure
    plt.show()

def plot_cotangent(x, y, A, B, C, D):
    # Creating two graphs side by side
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    # Generating a smooth curve
    x_curve = np.linspace(min(x), max(x), 2000)

    # Calculating the angle for each X value
    angle_curve = B * x_curve + C

    # Calculating the cotangent curve
    y_curve = A * (np.cos(angle_curve) / np.sin(angle_curve)) + D

    # Avoiding incorrect connections near vertical asymptotes
    y_curve[np.abs(np.sin(angle_curve)) < 0.05] = np.nan

    # Calculating the angle interval
    angle_min = min(B * min(x) + C, B * max(x) + C)
    angle_max = max(B * min(x) + C, B * max(x) + C)

    # Finding the asymptotes inside the X interval
    # Cotangent asymptotes occur when sin(angle) = 0
    # Therefore, angle = k * pi
    k_min = int(np.ceil(angle_min / np.pi))
    k_max = int(np.floor(angle_max / np.pi))

    # Creating a list to store the asymptotes
    asymptotes = []

    # Calculating each vertical asymptote
    for k in range(k_min, k_max + 1):
        asymptote = (k * np.pi - C) / B
        asymptotes.append(asymptote)

    # Graph 1 - Cotangent Function
    ax1.plot(x_curve, y_curve, color="blue", label="Cotangent Function")

    # Drawing the vertical asymptotes
    for asymptote in asymptotes:
        ax1.axvline(asymptote, color="red", linestyle="--",
                    label="Vertical Asymptote" if asymptote == asymptotes[0] else None)

    ax1.set_title("Cotangent Function")
    ax1.set_xlabel("x")
    ax1.set_ylabel("f(x)")
    ax1.grid(True)
    ax1.legend()

    # Graph 2 - Important Points
    ax2.plot(x_curve, y_curve, color="blue", alpha=0.5,
             label="Cotangent Curve")

    ax2.scatter(x, y, color="red", zorder=3, label="User Points")

    # Drawing the vertical asymptotes
    for asymptote in asymptotes:
        ax2.axvline(asymptote, color="red", linestyle="--", alpha=0.6)

    ax2.set_title("Important Points")
    ax2.set_xlabel("x")
    ax2.set_ylabel("f(x)")
    ax2.grid(True)
    ax2.legend()

    plt.tight_layout()
    plt.show()
