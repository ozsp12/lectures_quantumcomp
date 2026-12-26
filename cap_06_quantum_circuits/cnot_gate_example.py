"""Standalone migration of cnot_gate_example.ipynb."""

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
    from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

    # Create a quantum register with 2 qubits and name it 'q'
    qreg_q = QuantumRegister(2, 'q')

    # Create a classical register with 2 classical bits and name it 'c'
    creg_c = ClassicalRegister(2, 'c')

    # Initialize a quantum circuit with the defined quantum and classical registers
    circuit = QuantumCircuit(qreg_q, creg_c)

    # Explanation translated; consult the archived notebook for the original wording.
    # Explanation translated; consult the archived notebook for the original wording.
    circuit.cx(qreg_q[0], qreg_q[1])

    # Draw the quantum circuit using the 'mpl' (matplotlib) backend
    # Style: 'bw' (black and white), without barriers, and scale factor set to 1
    display(circuit.draw('mpl', style={'name': 'bw'}, plot_barriers=False, scale=1))

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
    from qiskit.visualization import plot_histogram
    from qiskit_aer import Aer  
    from qiskit_aer import AerSimulator

    # Define a quantum register with 2 qubits
    qreg_q = QuantumRegister(2, 'q')
    # Define a classical register with 2 classical bits (for measurement results)
    creg_c = ClassicalRegister(2, 'c')

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    # Initialize a quantum circuit with the quantum and classical registers
    circuit = QuantumCircuit(qreg_q, creg_c)
    print(circuit)

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Apply an X (NOT) gate to qreg_q[0], flipping it from |0⟩ to |1⟩
    circuit.x(qreg_q[0])
    print(circuit)

    # Purpose: Apply a controlled-NOT gate with an explicit control and target qubit.
    # Apply a CNOT gate with qreg_q[0] as control and qreg_q[1] as target
    circuit.cx(qreg_q[0], qreg_q[1])
    print(circuit)

    # Purpose: Measure the circuit or inspect the finite-shot outcome distribution.
    # Measure both qubits and store results in classical bits
    circuit.measure(qreg_q[0], creg_c[0])
    print(circuit)

    # Purpose: Measure the circuit or inspect the finite-shot outcome distribution.
    # Measure both qubits and store results in classical bits
    circuit.measure(qreg_q[1], creg_c[1])
    print(circuit)

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
    from qiskit.visualization import plot_histogram
    from qiskit_aer import Aer  
    from qiskit_aer import AerSimulator

    # Define a quantum register with 2 qubits
    qreg_q = QuantumRegister(2, 'q')
    # Define a classical register with 2 classical bits (for measurement results)
    creg_c = ClassicalRegister(2, 'c')
    # Initialize a quantum circuit with the quantum and classical registers
    circuit = QuantumCircuit(qreg_q, creg_c)
    # Apply an X (NOT) gate to qreg_q[0], flipping it from |0⟩ to |1⟩
    circuit.x(qreg_q[0])
    # Apply a CNOT gate with qreg_q[0] as control and qreg_q[1] as target
    circuit.cx(qreg_q[0], qreg_q[1])
    # Measure both qubits and store results in classical bits
    circuit.measure(qreg_q[0], creg_c[0])
    circuit.measure(qreg_q[1], creg_c[1])
    # Draw the circuit
    circuit.draw('mpl', style={'name': 'bw'}, plot_barriers=False, scale=1)
    # Use the Qiskit Aer simulator to run the circuit
    simulator = AerSimulator()
    compiled_circuit = transpile(circuit, simulator)
    result = simulator.run(compiled_circuit).result()
    # Get the counts of outcomes
    counts = result.get_counts()

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    print(circuit)

    # Purpose: Measure the circuit or inspect the finite-shot outcome distribution.
    # Retrieve and plot the measurement results
    display(plot_histogram(counts, color='black', title="Result"))


if __name__ == "__main__":
    main()
