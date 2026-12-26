"""Standalone migration of polarization_state_inner_products_qiskit.ipynb."""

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
    import pandas as pd

    def calcular_matriz_produto_interno(estados=None, arredondar=3, exibir=True):
        """English documentation for this computational helper."""

        # Explanation translated; consult the archived notebook for the original wording.
        if estados is None:
            ket_H = np.array([[1], [0]])
            ket_V = np.array([[0], [1]])
            ket_D = (ket_H + ket_V) / np.sqrt(2)
            ket_A = (ket_H - ket_V) / np.sqrt(2)
            ket_R = (ket_H + 1j * ket_V) / np.sqrt(2)
            ket_L = (ket_H - 1j * ket_V) / np.sqrt(2)

            estados = {
                'H': ket_H,
                'V': ket_V,
                'D': ket_D,
                'A': ket_A,
                'R': ket_R,
                'L': ket_L
            }

        nomes = list(estados.keys())
        overlap_matrix = pd.DataFrame(index=nomes, columns=nomes, dtype=complex)

        for bra in nomes:
            for ket in nomes:
                overlap_matrix.loc[bra, ket] = np.vdot(estados[bra], estados[ket])

        if exibir:
            hermitiano = np.allclose(overlap_matrix.values, overlap_matrix.values.conj().T)
            print("English diagnostic label", hermitiano)

            # Verifica ortonormalidade apenas se H e V estiverem definidos
            if 'H' in estados and 'V' in estados:
                print("⟨H|H⟩ =", np.vdot(estados['H'], estados['H']))
                print("⟨H|V⟩ =", np.vdot(estados['H'], estados['V']))

            # Arredondamento visual
            if arredondar is not None:
                pd.set_option('display.precision', arredondar)
                arredondada = overlap_matrix.applymap(lambda z: np.round(z, arredondar))
                display(arredondada)
            else:
                display(overlap_matrix)

        return overlap_matrix

    # Purpose: Import the numerical, visualization, and quantum-computing libraries used below.
    from qiskit import QuantumCircuit, QuantumRegister
    from qiskit.quantum_info import Statevector
    from qiskit.visualization import plot_bloch_multivector
    from IPython.display import Markdown

    # Purpose: Evaluate the next step of the derivation or numerical demonstration.
    # Explanation translated; consult the archived notebook for the original wording.
    matriz = calcular_matriz_produto_interno()

    # Explanation translated; consult the archived notebook for the original wording.
    estados_custom = {
        'X': np.array([[1], [1]]) / np.sqrt(2),
        'Y': np.array([[1], [-1]]) / np.sqrt(2)
    }
    matriz_custom = calcular_matriz_produto_interno(estados=estados_custom)

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    qc = QuantumCircuit(1) 
    psi = Statevector.from_instruction(qc) # |0⟩ ≡ |H⟩
    display(Markdown("English diagnostic label"))
    display(psi.draw('latex'))

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    qc = QuantumCircuit(1)
    qc.x(0) # |1⟩ ≡ |V⟩
    psi = Statevector.from_instruction(qc)
    display(Markdown("English diagnostic label"))
    display(psi.draw('latex'))

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    qc = QuantumCircuit(1)
    qc.h(0) # D ≡ |+⟩ = (|0⟩ + |1⟩)/√2
    psi = Statevector.from_instruction(qc)
    display(Markdown("English diagnostic label"))
    display(psi.draw('latex'))

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    qc = QuantumCircuit(1)
    qc.x(0)
    qc.h(0)  # A ≡ H|1⟩ = (|0⟩ - |1⟩)/√2
    psi = Statevector.from_instruction(qc)
    display(Markdown("English diagnostic label"))
    display(psi.draw('latex'))

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    qc = QuantumCircuit(1)
    qc.h(0)
    qc.sdg(0)  # R ≡ S†H|0⟩ = (|0⟩ + i|1⟩)/√2
    psi = Statevector.from_instruction(qc)
    display(Markdown("English diagnostic label"))
    display(psi.draw('latex'))

    # Purpose: Create or modify the quantum circuit and make the register structure explicit.
    qc = QuantumCircuit(1)
    qc.h(0)
    qc.s(0)   # L ≡ SH|0⟩ = (|0⟩ - i|1⟩)/√2
    psi = Statevector.from_instruction(qc)
    display(Markdown("English diagnostic label"))
    display(psi.draw('latex'))


if __name__ == "__main__":
    main()
