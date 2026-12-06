# Série: Computação

Fundamentos de computação que saem direto da matemática básica. Os artigos se intercalam com `matematica-basica` e `fisica-basica` numa trilha linear (ver `series/matematica-basica.md`), e cada um pode usar o que os anteriores da trilha apresentaram.

O revisor usa este arquivo para apontar conceito usado antes de ser apresentado e notação ou termo que mudou entre artigos. Atualize a seção do artigo quando ele for para `pronto`.

## Artigos planejados

| Ordem | Artigo | Pasta | Status |
|-------|--------|-------|--------|
| 1 | Existem 10 tipos de pessoas: bases numéricas e o sistema binário ([#3](https://github.com/joaovitorwitt/articles/issues/3)) | `_2026/bases_binario` | pronto |
| 2 | Por que 0,1 + 0,2 não dá 0,3? Ponto flutuante ([#5](https://github.com/joaovitorwitt/articles/issues/5)) | | planejado |

## O que cada artigo apresentou

### 1. Existem 10 tipos de pessoas: bases numéricas e o sistema binário (`_2026/bases_binario`)

- **Conceitos:** sistema posicional em base $b$ qualquer (algarismos de $0$ a $b - 1$, posição $i$ vale $b^i$); base 10, base 60 (minutos e segundos do relógio), base 2 (binário) e base 16 (hexadecimal, com $A$ a $F$ valendo 10 a 15); conversão de base $b$ para base 10 pela soma das potências; conversão de base 10 para base $b$ por divisões sucessivas; zeros à esquerda; por que o computador usa dois estados; bit e byte ($8$ bits); soma em binário com "vai um"; conversão direta entre binário e hexadecimal em grupos de 4 bits; cores do CSS em `#RRGGBB`.
- **Resultados justificados:** o último algarismo em base $b$ é o resto da divisão euclidiana por $b$; as divisões sucessivas sempre terminam; todo natural tem uma única escrita em base $b$ (sem zeros à esquerda); $n$ bits guardam $2^n$ valores, de $0$ a $2^n - 1$; um algarismo hexadecimal equivale a 4 bits, e um byte a dois algarismos hexadecimais; um número é par exatamente quando termina em $0$ em binário (exercício).
- **História:** sistema decimal posicional da Índia (inscrição de Gwalior, 876); Leibniz (1646–1716) e o artigo de 1703 sobre aritmética binária, com Fuxi e Bouvet; Shannon (1948) e a palavra "bit", sugerida por Tukey.
- **Notação:** base indicada por índice entre parênteses, $(1101)_2$ e $(D6)_{16}$, sem índice quando está em base 10; algarismos indexados $d_k d_{k-1} \dots d_0$ (lado a lado, não multiplicação); somatório $\sum_{i=0}^{k}$, apresentado primeiro por extenso; algarismos hexadecimais em maiúsculas no texto; B para byte.
- **Termos:** base, algarismo, binário, hexadecimal, sexagesimal, bit, byte, divisões sucessivas, "vai um".
- **Python:** `bin`, `hex`, `int(x, base)`, os prefixos `0b` e `0x` nos literais, `divmod` e uma função `para_base` com as divisões sucessivas.
- **Fora do escopo, deixado para depois:** negativos em binário (complemento de dois), frações em binário (gancho para o ponto flutuante, #5: `0.1 + 0.2` dá `0.30000000000000004` no Python), portas lógicas.
