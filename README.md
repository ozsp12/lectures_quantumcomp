# Quantum Computing

University-level lectures on quantum computation and information, from mathematical foundations to algorithms, error correction and applications. The course combines analytic derivations with standalone Python experiments and independent numerical checks.

**[Course syllabus (PDF)](syllabus.pdf)** · [LaTeX source](syllabus.tex) · [Bibliography](REFERENCES.md)

## Curriculum

| Chapter | Subject | Status |
| --- | --- | --- |
| 01 | [Classical and reversible computing](cap_01_classical_computing/) | Migrated · [PDF](cap_01_classical_computing/lecture.pdf) |
| 02 | [Complex vector spaces](cap_02_vector_spaces/) | Migrated · [PDF](cap_02_vector_spaces/lecture.pdf) |
| 03 | [Operators and tensor products](cap_03_tensor_products/) | Migrated · [PDF](cap_03_tensor_products/lecture.pdf) |
| 04 | [Postulates of quantum mechanics](cap_04_quantum_mechanics/) | Planned |
| 05 | [Qubits and the Bloch sphere](cap_05_qubits/) | Migrated · [PDF](cap_05_qubits/lecture.pdf) |
| 06 | [Quantum gates and circuits](cap_06_quantum_circuits/) | Migrated · [PDF](cap_06_quantum_circuits/lecture.pdf) |
| 07 | [Entanglement and Bell inequalities](cap_07_entanglement/) | Migrated · [PDF](cap_07_entanglement/lecture.pdf) |
| 08 | [Teleportation and superdense coding](cap_08_quantum_protocols/) | Planned |
| 09 | [Deutsch and Deutsch–Jozsa algorithms](cap_09_deutsch_jozsa/) | Planned |
| 10 | [Bernstein–Vazirani and Simon algorithms](cap_10_bernstein_vazirani_simon/) | Planned |
| 11 | [Quantum Fourier transform and phase estimation](cap_11_qft_qpe/) | Planned |
| 12 | [Shor and Grover algorithms](cap_12_shor_grover/) | Planned |
| 13 | [Quantum computational complexity](cap_13_complexity/) | Planned |
| 14 | [Density matrices and quantum channels](cap_14_density_matrices/) | Planned |
| 15 | [Decoherence and noise models](cap_15_quantum_noise/) | Planned |
| 16 | [Shor and Steane codes](cap_16_quantum_error_correction/) | Migrated · [PDF](cap_16_quantum_error_correction/lecture.pdf) |
| 17 | [Stabilizer formalism](cap_17_stabilizers/) | Migrated · [PDF](cap_17_stabilizers/lecture.pdf) |
| 18 | [Surface codes and fault tolerance](cap_18_fault_tolerance/) | Planned |
| 19 | [Simulation of physical systems](cap_19_quantum_simulation/) | Planned |
| 20 | [VQE and QAOA](cap_20_variational_algorithms/) | Planned |
| 21 | [Quantum machine learning](cap_21_quantum_ml/) | Planned |
| 22 | [Quantum probabilistic graphical models](cap_22_quantum_graphical_models/) | Migrated · [PDF](cap_22_quantum_graphical_models/lecture.pdf) |
| 23 | [Hardware and quantum architectures](cap_23_quantum_hardware/) | Planned |
| 24 | [Quantum and post-quantum cryptography](cap_24_quantum_cryptography/) | Planned |


## Computational workflow

