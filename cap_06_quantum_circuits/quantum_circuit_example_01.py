"""Standalone migration of quantum_circuit_example_01.ipynb."""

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
    # Imports principais
    from qiskit import QuantumCircuit, QuantumRegister
    from qiskit.quantum_info import Statevector
    from qiskit.visualization import plot_bloch_multivector
    import numpy as np
    # Explanation translated; consult the archived notebook for the original wording.

    # Explanation translated; consult the archived notebook for the original wording.
    qc = QuantumCircuit(2)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.x(0)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.h(0)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.cx(0, 1)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.ry(np.pi, 1)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.h(0)
    # Explanation translated; consult the archived notebook for the original wording.
    display(qc.draw("mpl"))

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    # Explanation translated; consult the archived notebook for the original wording.
    qc = QuantumCircuit(2)
    # Explanation translated; consult the archived notebook for the original wording.
    display(qc.draw("mpl"))

    # Purpose: Construct or inspect the statevector associated with the current unitary circuit.
    # Explanation translated; consult the archived notebook for the original wording.
    psi = Statevector.from_instruction(qc)
    #
    display(psi.draw('latex'))

    # Purpose: Render the current mathematical object, circuit, or numerical result.
    #
    display(psi.draw('latex_source'))

    # Purpose: Visualize the single-qubit or reduced state on the Bloch sphere.
    # Explanation translated; consult the archived notebook for the original wording.
    display(plot_bloch_multivector(psi))

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    # Explanation translated; consult the archived notebook for the original wording.
    qc = QuantumCircuit(2)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.x(0)
    # Explanation translated; consult the archived notebook for the original wording.
    display(qc.draw("mpl"))

    # Purpose: Construct or inspect the statevector associated with the current unitary circuit.
    # Explanation translated; consult the archived notebook for the original wording.
    psi = Statevector.from_instruction(qc)
    #
    display(psi.draw('latex'))

    # Purpose: Visualize the single-qubit or reduced state on the Bloch sphere.
    # Explanation translated; consult the archived notebook for the original wording.
    display(plot_bloch_multivector(psi))

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    # Explanation translated; consult the archived notebook for the original wording.
    qc = QuantumCircuit(2)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.x(0)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.h(0)
    # Explanation translated; consult the archived notebook for the original wording.
    display(qc.draw("mpl"))

    # Purpose: Construct or inspect the statevector associated with the current unitary circuit.
    # Explanation translated; consult the archived notebook for the original wording.
    psi = Statevector.from_instruction(qc)
    #
    display(psi.draw('latex'))

    # Purpose: Visualize the single-qubit or reduced state on the Bloch sphere.
    # Explanation translated; consult the archived notebook for the original wording.
    display(plot_bloch_multivector(psi))

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    # Explanation translated; consult the archived notebook for the original wording.
    qc = QuantumCircuit(2)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.x(0)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.h(0)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.cx(0, 1)
    # Explanation translated; consult the archived notebook for the original wording.
    display(qc.draw("mpl"))

    # Purpose: Construct or inspect the statevector associated with the current unitary circuit.
    # Explanation translated; consult the archived notebook for the original wording.
    psi = Statevector.from_instruction(qc)
    #
    display(psi.draw('latex'))

    # Purpose: Visualize the single-qubit or reduced state on the Bloch sphere.
    # Explanation translated; consult the archived notebook for the original wording.
    display(plot_bloch_multivector(psi))

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    # Explanation translated; consult the archived notebook for the original wording.
    qc = QuantumCircuit(2)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.x(0)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.h(0)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.cx(0, 1)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.ry(np.pi, 1)
    # Explanation translated; consult the archived notebook for the original wording.
    display(qc.draw("mpl"))

    # Purpose: Construct or inspect the statevector associated with the current unitary circuit.
    # Explanation translated; consult the archived notebook for the original wording.
    psi = Statevector.from_instruction(qc)
    #
    display(psi.draw('latex'))

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    # Explanation translated; consult the archived notebook for the original wording.
    qc = QuantumCircuit(2)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.x(0)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.h(0)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.cx(0, 1)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.ry(np.pi, 1)
    # Explanation translated; consult the archived notebook for the original wording.
    qc.h(0)
    # Explanation translated; consult the archived notebook for the original wording.
    display(qc.draw("mpl"))

    # Purpose: Construct or inspect the statevector associated with the current unitary circuit.
    # Explanation translated; consult the archived notebook for the original wording.
    psi = Statevector.from_instruction(qc)
    #
    display(psi.draw('latex'))


if __name__ == "__main__":
    main()
