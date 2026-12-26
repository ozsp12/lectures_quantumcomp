"""Standalone migration of hadamard_cnot_example.ipynb."""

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
    import logging
    from qiskit import QuantumCircuit, transpile
    from qiskit_aer import AerSimulator

    def example_hadamard():
        # Set logging level to WARNING to suppress info messages
        logging.getLogger('qiskit').setLevel(logging.WARNING)
        # Create a Quantum Circuit with 2 qubits
        qc = QuantumCircuit(2)
        # Explanation translated; consult the archived notebook for the original wording.
        qc.h(0)
        # Explanation translated; consult the archived notebook for the original wording.
        qc.cx(0, 1)
        # Measure the qubits
        qc.measure_all()
        # Use the AerSimulator for execution
        simulator = AerSimulator()
        # Transpile the circuit for the simulator
        compiled_circuit = transpile(qc, simulator)
        # Run the compiled circuit on the simulator
        sim_result = simulator.run(compiled_circuit, shots=1000).result()
        # Get the measurement counts
        counts = sim_result.get_counts()
        return counts, qc

    counts, qc = example_hadamard()

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    print(qc)

    # Purpose: Measure the circuit or inspect the finite-shot outcome distribution.
    display(counts)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    display(logging.getLogger('qiskit').setLevel(logging.WARNING))

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    qc = QuantumCircuit(2)

    # Purpose: Apply a Hadamard gate to create or recombine computational-basis amplitudes.
    display(qc.h(0))

    # Purpose: Apply a controlled-NOT gate with an explicit control and target qubit.
    display(qc.cx(0, 1))

    # Purpose: Measure the circuit or inspect the finite-shot outcome distribution.
    display(qc.measure_all())

    # Purpose: Transpile the circuit for the selected simulator and execute the resulting experiment.
    simulator = AerSimulator()

    # Purpose: Transpile the circuit for the selected simulator and execute the resulting experiment.
    compiled_circuit = transpile(qc, simulator)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    sim_result = simulator.run(compiled_circuit, shots=1000).result()

    # Purpose: Measure the circuit or inspect the finite-shot outcome distribution.
    counts = sim_result.get_counts()
    display(counts)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    print(qc)


if __name__ == "__main__":
    main()