Each migrated chapter contains a LaTeX lecture, its compiled PDF, and standalone Python scripts. Historical notebook text and computation have been migrated; the archived source remains available in [archive/pre-course-restructure](https://github.com/ozsp12/lectures_quantumcomp/tree/archive/pre-course-restructure).

Create an isolated environment (Python 3.11 or 3.12 recommended):

```bash
python -m venv .venv
# Activate .venv before proceeding (source .venv/bin/activate on Unix).
python -m pip install -r requirements.txt
python -m compileall -q cap_*
python -m unittest discover -s tests
```

Activate the virtual environment first. Run individual scripts from the relevant chapter. Dependencies are a proposed compatibility baseline; the migrated exploratory experiments have not all been executed against it. Where applicable, generated files belong to `artifacts/`; preserved figures belong to `assets/`.

## Migration and validation

See [migration log](docs/MIGRATION.md) and [prior code review](docs/CODE_REVIEW.md). No Jupyter notebooks remain in the active curriculum. The historical branch preserves exact original files and prior notebook outputs. Planned chapters intentionally contain scope and status only.

## Author

**Dr. Osvaldo L. Santos-Pereira**

<a href="mailto:olsp@if.ufrj.br">✉</a> **Email:** [olsp@if.ufrj.br](mailto:olsp@if.ufrj.br)  
<a href="https://ozsp12.github.io/">🌐</a> **Academic webpage:** [https://ozsp12.github.io/](https://ozsp12.github.io/)  
<a href="http://lattes.cnpq.br/6730251976463283">🎓</a> **Lattes:** [http://lattes.cnpq.br/6730251976463283](http://lattes.cnpq.br/6730251976463283)  
<a href="https://orcid.org/0000-0003-2231-517X"><img src="https://cdn.simpleicons.org/orcid/A6CE39" height="22" alt="ORCID" align="absmiddle"></a> **ORCID:** [https://orcid.org/0000-0003-2231-517X](https://orcid.org/0000-0003-2231-517X)  
<a href="https://scholar.google.com/citations?user=HIZp0X8AAAAJ&amp;hl=en"><img src="https://cdn.simpleicons.org/googlescholar/4285F4" height="22" alt="Google Scholar" align="absmiddle"></a> **Google Scholar:** [https://scholar.google.com/citations?user=HIZp0X8AAAAJ&hl=en](https://scholar.google.com/citations?user=HIZp0X8AAAAJ&hl=en)  
<a href="https://www.researchgate.net/profile/Osvaldo-Santos-Pereira"><img src="https://cdn.simpleicons.org/researchgate/00CCBB" height="22" alt="ResearchGate" align="absmiddle"></a> **ResearchGate:** [https://www.researchgate.net/profile/Osvaldo-Santos-Pereira](https://www.researchgate.net/profile/Osvaldo-Santos-Pereira)  
<a href="https://github.com/ozsp12"><img src="https://cdn.simpleicons.org/github/888888" height="22" alt="GitHub" align="absmiddle"></a> **GitHub:** [https://github.com/ozsp12](https://github.com/ozsp12)  
<a href="https://br.linkedin.com/in/ozsp12">in</a> **LinkedIn:** [https://br.linkedin.com/in/ozsp12](https://br.linkedin.com/in/ozsp12)  
<a href="https://substack.com/@olsp1982"><img src="https://cdn.simpleicons.org/substack/FF6719" height="22" alt="Substack" align="absmiddle"></a> **Substack:** [https://substack.com/@olsp1982](https://substack.com/@olsp1982)  
<a href="https://medium.com/@ozsp12"><img src="https://cdn.simpleicons.org/medium/888888" height="22" alt="Medium" align="absmiddle"></a> **Medium:** [https://medium.com/@ozsp12](https://medium.com/@ozsp12)  
<a href="https://www.youtube.com/@ozlsp12"><img src="https://cdn.simpleicons.org/youtube/FF0000" height="22" alt="YouTube" align="absmiddle"></a> **YouTube (Educational):** [https://www.youtube.com/@ozlsp12](https://www.youtube.com/@ozlsp12)  
<a href="https://www.youtube.com/@olsp1982"><img src="https://cdn.simpleicons.org/youtube/FF0000" height="22" alt="YouTube" align="absmiddle"></a> **YouTube (Research):** [https://www.youtube.com/@olsp1982](https://www.youtube.com/@olsp1982)  
<a href="https://x.com/ozsp12"><img src="https://cdn.simpleicons.org/x/888888" height="22" alt="X" align="absmiddle"></a> **X:** [https://x.com/ozsp12](https://x.com/ozsp12)

## License

No explicit repository-wide license is currently provided. The included books, articles, and generated PDFs remain subject to their respective copyright and publisher terms.
