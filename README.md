# Sistemas e Sinais — livro

Livro de Sistemas e Sinais (ECM307 e ETE204, Instituto Mauá de Tecnologia), escrito em LaTeX a partir das notas de aula, com códigos em Octave/MATLAB, Python e Pure Data. O fio condutor é a filosofia do projeto Música e Modelagem Matemática (MMM): um sinal real gravado no estúdio atravessa o curso inteiro.

## Onde fica cada coisa

| Pasta | Conteúdo |
|---|---|
| `livro/` | Fonte LaTeX do livro: `estilo/`, `pre-textuais/`, `capitulos/NN-nome/`, `apendices/` |
| `codigo/octave-matlab/`, `codigo/python/` | Códigos por capítulo (`capNN-tema/`), com o mesmo nome nas duas linguagens |
| `codigo/puredata/` | Patches de síntese de som e instrumentos |
| `audios/` | Gravações: `vogais/a..u/`, `musica/`, `estudio/` (veja o README da pasta) |
| `codigo/dados/series/` | Outras séries de dados (COVID-19, osciloscópio etc.) |
| `apresentacoes/` | Slides Beamer por capítulo (a preencher) |
| `avaliacoes/` | `provas/`, `trabalhos/`, `listas/` |
| `fontes/` | Material original, só leitura: `manuscritos/` (ECM307, ETE204, sem-codigo, comunicacoes), `slides-digitados/`, `latex-antigo/` |
| `docs/` | Inventário do material, sumário e guia de estilo |

## Como compilar o livro

O livro usa LuaLaTeX (TeX Live 2023 ou mais novo, com os pacotes `tcolorbox`, `pgfplots`, `titlesec` e as fontes Libertinus, Source Sans Pro e Source Code Pro).

```
cd livro
latexmk main.tex        # o PDF sai em livro/build/main.pdf
```
