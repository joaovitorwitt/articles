# Série: Computação

Fundamentos de computação que saem direto da matemática básica. Os artigos se intercalam com `matematica-basica` e `fisica-basica` numa trilha linear (ver `series/matematica-basica.md`), e cada um pode usar o que os anteriores da trilha apresentaram.

O revisor usa este arquivo para apontar conceito usado antes de ser apresentado e notação ou termo que mudou entre artigos. Atualize a seção do artigo quando ele for para `pronto`. O status de cada artigo fica só no frontmatter dele.

## Artigos planejados

| Ordem | Artigo | Pasta |
|-------|--------|-------|
| 1 | Existem 10 tipos de pessoas: bases numéricas e o sistema binário ([#3](https://github.com/joaovitorwitt/articles/issues/3)) | `_2026/bases_binario` |
| 2 | Por que 0,1 + 0,2 não dá 0,3? Ponto flutuante ([#5](https://github.com/joaovitorwitt/articles/issues/5)) | `_2026/ponto_flutuante` |

## O que cada artigo apresentou

### 1. Existem 10 tipos de pessoas: bases numéricas e o sistema binário (`_2026/bases_binario`)

- **Conceitos:** sistema posicional em base $b$ qualquer (algarismos de $0$ a $b - 1$, posição $i$ vale $b^i$); base 10, base 60 (minutos e segundos do relógio), base 2 (binário) e base 16 (hexadecimal, com $A$ a $F$ valendo 10 a 15); conversão de base $b$ para base 10 pela soma das potências; conversão de base 10 para base $b$ por divisões sucessivas; zeros à esquerda; por que o computador usa dois estados; bit e byte ($8$ bits); soma em binário com "vai um"; conversão direta entre binário e hexadecimal em grupos de 4 bits; cores do CSS em `#RRGGBB`.
- **Resultados justificados:** o último algarismo em base $b$ é o resto da divisão euclidiana por $b$; as divisões sucessivas sempre terminam; todo natural tem uma única escrita em base $b$ (sem zeros à esquerda); $n$ bits guardam $2^n$ valores, de $0$ a $2^n - 1$; um algarismo hexadecimal equivale a 4 bits, e um byte a dois algarismos hexadecimais; um número é par exatamente quando termina em $0$ em binário (exercício).
- **História:** sistema decimal posicional da Índia (inscrição de Gwalior, 876); Leibniz (1646–1716) e o artigo de 1703 sobre aritmética binária, com Fuxi e Bouvet; Shannon (1948) e a palavra "bit", sugerida por Tukey.
- **Notação:** base indicada por índice entre parênteses, $(1101)_2$ e $(D6)_{16}$, sem índice quando está em base 10; algarismos indexados $d_k d_{k-1} \dots d_0$ (lado a lado, não multiplicação); somatório $\sum_{i=0}^{k}$, apresentado primeiro por extenso; algarismos hexadecimais em maiúsculas no texto; B para byte.
- **Termos:** base, algarismo, binário, hexadecimal, sexagesimal, bit, byte, divisões sucessivas, "vai um".
- **Python:** `bin`, `hex`, `int(x, base)`, os prefixos `0b` e `0x` nos literais, `divmod` e uma função `para_base` com as divisões sucessivas.
- **Fora do escopo, deixado para depois:** negativos em binário (complemento de dois), frações em binário (gancho para o ponto flutuante, #5: `0.1 + 0.2` dá `0.30000000000000004` no Python), portas lógicas.

### 2. Por que 0,1 + 0,2 não dá 0,3? Como o computador guarda números com vírgula (`_2026/ponto_flutuante`)

- **Conceitos:** frações em binário (casas valendo $2^{-1}, 2^{-2}, \dots$); conversão da parte fracionária por multiplicações sucessivas por 2; dízima em binário ($0{,}1 = (0{,}0\overline{0011})_2$); notação científica em base 2, $(1{,}m)_2 \times 2^e$; ponto flutuante; o formato double do IEEE 754 (1 bit de sinal, 11 de expoente com viés $1023$, 52 de mantissa e o $1$ da frente subentendido); arredondamento para o mais próximo com desempate para o par; espaçamento entre doubles dobrando a cada potência de 2; épsilon da máquina; erro absoluto e erro relativo; vírgula fixa; registrador.
- **Resultados justificados:** uma fração irredutível $\frac{p}{q}$ tem expansão finita na base $b$ se, e somente se, todo primo de $q$ divide $b$ (prova nos dois sentidos, pela fatoração única); em base 2, só os denominadores que são potências de 2; há $2^{52}$ doubles em cada intervalo $[2^e, 2^{e+1})$; longe dos extremos do formato, o erro relativo de cada operação é no máximo $2^{-53}$, metade do épsilon; $0{,}1 + 0{,}2$ cai exatamente entre dois doubles e o desempate leva a `0.30000000000000004`; $2^{53} + 1$ não é representável.
- **História:** Z3 de Zuse (1941), com formato de 1 + 7 + 14 bits e primeiro dígito subentendido; formatos incompatíveis nos anos 1960 e 1970; Kahan, o Intel 8087 (a partir de 1976), o IEEE 754-1985 e as revisões de 2008 e 2019; Prêmio Turing de Kahan (1989); o Patriot em Dhahran (25 fev. 1991, 28 mortos), com o $\frac{1}{10}$ em vírgula fixa de 24 bits, segundo o GAO e Skeel.
- **Notação:** base por índice entre parênteses, como no artigo 1, inclusive para frações, $(0{,}011)_2$; vírgula no texto e ponto no código (`0.1`); $\varepsilon = 2^{-52}$.
- **Termos:** ponto flutuante, mantissa, expoente, viés, bit oculto, double (precisão dupla), épsilon da máquina, erro absoluto, erro relativo, vírgula fixa, registrador.
- **Python:** `float` como double, `repr` mais curto, `0.1 + 0.2`, `sys.float_info.epsilon`, `math.isclose` (com `rel_tol` e `abs_tol`), `decimal.Decimal` (`Decimal('0.1')` diferente de `Decimal(0.1)`), dinheiro em centavos inteiros, `sum` com precisão extra desde o 3.12.
- **Fora do escopo, deixado para depois:** valores especiais (infinito, NaN e subnormais, só citados pelo nome), precisão simples e outros formatos, soma compensada de Kahan, análise de erro acumulado.
