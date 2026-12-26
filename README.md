# Computação Quântica

Curso de nível universitário sobre os fundamentos matemáticos e físicos da computação quântica, algoritmos, correção de erros e aplicações. Combina teoria, demonstrações e experimentos computacionais em Python.

[Ementa (PDF)](syllabus.pdf) · [LaTeX](syllabus.tex) · [Referências bibliográficas](REFERENCES.md)

## Módulos

1. [Fundamentos da computação clássica](modulos/computacao_classica/)
2. [Fundamentos matemáticos](modulos/fundamentos_matematicos/)
3. [Fundamentos da mecânica quântica](modulos/mecanica_quantica/)
4. [Informação e circuitos quânticos](modulos/informacao_quantica/)
5. [Algoritmos quânticos](modulos/algoritmos_quanticos/)
6. [Ruído e correção de erros](modulos/ruido_correcao_erros/)
7. [Simulação e otimização quântica](modulos/simulacao_otimizacao/)
8. [Aprendizado de máquina quântico (Quantum Machine Learning)](modulos/aprendizado_maquina_quantico/)
9. [Criptografia quântica e pós-quântica](modulos/criptografia/)
10. [Hardware e arquiteturas quânticas](modulos/hardware_arquiteturas/)

Cada módulo contém sugestões de aulas, sem numeração nem sequência obrigatória. Os temas podem ser agrupados, subdivididos e ampliados conforme as dependências conceituais. Somente aulas com material existente possuem pasta própria. As notas anteriores em inglês estão preservadas como apoio.

## Ambiente computacional

Requisitos: álgebra linear, probabilidade, números complexos e Python (3.11 ou 3.12).

```bash
python -m venv .venv
# Ative o ambiente virtual antes de instalar as dependências.
python -m pip install -r requirements.txt
python -m compileall -q modulos
python -m unittest discover -s tests
```

Os experimentos exploratórios requerem validação numérica independente. As versões das dependências ainda não constituem um ambiente reprodutível fixado.

## Autor

**Osvaldo L. Santos-Pereira, PhD** — Instituto de Física, Universidade Federal do Rio de Janeiro.

[ORCID](https://orcid.org/0000-0003-2231-517X) · [Google Scholar](https://scholar.google.com/citations?user=HIZp0X8AAAAJ) · [Página acadêmica](https://ozsp12.github.io/) · [Lattes](http://lattes.cnpq.br/6730251976463283) · [LinkedIn](https://br.linkedin.com/in/ozsp12) · [YouTube educacional](https://www.youtube.com/@ozlsp12) · [YouTube de pesquisa](https://www.youtube.com/@olsp1982) · [E-mail](mailto:olsp@if.ufrj.br)

## Licença

Não há licença geral explícita para o repositório. Livros, artigos e demais materiais de terceiros estão sujeitos aos respectivos direitos autorais.
