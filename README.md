# Computação Quântica

Curso de nível universitário sobre os fundamentos matemáticos e físicos da computação quântica, algoritmos, correção de erros e aplicações. Combina teoria, demonstrações e experimentos computacionais em Python.

[Ementa (PDF)](syllabus.pdf) · [LaTeX](syllabus.tex) · [Referências bibliográficas](REFERENCES.md)

## Módulos

1. [Fundamentos matemáticos e computacionais](modulos/fundamentos/)
2. [Informação quântica](modulos/informacao_quantica/)
3. [Algoritmos quânticos](modulos/algoritmos_quanticos/)
4. [Ruído e correção de erros](modulos/ruido_correcao_erros/)
5. [Computação quântica aplicada](modulos/aplicacoes/)
6. [Tópicos avançados](modulos/topicos_avancados/)

As aulas são independentes e organizadas por tema, sem numeração fixa. A ementa é um guia, não uma sequência obrigatória. A documentação do curso é em português; as notas anteriores em inglês permanecem disponíveis como material de apoio.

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
