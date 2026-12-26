"""Standalone migration of quantum_gates_examples.ipynb."""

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
    # Import necessary libraries
    from qiskit import QuantumCircuit, transpile
    from qiskit_aer import AerSimulator
    from qiskit.visualization import plot_histogram, plot_bloch_multivector
    import matplotlib.pyplot as plt

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    # Explanation translated; consult the archived notebook for the original wording.
    qc = QuantumCircuit(1, 1)
    # Apply Pauli-X (NOT) gate
    qc.x(0)
    # Apply Hadamard gate to create superposition
    qc.h(0)
    # Apply Pauli-Z gate
    qc.z(0)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.measure(0, 0)
    # Use the Qiskit Aer simulator to run the circuit
    simulator = AerSimulator()
    compiled_circuit = transpile(qc, simulator)
    result = simulator.run(compiled_circuit).result()
    # Get the counts of outcomes
    counts = result.get_counts()
    print("Counts:", counts)

    # Purpose: Measure the circuit or inspect the finite-shot outcome distribution.
    # Visualize the results
    plot_histogram(counts)
    plt.show()
    display(qc.draw('mpl'))


if __name__ == "__main__":
    main()
