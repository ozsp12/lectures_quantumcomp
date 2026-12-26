"""Standalone migration of simulating_quantum_circuit_qiskit.ipynb."""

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
    from qiskit.visualization import plot_histogram
    import matplotlib.pyplot as plt
    # Ensure inline plotting works

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    # Explanation translated; consult the archived notebook for the original wording.
    qc = QuantumCircuit(1, 1)
    # Apply a Hadamard gate to create a superposition state
    qc.h(0)
    # Explanation translated; consult the archived notebook for the original wording.
    display(qc.measure(0, 0))

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    #Print circuit 
    print(qc)

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    # Display the quantum circuit using the best available method
    print("Quantum Circuit:")
    # Ensures proper rendering in Jupyter Notebook
    display(qc.draw('mpl'))  
    display(plt.show())

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    # Initialize the AerSimulator
    simulator = AerSimulator()
    # Transpile the circuit for compatibility with the simulator
    compiled_circuit = transpile(qc, simulator)
    # Run the quantum circuit on the simulator
    result = simulator.run(compiled_circuit).result()

    # Purpose: Measure the circuit or inspect the finite-shot outcome distribution.
    # Get the measurement results
    counts = result.get_counts()
    # Print the measurement results
    print("Measurement Results:", counts)

    # Purpose: Measure the circuit or inspect the finite-shot outcome distribution.
    # Visualize the results as a histogram
    fig, ax = plt.subplots(figsize=(6, 4))
    plot_histogram(counts, ax=ax)
    display(plt.show())


if __name__ == "__main__":
    main()
