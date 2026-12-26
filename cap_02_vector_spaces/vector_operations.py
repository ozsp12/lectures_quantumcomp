"""Standalone migration of linear_algebra_basics.ipynb."""

from pathlib import Path

def display(value):
    """Print notebook output or save generated figures under artifacts/."""
    if hasattr(value, "savefig"):
        folder = Path(__file__).resolve().parent / "artifacts"
        folder.mkdir(exist_ok=True)
        stem = Path(__file__).stem
        n = 1
        while (folder / f"{stem}_{n:03d}.png").exists():
            n += 1
        value.savefig(folder / f"{stem}_{n:03d}.png", bbox_inches="tight")
    elif hasattr(value, "data") and type(value).__name__ == "Markdown":
        print(value.data)
    elif value is not None:
        print(value)


def main():
    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    import numpy as np
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d import Axes3D

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    u = np.array([1, 2])
    v = np.array([3, 4])

    result = u + v
    print(result)

    # Purpose: Render the current mathematical object, circuit, or numerical result.
    # Plot vectors with specified figure size
    plt.figure(figsize=(10, 4))

    origin = np.zeros(2)

    plt.quiver(*origin, *u, color='r', angles='xy', scale_units='xy', scale=1, width=0.005, label='u')
    plt.quiver(*origin, *v, color='b', angles='xy', scale_units='xy', scale=1, width=0.005, label='v')
    plt.quiver(*origin, *result, color='g', angles='xy', scale_units='xy', scale=1, width=0.005, label='u + v')

    # Set limits
    plt.xlim(-1, 6)
    plt.ylim(-1, 6)

    # Labels and legend
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.axhline(0, color='black', linewidth=0.5)
    plt.axvline(0, color='black', linewidth=0.5)
    plt.grid(True, linestyle='--', linewidth=0.5)
    plt.legend()
    plt.title("Vector Addition: u, v, and u + v")

    # Show plot
    display(plt.show())

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    alpha = 3
    v = np.array([2, -1])

    result = alpha * v
    print(result)

    # Purpose: Render the current mathematical object, circuit, or numerical result.
    # Define scalar
    alpha = 3

    # Compute scaled vector
    scaled_u = alpha * u

    # Plot vectors with specified figure size
    plt.figure(figsize=(10, 4))

    origin = np.zeros(2)

    plt.quiver(*origin, *u, color='r', angles='xy', scale_units='xy', scale=1, width=0.01, label='u')
    plt.quiver(*origin, *scaled_u, color='g', angles='xy', scale_units='xy', scale=1, width=0.005, label=r'$\alpha u$')

    # Set limits
    plt.xlim(-1, 6)
    plt.ylim(-2, 7)

    # Labels and legend
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.axhline(0, color='black', linewidth=0.5)
    plt.axvline(0, color='black', linewidth=0.5)
    plt.grid(True, linestyle='--', linewidth=0.5)
    plt.legend()
    plt.title(r"Scalar Multiplication: u and $\alpha u$")

    # Show plot
    display(plt.show())

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    u = np.array([1, 2])
    v = np.array([3, 4])

    result = np.dot(u, v)
    print(result)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    u = np.array([1, 1, 0])
    v = np.array([0, 1, 2])

    cross_product = np.cross(u, v)
    print(result)

    # Purpose: Render the current mathematical object, circuit, or numerical result.
    # Create figure
    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection='3d')

    # Define origin
    origin = np.zeros(3)

    # Plot vectors
    ax.quiver(*origin, *u, color='r', label='u', arrow_length_ratio=0.1)
    ax.quiver(*origin, *v, color='b', label='v', arrow_length_ratio=0.1)
    ax.quiver(*origin, *cross_product, color='g', label=r'$u \times v$', arrow_length_ratio=0.1)

    # Add text annotations for vector coordinates
    ax.text(*u, f"({u[0]}, {u[1]}, {u[2]})", color='r', fontsize=10, verticalalignment='bottom')
    ax.text(*v, f"({v[0]}, {v[1]}, {v[2]})", color='b', fontsize=10, verticalalignment='bottom')
    ax.text(*cross_product, f"({cross_product[0]}, {cross_product[1]}, {cross_product[2]})", 
            color='g', fontsize=10, verticalalignment='bottom')

    # Set labels and limits
    ax.set_xlabel('X-axis')
    ax.set_ylabel('Y-axis')
    ax.set_zlabel('Z-axis')
    ax.set_xlim([-2, 2])
    ax.set_ylim([-2, 2])
    ax.set_zlim([-2, 2])
    ax.set_xticks([-2, -1, 0, 1, 2])
    ax.set_yticks([-2, -1, 0, 1, 2])
    ax.set_zticks([-2, -1, 0, 1, 2])
    ax.set_title('Cross Product of Vectors u and v')
    ax.legend()

    # Show plot
    display(plt.show())

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    v = np.array([3, 4])
    result = np.linalg.norm(v)
    print(result)

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    # Re-import necessary libraries after execution state reset
    import numpy as np
    import matplotlib.pyplot as plt

    # Define vector
    v = np.array([3, 4])
    origin = np.array([0, 0])  # Origin

    # Create figure
    plt.figure(figsize=(6, 6))

    # Plot vector v
    plt.quiver(*origin, *v, color='r', angles='xy', scale_units='xy', scale=1, width=0.02, label='v')

    # Plot projections on x and y axes
    plt.plot([0, v[0]], [v[1], v[1]], 'b--', label='Projection on x-axis')  # Horizontal projection
    plt.plot([v[0], v[0]], [0, v[1]], 'g--', label='Projection on y-axis')  # Vertical projection

    # Annotate vector and projections
    plt.text(v[0]/2, v[1]+0.3, f"||v|| = {np.linalg.norm(v)}", fontsize=12, color='r')
    plt.text(v[0]/2, -0.5, f"{v[0]}", fontsize=12, color='b')
    plt.text(-0.5, v[1]/2, f"{v[1]}", fontsize=12, color='g')

    # Set limits
    plt.xlim(-1, 5)
    plt.ylim(-1, 5)

    # Labels and grid
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.axhline(0, color='black', linewidth=0.5)
    plt.axvline(0, color='black', linewidth=0.5)
    plt.grid(True, linestyle='--', linewidth=0.5)
    plt.legend()
    plt.title("Vector and its Projections")

    # Show plot
    display(plt.show())

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.

    u = np.array([1, 2])
    v = np.array([-2, 1])

    result = np.dot(u, v)
    is_orthogonal = result == 0

    print(f"Dot product: {result}")
    print(f"Are the vectors orthogonal? {is_orthogonal}")

    # Purpose: Render the current mathematical object, circuit, or numerical result.
    # Define vectors
    u = np.array([1, 2])
    v = np.array([-2, 1])
    origin = np.array([0, 0])  # Origin

    # Create figure
    plt.figure(figsize=(6, 6))

    # Plot vectors
    plt.quiver(*origin, *u, color='r', angles='xy', scale_units='xy', scale=1, width=0.01, label='u')
    plt.quiver(*origin, *v, color='b', angles='xy', scale_units='xy', scale=1, width=0.01, label='v')

    # Annotate vectors
    plt.text(u[0] + 0.1, u[1], f"({u[0]}, {u[1]})", fontsize=12, color='r')
    plt.text(v[0] - 0.5, v[1], f"({v[0]}, {v[1]})", fontsize=12, color='b')

    # Set limits
    plt.xlim(-3, 3)
    plt.ylim(-3, 3)

    # Labels and grid
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.axhline(0, color='black', linewidth=0.5)
    plt.axvline(0, color='black', linewidth=0.5)
    plt.grid(True, linestyle='--', linewidth=0.5)
    plt.legend()
    plt.title("Orthogonal Vectors u and v")

    # Show plot
    display(plt.show())


if __name__ == "__main__":
    main()
