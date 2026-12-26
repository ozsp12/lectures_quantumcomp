# Registro histórico da reorganização

Registro original mantido para rastreabilidade; os destinos dos arquivos foram atualizados para a estrutura modular.

The archived branch preserves the complete pre-restructure repository, including all reviewed and original notebooks. The active tree contains no notebook files. The duplicate linear-algebra notebook has been consolidated; vector and matrix lessons were separated. The Pauli exercise had no substantive executable cells, so numerical checks were added. Notebook magics were removed, terminal display support added, obsolete unused `assemble` import removed, and the `ReadoutErrorr` typo corrected. Historical Markdown was converted to LaTeX; empty math delimiters were removed. Source narratives may still contain exploratory or incomplete equations and should be scientifically reviewed before teaching.

| Reviewed notebook | Python destination |
| --- | --- |
| `codes/circuit_examples/quantum_circuit_example_01.ipynb` | [`modulos/informacao_quantica/portas_circuitos/quantum_circuit_example_01.py`](../modulos/informacao_quantica/portas_circuitos/quantum_circuit_example_01.py) |
| `codes/classical_computing/classical_logic_gates_extended.ipynb` | [`modulos/computacao_classica/portas_logicas_e_reversibilidade/classical_logic_gates_extended.py`](../modulos/computacao_classica/portas_logicas_e_reversibilidade/classical_logic_gates_extended.py) |
| `codes/classical_computing/intro_classical_gates.ipynb` | [`modulos/computacao_classica/portas_logicas_e_reversibilidade/intro_classical_gates.py`](../modulos/computacao_classica/portas_logicas_e_reversibilidade/intro_classical_gates.py) |
| `codes/linear_algebra/linear_algebra_basics.ipynb` | [`modulos/fundamentos_matematicos/espacos_vetoriais/vector_operations.py`](../modulos/fundamentos_matematicos/espacos_vetoriais/vector_operations.py) |
| `codes/linear_algebra/linear_algebra_basics.ipynb` | [`modulos/fundamentos_matematicos/operadores_produtos_tensoriais/matrix_operations.py`](../modulos/fundamentos_matematicos/operadores_produtos_tensoriais/matrix_operations.py) |
| `codes/linear_algebra/polarization_state_inner_products_qiskit.ipynb` | [`modulos/informacao_quantica/qubits_esfera_bloch/polarization_state_inner_products.py`](../modulos/informacao_quantica/qubits_esfera_bloch/polarization_state_inner_products.py) |
| `codes/quantum_bayesian_network.ipynb` | [`modulos/aprendizado_maquina_quantico/modelos_graficos_probabilisticos/classical_bayesian_network_and_qml.py`](../modulos/aprendizado_maquina_quantico/modelos_graficos_probabilisticos/classical_bayesian_network_and_qml.py) |
| `codes/quantum_computing_basics/cnot_gate_example.ipynb` | [`modulos/informacao_quantica/portas_circuitos/cnot_gate_example.py`](../modulos/informacao_quantica/portas_circuitos/cnot_gate_example.py) |
| `codes/quantum_computing_basics/hadamard_cnot_example.ipynb` | [`modulos/mecanica_quantica/emaranhamento/hadamard_cnot_example.py`](../modulos/mecanica_quantica/emaranhamento/hadamard_cnot_example.py) |
| `codes/quantum_computing_basics/quantum_gates_examples.ipynb` | [`modulos/informacao_quantica/portas_circuitos/quantum_gates_examples.py`](../modulos/informacao_quantica/portas_circuitos/quantum_gates_examples.py) |
| `codes/quantum_computing_basics/simulating_quantum_circuit_qiskit.ipynb` | [`modulos/informacao_quantica/portas_circuitos/simulating_quantum_circuit.py`](../modulos/informacao_quantica/portas_circuitos/simulating_quantum_circuit.py) |
| `codes/quantum_error_correction/shor_code_pauli_errors.ipynb` | [`modulos/ruido_correcao_erros/codigos_shor_steane/shor_code_pauli_errors.py`](../modulos/ruido_correcao_erros/codigos_shor_steane/shor_code_pauli_errors.py) |
| `codes/quantum_error_correction/transversal_gates_error_injection.ipynb` | [`modulos/ruido_correcao_erros/estabilizadores/transversal_gates_error_injection.py`](../modulos/ruido_correcao_erros/estabilizadores/transversal_gates_error_injection.py) |
| `codes/quantum_exercises/pauli_matrices_01.ipynb` | [`modulos/fundamentos_matematicos/operadores_produtos_tensoriais/pauli_matrices.py`](../modulos/fundamentos_matematicos/operadores_produtos_tensoriais/pauli_matrices.py) |

The duplicate source `codes/linear_algebra/linear_algebra_basics_copy.ipynb` is preserved on the archive branch. The original circuit PDF/TeX, gate artwork, diagrams and bibliography PDFs are retained as assets or references; duplicate images are consolidated by SHA.

## Validation of this migration

- All 14 generated scripts parsed as Python.
- Three migration-structure tests passed.
- Standalone execution passed for intro_classical_gates.py, vector_operations.py, matrix_operations.py and pauli_matrices.py (NumPy, pandas and Matplotlib).
- All nine lecture LaTeX sources and the syllabus compiled with Tectonic.
- Qiskit, Aer and pgmpy were not installed in the verification environment; quantum and Bayesian experiments remain unexecuted. Dependency ranges are not a lockfile.
- No claim of physical or mathematical validation is made for migrated exploratory notebooks.
