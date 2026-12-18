# Série: Matemática Básica

Base principal: livro de Matemática Básica do VSH Lins. Artigos curtos, um tópico por artigo.

O revisor usa este arquivo para apontar conceito usado antes de ser apresentado e notação ou termo que mudou entre artigos. Atualize a seção do artigo quando ele for para `pronto`. O status de cada artigo fica só no frontmatter dele.

## Artigos planejados

| Ordem | Artigo | Pasta |
|-------|--------|-------|
| 1 | Por que 2 + 3 é igual a 3 + 2? Os axiomas por trás da aritmética | `_2026/axiomas` |
| 2 | Divisibilidade e números primos ([#1](https://github.com/joaovitorwitt/articles/issues/1)) | `_2026/divisibilidade_primos` |
| 3 | Por que um número elevado a zero dá 1? Potências e raízes ([#2](https://github.com/joaovitorwitt/articles/issues/2)) | `_2026/potencias_raizes` |

A série se intercala com `fisica-basica` e `computacao` numa trilha linear: axiomas → divisibilidade (#1) → potências (#2) → bases numéricas (#3) → notação científica e SI (#4) → ponto flutuante (#5). Um artigo pode usar o que qualquer artigo anterior da trilha apresentou.

> **Extensão:** o artigo 1 ficou longo (cerca de 25 minutos de leitura) porque o escopo dele foi fixado no `CLAUDE.md`. Os próximos devem ser mais curtos, um tópico por artigo. *(Origem: axiomas, v2 #7)*

## O que cada artigo apresentou

### 1. Axiomas (`_2026/axiomas`)

- **Conceitos:** conjunto, elemento, conjunto numérico; naturais, inteiros, racionais (incluindo dízimas periódicas), irracionais e reais; reta numérica; inclusão entre conjuntos; axioma, definição e teorema; postulados e noções comuns de Euclides; corpo; axiomas da soma (existência e unicidade, comutatividade, associatividade, elemento neutro, oposto); subtração como soma do oposto; axiomas da multiplicação (existência e unicidade, comutatividade, associatividade, neutro com $1 \neq 0$, inverso para $a \neq 0$, distributividade); divisão como produto pelo inverso; propriedades da igualdade (reflexiva, simétrica, transitiva, operar dos dois lados); axiomas de ordem (tricotomia, transitividade, compatibilidade com a soma e com a multiplicação por positivo); positivo e negativo.
- **Teoremas provados:** $a \cdot 0 = 0$; por que não se divide por zero; $(-1) \cdot a = -a$; $(-1) \cdot (-1) = 1$; multiplicar uma desigualdade por negativo a inverte; irracionalidade de $\sqrt{2}$ (quadro opcional).
- **Notação:** $\mathbb{N}$ (com zero), $\mathbb{N}^*$ e o asterisco em geral, $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{I}$, $\mathbb{R}$; $\in$, $\subset$, $\cup$; conjunto por propriedade com a barra "tal que"; $a \cdot b$, $a \times b$ e justaposição $3x$; $\frac{1}{a}$ e $a^{-1}$; $<$, $>$, $\leq$, $\geq$.
- **Termos:** oposto (aditivo), inverso (multiplicativo), elemento neutro, comutatividade, associatividade, distributividade, contraexemplo, sistema posicional e aditivo.
- **Deixado como desafio ao leitor:** $(-a) \cdot (-b) = a \cdot b$ e $(-a) \cdot b = -(a \cdot b)$.

### 2. Os átomos da aritmética: divisibilidade e números primos (`_2026/divisibilidade_primos`)

- **Conceitos:** divisão euclidiana (quociente e resto, com $0 \leq r < |b|$, inclusive para negativos); valor absoluto; divisor e múltiplo; pares e ímpares; critérios de divisibilidade por 2, 3, 5, 9 e 10; número primo e composto (0 e 1 não são nem um nem outro); crivo de Eratóstenes; infinitude dos primos; decomposição em fatores primos; máximo divisor comum, primos entre si, algoritmo de Euclides; mínimo múltiplo comum; fração irredutível.
- **Teoremas provados:** teorema das parcelas (se $d \mid a$ e $d \mid b$, então $d \mid (a \pm b)$); critérios por 2, 5 e 10 (último algarismo) e por 3 e 9 (soma dos algarismos, pelo sistema posicional); o crivo até 100 pode parar no 7; todo número maior que 1 tem divisor primo; existem primos fora de qualquer lista finita (*Elementos* IX.20); existência da decomposição em primos; $\text{mdc}(a, b) = \text{mdc}(b, r)$, que justifica o algoritmo de Euclides.
- **Enunciados sem prova completa:** a divisão euclidiana (ideia pela reta numérica); unicidade da decomposição (Teorema Fundamental da Aritmética), explicada a partir de *Elementos* VII.30 (primo que divide um produto divide um dos fatores); $\text{mdc}(a, b) \cdot \text{mmc}(a, b) = a \cdot b$, justificada pela fatoração.
- **Notação:** $|b|$ ($\lvert b \rvert$ em tabelas); $a \mid b$ e $a \nmid b$; $\text{mdc}(a, b)$ e $\text{mmc}(a, b)$, em minúsculas; índices $p_1, p_2, \dots, p_k$. Produtos de fatores repetidos ainda escritos por extenso ($2 \cdot 2 \cdot 3$): as potências vêm no artigo seguinte.
- **Termos:** quociente, resto, divisor, múltiplo, primo, composto, primos entre si, crivo, fração irredutível, índice, teorema das parcelas.
- **Gancho deixado para depois:** a divisão euclidiana volta em bases numéricas (#3); as frações irredutíveis voltam no ponto flutuante (#5).

### 3. Por que um número elevado a zero dá 1? Potências e raízes (`_2026/potencias_raizes`)

- **Conceitos:** potência de expoente natural, definida por recorrência; base, expoente e potência; princípio da indução (informal, pela "escada" e pelos "dominós"); $a^0 = 1$ e $a^{-n} = \frac{1}{a^n}$ como definições que preservam as propriedades; $0^0$ como caso sem consenso; raiz $n$-ésima, com índice e radicando; módulo, definido por casos (o mesmo valor absoluto do artigo 2); expoente fracionário $a^{\frac{m}{n}}$ para $a > 0$; simplificação de raízes pela fatoração em primos; racionalização simples; soma $1 + 2 + \dots + 2^{n-1} = 2^n - 1$ (tabuleiro de xadrez).
- **Teoremas provados:** $a^m \cdot a^n = a^{m+n}$, $(a^m)^n = a^{m \cdot n}$, $(a \cdot b)^n = a^n \cdot b^n$ e o quociente de mesma base; $\sqrt{a^2} = |a|$; $\sqrt{a \cdot b} = \sqrt{a} \cdot \sqrt{b}$ para $a, b \geq 0$; um quadrado nunca é negativo; um produto de reais só dá zero se um dos fatores for zero.
- **Aceito sem prova:** a existência da raiz $n$-ésima de um real positivo.
- **Notação:** $a^n$, $a^0$, $a^{-n}$, $a^{\frac{m}{n}}$; $\sqrt{a}$ (sempre não negativa) e $\sqrt[n]{a}$; $-a^n = -(a^n)$, com base negativa entre parênteses; $|a|$.
- **Termos:** base, expoente, potência, definição por recorrência, princípio da indução, forma indeterminada, raiz quadrada, índice, radicando, módulo, racionalização.
- **Erros clássicos mostrados:** $-2^2$ contra $(-2)^2$; $(a + b)^2 \neq a^2 + b^2$; $\sqrt{a + b} \neq \sqrt{a} + \sqrt{b}$; $\sqrt{x^2} = x$.
- **Deixado como desafio ao leitor:** as propriedades com expoentes inteiros quaisquer.
- **Gancho deixado para depois:** as potências da base voltam em bases numéricas (#3), e as potências de 10 voltam na notação científica (#4).
