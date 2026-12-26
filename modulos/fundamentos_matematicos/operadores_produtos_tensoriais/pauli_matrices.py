"""Standalone migration of pauli_matrices_01.ipynb."""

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
    X = np.array([[0, 1], [1, 0]], dtype=complex)
    Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
    Z = np.diag([1, -1]).astype(complex)
    plus = np.array([1, 1], dtype=complex) / np.sqrt(2)
    minus = np.array([1, -1], dtype=complex) / np.sqrt(2)
    assert np.allclose(X @ plus, plus)
    assert np.allclose(Z @ plus, minus)
    assert np.allclose(X @ Y, 1j * Z)
    for operator in (X, Y, Z):
        assert np.allclose(operator.conj().T, operator)
        assert np.allclose(operator @ operator, np.eye(2))
    print("Pauli identities verified.")


if __name__ == "__main__":
    main()
