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
    import numpy as np

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    A = np.array([[1, 2], [3, 4]])
    B = np.array([[5, 6], [7, 8]])

    result = A + B
    print(result)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    alpha = 2
    A = np.array([[1, 2], [3, 4]])

    result = alpha * A
    print(result)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    A = np.array([[1, 2], [3, 4]])
    v = np.array([5, 6])

    result = np.dot(A, v)
    print(result)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Define a general n x m matrix A and an m-dimensional vector v
    A = np.array([[1, 2], [3, 4]])  # 2x2 matrix
    v = np.array([5, 6])  # 2-dimensional vector

    # Compute matrix-vector multiplication
    result = np.dot(A, v)

    print("Matrix A:\n", A)
    print("Vector v:\n", v)
    print("Result A * v:\n", result)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Define two matrices A (2x2) and B (2x2)
    A = np.array([[1, 2], [3, 4]])
    B = np.array([[5, 6], [7, 8]])

    # Compute matrix multiplication
    result = np.dot(A, B)

    print("Matrix A:\n", A)
    print("Matrix B:\n", B)
    print("Result A * B:\n", result)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Define matrix A
    A = np.array([[1, 2], [3, 4]])

    # Compute transpose
    result = A.T

    print("Matrix A:\n", A)
    print("Transpose A^T:\n", result)

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    import numpy as np

    # Define matrix A
    A = np.array([[3, 8], [4, 6]])

    # Compute determinant
    result = np.linalg.det(A)

    print("Matrix A:\n", A)
    print("Determinant det(A):", result)

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    import numpy as np

    # Define a 3x3 matrix
    A = np.array([[2, 3, 1],
                  [4, 5, 6],
                  [7, 8, 9]])

    # Compute determinant
    det_A = np.linalg.det(A)

    # Print results
    print("Matrix A:\n", A)
    print("Determinant det(A):", det_A)

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    import numpy as np

    # Define matrix A
    A = np.array([[3, 8], [4, 6]])

    # Compute inverse
    result = np.linalg.inv(A)

    print("Matrix A:\n", A)
    print("Inverse A^-1:\n", result)

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    import numpy as np

    # Define matrix A and vector b
    A = np.array([[2, 1], [1, 3]])
    b = np.array([5, 7])

    # Compute determinant of A
    det_A = np.linalg.det(A)

    # Compute solutions using Cramer's Rule
    x = [np.linalg.det(np.column_stack([b if i == j else A[:, j] for j in range(A.shape[1])])) / det_A
         for i in range(A.shape[1])]

    print("Solution vector x:", x)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    display(A@x)

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    import numpy as np

    # Define matrix A
    A = np.array([[4, 7], [2, 6]])

    # Compute inverse
    result = np.linalg.inv(A)

    print("Matrix A:\n", A)
    print("Inverse $A^{-1}$:\n", result)

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    import numpy as np

    # Define an upper triangular matrix A
    A = np.array([[2, 1, 0], 
                  [0, 3, 4], 
                  [0, 0, 5]])

    # Compute determinant using product of diagonal elements
    result = np.prod(np.diag(A))

    print("Matrix A:\n", A)
    print("Determinant det(A):", result)

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    import numpy as np
    from numpy.linalg import matrix_rank

    # Define matrix A
    A = np.array([[1, 2, 3], 
                  [4, 5, 6], 
                  [7, 8, 9]])

    # Compute rank
    rank = matrix_rank(A)

    # Compute nullity using the Rank-Nullity Theorem
    nullity = A.shape[1] - rank

    print("Matrix A:\n", A)
    print("Rank of A:", rank)
    print("Nullity of A:", nullity)

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    import numpy as np

    # Define two matrices A and B
    A = np.array([[1, 2], [3, 4]])
    B = np.array([[5, 6], [7, 8]])

    # Compute Hadamard (elementwise) product
    result = np.multiply(A, B)

    print("Matrix A:\n", A)
    print("Matrix B:\n", B)
    print("Hadamard Product A ∘ B:\n", result)

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    import numpy as np

    # Define vectors u and v
    u = np.array([1, 2])
    v = np.array([3, 4, 5])

    # Compute outer product
    result = np.outer(u, v)

    print("Vector u:\n", u)
    print("Vector v:\n", v)
    print("Outer Product u ⊗ v:\n", result)

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    import numpy as np

    # Define matrix A
    A = np.array([[1, 2], [3, 4]])

    # Compute Frobenius norm
    result = np.linalg.norm(A, 'fro')

    print("Matrix A:\n", A)
    print("Frobenius Norm ||A||_F:", result)

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    import numpy as np

    # Define matrix A and vector x
    A = np.array([[1, 2], [3, 4]])
    x = np.array([1, 1])

    # Compute left-hand side ||Ax||
    left = np.linalg.norm(np.dot(A, x))

    # Compute right-hand side ||A|| * ||x||
    right = np.linalg.norm(A) * np.linalg.norm(x)

    # Check inequality
    inequality_holds = left <= right

    print("Matrix A:\n", A)
    print("Vector x:\n", x)
    print("||Ax||:", left)
    print("||A|| * ||x||:", right)
    print("Inequality holds:", inequality_holds)

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    import numpy as np

    # Define matrix A
    A = np.array([[1, 2], [3, 4]])

    # Compute matrix trace
    result = np.trace(A)

    print("Matrix A:\n", A)
    print("Trace Tr(A):", result)

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    import numpy as np

    # Define matrices A and B
    A = np.array([[1, 2], [3, 4]])
    B = np.array([[5, 6], [7, 8]])

    # Compute trace of AB and BA
    trace1 = np.trace(np.dot(A, B))
    trace2 = np.trace(np.dot(B, A))

    # Verify equality
    equality_holds = trace1 == trace2

    print("Matrix A:\n", A)
    print("Matrix B:\n", B)
    print("Tr(AB):", trace1)
    print("Tr(BA):", trace2)
    print("Equality holds:", equality_holds)

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    import numpy as np

    # Define submatrices (2x2 each)
    A = np.array([[1, 2], [3, 4]])
    B = np.array([[5, 6], [7, 8]])
    C = np.array([[9, 10], [11, 12]])
    D = np.array([[13, 14], [15, 16]])

    E = np.array([[17, 18], [19, 20]])
    F = np.array([[21, 22], [23, 24]])
    G = np.array([[25, 26], [27, 28]])
    H = np.array([[29, 30], [31, 32]])

    # Compute block matrix products
    top_left = np.dot(A, E) + np.dot(B, G)
    top_right = np.dot(A, F) + np.dot(B, H)
    bottom_left = np.dot(C, E) + np.dot(D, G)
    bottom_right = np.dot(C, F) + np.dot(D, H)

    # Assemble final block matrix
    result = np.block([[top_left, top_right], [bottom_left, bottom_right]])

    print("Block Matrix Result:\n", result)


if __name__ == "__main__":
    main()
