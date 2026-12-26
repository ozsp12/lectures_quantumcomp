# Migration record

The archived branch preserves the complete pre-restructure repository, including all reviewed and original notebooks. The active tree contains no notebook files. The duplicate linear-algebra notebook has been consolidated; vector and matrix lessons were separated. The Pauli exercise had no substantive executable cells, so numerical checks were added. Notebook magics were removed, terminal display support added, obsolete unused `assemble` import removed, and the `ReadoutErrorr` typo corrected. Historical Markdown was converted to LaTeX; empty math delimiters were removed. Source narratives may still contain exploratory or incomplete equations and should be scientifically reviewed before teaching.

| Reviewed notebook | Python destination |
| --- | --- |
| `codes/circuit_examples/quantum_circuit_example_01.ipynb` | [`cap_06_quantum_circuits/quantum_circuit_example_01.py`](../cap_06_quantum_circuits/quantum_circuit_example_01.py) |
| `codes/classical_computing/classical_logic_gates_extended.ipynb` | [`cap_01_classical_computing/classical_logic_gates_extended.py`](../cap_01_classical_computing/classical_logic_gates_extended.py) |
| `codes/classical_computing/intro_classical_gates.ipynb` | [`cap_01_classical_computing/intro_classical_gates.py`](../cap_01_classical_computing/intro_classical_gates.py) |
| `codes/linear_algebra/linear_algebra_basics.ipynb` | [`cap_02_vector_spaces/vector_operations.py`](../cap_02_vector_spaces/vector_operations.py) |
| `codes/linear_algebra/linear_algebra_basics.ipynb` | [`cap_03_tensor_products/matrix_operations.py`](../cap_03_tensor_products/matrix_operations.py) |
| `codes/linear_algebra/polarization_state_inner_products_qiskit.ipynb` | [`cap_05_qubits/polarization_state_inner_products.py`](../cap_05_qubits/polarization_state_inner_products.py) |
| `codes/quantum_bayesian_network.ipynb` | [`cap_22_quantum_graphical_models/classical_bayesian_network_and_qml.py`](../cap_22_quantum_graphical_models/classical_bayesian_network_and_qml.py) |
| `codes/quantum_computing_basics/cnot_gate_example.ipynb` | [`cap_06_quantum_circuits/cnot_gate_example.py`](../cap_06_quantum_circuits/cnot_gate_example.py) |
| `codes/quantum_computing_basics/hadamard_cnot_example.ipynb` | [`cap_07_entanglement/hadamard_cnot_example.py`](../cap_07_entanglement/hadamard_cnot_example.py) |
| `codes/quantum_computing_basics/quantum_gates_examples.ipynb` | [`cap_06_quantum_circuits/quantum_gates_examples.py`](../cap_06_quantum_circuits/quantum_gates_examples.py) |
| `codes/quantum_computing_basics/simulating_quantum_circuit_qiskit.ipynb` | [`cap_06_quantum_circuits/simulating_quantum_circuit.py`](../cap_06_quantum_circuits/simulating_quantum_circuit.py) |
| `codes/quantum_error_correction/shor_code_pauli_errors.ipynb` | [`cap_16_quantum_error_correction/shor_code_pauli_errors.py`](../cap_16_quantum_error_correction/shor_code_pauli_errors.py) |
| `codes/quantum_error_correction/transversal_gates_error_injection.ipynb` | [`cap_17_stabilizers/transversal_gates_error_injection.py`](../cap_17_stabilizers/transversal_gates_error_injection.py) |
| `codes/quantum_exercises/pauli_matrices_01.ipynb` | [`cap_03_tensor_products/pauli_matrices.py`](../cap_03_tensor_products/pauli_matrices.py) |

The duplicate source `codes/linear_algebra/linear_algebra_basics_copy.ipynb` is preserved on the archive branch. The original circuit PDF/TeX, gate artwork, diagrams and bibliography PDFs are retained as assets or references; duplicate images are consolidated by SHA.

## Validation of this migration

- All 14 generated scripts parsed as Python.
- Three migration-structure tests passed.
- Standalone execution passed for intro_classical_gates.py, vector_operations.py, matrix_operations.py and pauli_matrices.py (NumPy, pandas and Matplotlib).
- All nine lecture LaTeX sources and the syllabus compiled with Tectonic.
- Qiskit, Aer and pgmpy were not installed in the verification environment; quantum and Bayesian experiments remain unexecuted. Dependency ranges are not a lockfile.
- No claim of physical or mathematical validation is made for migrated exploratory notebooks.
