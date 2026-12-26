# Série: Matemática Básica

Base principal: livro de Matemática Básica do VSH Lins. Artigos curtos, um tópico por artigo.

O revisor usa este arquivo para apontar conceito usado antes de ser apresentado e notação ou termo que mudou entre artigos. Atualize a seção do artigo quando ele for para `pronto`. O status de cada artigo fica só no frontmatter dele.

## Artigos planejados

| Ordem | Artigo | Pasta |
|-------|--------|-------|
| 1 | Por que 2 + 3 é igual a 3 + 2? Os axiomas por trás da aritmética | `_2026/axiomas` |
| 2 | Divisibilidade e números primos ([#1](https://github.com/joaovitorwitt/articles/issues/1)) | `_2026/divisibilidade_primos` |
| 3 | Por que um número elevado a zero dá 1? Potências e raízes ([#2](https://github.com/joaovitorwitt/articles/issues/2)) | `_2026/potencias_raizes` |
| 4 | Subiu 10% e caiu 10%: voltou ao mesmo preço? Frações, razão e porcentagem ([#29](https://github.com/joaovitorwitt/articles/issues/29)) | `_2026/fracoes_porcentagem` |
| 5 | Por que chutar errado dá a resposta certa? Equações e inequações do 1º grau ([#30](https://github.com/joaovitorwitt/articles/issues/30)) | `_2026/equacoes_1grau` |
| 6 | O que o taxímetro calcula? Funções e gráficos ([#41](https://github.com/joaovitorwitt/articles/issues/41)) | `_2026/funcoes` |
| 7 | Quando a bola volta ao chão? Equação do 2º grau ([#43](https://github.com/joaovitorwitt/articles/issues/43)) | `_2026/equacao_2_grau` |
| 8 | Em quanto tempo uma dívida dobra? Exponencial e logaritmo ([#47](https://github.com/joaovitorwitt/articles/issues/47)) | `_2026/exponencial_logaritmo` |
| 9 | Como medir uma pirâmide sem subir nela? Pitágoras e trigonometria ([#61](https://github.com/joaovitorwitt/articles/issues/61)) | `_2026/pitagoras_trigonometria` |
| 10 | O que o velocímetro mede num instante? Limite e derivada ([#65](https://github.com/joaovitorwitt/articles/issues/65)) | `_2026/limite_derivada` |
| 11 | Como somar de 1 a 100 sem somar cem vezes? Progressões aritméticas e geométricas ([#86](https://github.com/joaovitorwitt/articles/issues/86)) | `_2026/progressoes` |
| 12 | Como derivar sem calcular o limite toda vez? Regras de derivação ([#89](https://github.com/joaovitorwitt/articles/issues/89)) | `_2026/regras_derivacao` |
| 13 | Quantas senhas existem? Análise combinatória e a arte de contar sem listar ([#92](https://github.com/joaovitorwitt/articles/issues/92)) | `_2026/combinatoria` |
| 14 | Por que uma volta tem 360 graus? Radianos e o círculo trigonométrico ([#94](https://github.com/joaovitorwitt/articles/issues/94)) | `_2026/radianos` |
| 15 | Por que 23 pessoas bastam para repetir um aniversário? Probabilidade ([#96](https://github.com/joaovitorwitt/articles/issues/96)) | `_2026/probabilidade` |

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

### 4. Subiu 10% e caiu 10%: voltou ao mesmo preço? Frações, razão e porcentagem (`_2026/fracoes_porcentagem`)

- **Conceitos:** fração como $a \cdot \frac{1}{b}$, numerador e denominador; frações unitárias egípcias; frações iguais e simplificação; denominador sempre positivo (sinal no numerador); multiplicação, divisão ("inverte e multiplica"), soma e subtração (com o mmc como menor denominador comum); comparação de frações; razão; proporção, extremos e meios; grandezas diretamente e inversamente proporcionais; regra de três direta e inversa; porcentagem como razão de denominador 100; fator de aumento $1 + \frac{p}{100}$ e de desconto $1 - \frac{p}{100}$; variação percentual $\frac{y - x}{x}$; pontos percentuais.
- **Teoremas provados:** unicidade do inverso; $\frac{1}{b} \cdot \frac{1}{d} = \frac{1}{b \cdot d}$; $\frac{a}{b} \cdot \frac{c}{d} = \frac{a \cdot c}{b \cdot d}$; $\frac{a \cdot k}{b \cdot k} = \frac{a}{b}$; $\frac{a}{b} = \frac{c}{d}$ se, e só se, $a \cdot d = b \cdot c$; o inverso de $\frac{c}{d}$ é $\frac{d}{c}$; soma com mesmo denominador pela distributividade; para $b, d > 0$, $\frac{a}{b} < \frac{c}{d}$ se, e só se, $a \cdot d < b \cdot c$ (com o inverso de um positivo positivo e $1 > 0$); aumentos e descontos seguidos se multiplicam; $(1 + t)(1 - t) = 1 - t^2$, então subir e descer a mesma porcentagem sempre faz perder.
- **Erros clássicos mostrados:** $\frac{a}{b} + \frac{c}{d} \neq \frac{a + c}{b + d}$; multiplicação cruzada com denominador negativo; regra de três entre grandezas que não são proporcionais; confundir pontos percentuais com porcentagem.
- **História:** Papiro de Rhind (Ahmes, por volta de 1650 a.C., cópia de um texto uns 200 anos mais velho), os seis problemas dos pães, $\frac{9}{10} = \frac{2}{3} + \frac{1}{5} + \frac{1}{30}$, o $\frac{2}{3}$ com hieróglifo próprio e a tabela de dobros ($\frac{2}{5} = \frac{1}{3} + \frac{1}{15}$); Euclides, razão (V, def. 3) e "parte" (VII, def. 3); a barra de fração (al-Hassar, por volta de 1200; Fibonacci); o símbolo $\%$ e o manuscrito italiano de por volta de 1425.
- **Notação:** $p\%$ (escrito `\%` dentro do LaTeX); $\div$ entre frações; $t = \frac{p}{100}$ para encurtar; valores em dinheiro como "$200$ reais", sem o cifrão.
- **Termos:** numerador, denominador, fração unitária, simplificar, multiplicação cruzada, razão, proporção, extremos, meios, diretamente e inversamente proporcionais, regra de três, porcentagem, fator, variação percentual, ponto percentual.
- **Python:** `fractions.Fraction` (forma irredutível, denominador positivo), `Fraction(0.1)` contra `Fraction('0.1')`, `1.1 * 0.9` contra o fator exato.
- **Fora do escopo, deixado para depois:** juros compostos (precisam de exponencial), resolver equações (gancho para o próximo artigo da série, equações e inequações do 1º grau), grandezas proporcionais em gráfico (funções).

### 5. Por que chutar errado dá a resposta certa? Equações e inequações do 1º grau (`_2026/equacoes_1grau`)

- **Conceitos:** equação, incógnita, solução (raiz), resolver; conferir na equação original; equações equivalentes; operar dos dois lados como balança (somar qualquer número, multiplicar por número diferente de zero); "passar para o outro lado" como somar o oposto ou multiplicar pelo inverso; equação do 1º grau $ax + b = 0$ com $a \neq 0$, coeficientes; o caso $a = 0$ (sem solução ou todo real); falsa posição; incógnita dos dois lados; eliminar frações multiplicando pelo mmc; isolar uma letra numa fórmula; roteiro de 5 passos para montar a equação de um problema; inequação; multiplicar por negativo vira o sentido; testar um ponto de dentro e um de fora; intervalos fechado, aberto, semiaberto e sem fim; $\pm\infty$ como símbolo, não número.
- **Resultados provados:** $ax + b = 0$ com $a \neq 0$ tem solução única $-\frac{b}{a}$ (existência e unicidade); a falsa posição funciona em $a \cdot x = c$ (o resultado é proporcional ao chute) e falha quando há número somado; $t = \frac{v - v_0}{a}$ a partir de $v = v_0 + at$.
- **História:** o problema de Ahmes (quantidade e sua quarta parte dão 15, chute 4, fator 3) e a falsa posição no Papiro de Rhind, sem o número do problema (o MacTutor dá 24 numa página e 26 noutra); al-Khwarizmi (por volta de 780 a 850), a Casa da Sabedoria de al-Mamun, *Hisab al-jabr w'al-muqabala*, *al-jabr* (completar) e *al-muqabala* (equilibrar), tudo em palavras, origem de "álgebra" e "algoritmo"; Recorde (1510–1558), *The Whetstone of Witte* (1557) e o sinal $=$.
- **Notação:** $[a, b]$, $(a, b)$, $[a, b)$, $(a, b]$, $(a, +\infty)$, $(-\infty, b]$, com o aviso de $]a, b[$; $\Rightarrow$ entre passos; justificativas em prosa (o site não renderiza `aligned`).
- **Termos:** equação, incógnita, solução, raiz, equações equivalentes, coeficiente, equação do 1º grau, falsa posição, inequação, intervalo fechado, aberto, $\pm\infty$.
- **Python:** uma função `resolve(a, b)` com `Fraction` e os três casos do teorema; `7 * (29 / 7) - 29` dando `3.552713678800501e-15` com `float`.
- **Fora do escopo, deixado para depois:** sistemas de equações, equação do 2º grau, módulo, gráfico da reta (gancho para funções e gráficos, o próximo da série).

### 6. O que o taxímetro calcula? Funções e gráficos (`_2026/funcoes`)

- **Conceitos:** função de $A$ em $B$ (cada elemento de $A$ com exatamente um em $B$); domínio, contradomínio e imagem; diagrama de flechas; domínio natural de uma fórmula; gráfico como o conjunto dos pontos $(x, f(x))$; teste da reta vertical; função afim $f(x) = ax + b$, valor inicial $b$ e inclinação $a$; crescente, decrescente e constante; raiz (zero) da função; comparar duas funções pelo cruzamento dos gráficos; função pura.
- **Resultados provados:** $f(x + 1) = f(x) + a$; $\frac{f(x_2) - f(x_1)}{x_2 - x_1} = a$, o que determina a função afim por dois pontos; crescente, decrescente ou constante pelo sinal de $a$; raiz única $-\frac{b}{a}$ quando $a \neq 0$.
- **Aceito sem prova:** o gráfico da função afim é uma reta.
- **História:** Oresme (1323–1382); Descartes, *La Géométrie* (1637); Leibniz (1673); Johann Bernoulli (1694); Euler ($f(x)$ em 1734, "expressão analítica" em 1748, dependência em 1755); Fourier (1822); Dirichlet (definição de 1837; a função $0$ nos racionais e $1$ nos irracionais).
- **Notação:** $f: A \to B$, $f(x)$, $D(f)$, $\text{Im}(f)$; $a$ e $b$ na função afim; $x(t) = x_0 + vt$.
- **Termos:** função, domínio, contradomínio, imagem, gráfico, função afim, valor inicial, inclinação, crescente, decrescente, constante, raiz, zero.
- **Python:** `def`, `return`, `global`; função pura; `random.randint`; `ZeroDivisionError`.
- **Fora do escopo, deixado para depois:** função quadrática (gancho para a equação do 2º grau), exponencial e logaritmo, função inversa e composta, limite.

### 7. Quando a bola volta ao chão? Equação do 2º grau (`_2026/equacao_2_grau`)

- **Conceitos:** equação do 2º grau e coeficientes; produtos notáveis; colocar em evidência; completar o quadrado; discriminante; raízes; função quadrática, parábola, concavidade, vértice, mínimo e máximo, simetria; cancelamento em ponto flutuante.
- **Resultados provados:** $(a \pm b)^2 = a^2 \pm 2ab + b^2$ e $(a + b)(a - b) = a^2 - b^2$; a fórmula resolutiva; número de raízes reais pelo sinal de $\Delta$; soma $-\frac{b}{a}$ e produto $\frac{c}{a}$; $f(x) = a(x + \frac{b}{2a})^2 - \frac{\Delta}{4a}$; vértice.
- **História:** tábua babilônica (retângulo de área 60); al-Khwarizmi e $x^2 + 10x = 39$; Brahmagupta; Sridhara e Bhaskara II; *Elementos* II.4.
- **Notação:** $\Delta = b^2 - 4ac$; $x_1$ e $x_2$; vértice $(x_v, y_v)$; $\pm$ e $\mp$.
- **Termos:** produtos notáveis, discriminante, parábola, vértice, função quadrática, cancelamento.
- **Python:** `math.sqrt`, função `raizes`, a forma $\frac{2c}{-b \mp \sqrt{\Delta}}$.
- **Fora do escopo, deixado para depois:** números complexos, equações biquadradas e irracionais, inequações do 2º grau; energia (gancho para trabalho e energia).

### 8. Em quanto tempo uma dívida dobra? Exponencial e logaritmo (`_2026/exponencial_logaritmo`)

- **Conceitos:** juros simples (função afim) e compostos; função exponencial, crescimento e decaimento; por que a base é positiva e diferente de 1; logaritmo, base e logaritmando; logaritmo na base 10; mudança de base; escala logarítmica (régua de cálculo, pH); tempo de dobrar; quantos bits para $N$ valores ($\log_2 N$ arredondado para cima).
- **Resultados provados:** $f(x + 1) = a \cdot f(x)$; logaritmo do produto, do quociente e da potência; mudança de base.
- **Aceito sem prova:** $a^x$ existe para todo real $x$ e mantém as propriedades das potências; todo real positivo tem logaritmo; a monotonia da exponencial fora dos inteiros.
- **História:** Napier (1614) e a palavra "logaritmo"; Briggs, a base 10 e as tabelas de 1617 e 1624; Vlacq (1628); Bürgi (por volta de 1588, impresso em 1620); Laplace; Gunter e Oughtred.
- **Notação:** $a^x$; $\log_b x$; $\log x$ para a base 10; $\ln x$ só citado; $\approx$.
- **Termos:** juros compostos e simples, função exponencial, logaritmo, logaritmando, mudança de base, escala logarítmica, tempo de dobrar, pH.
- **Python:** `math.log`, `math.log10`, `math.log2`, o erro de `math.log(1000, 10)`, `int.bit_length()`.
- **Fora do escopo, deixado para depois:** o número $e$ e o logaritmo natural, juros contínuos, equações exponenciais; busca binária (o próximo artigo da trilha).

### 9. Como medir uma pirâmide sem subir nela? Pitágoras e trigonometria (`_2026/pitagoras_trigonometria`)

- **Conceitos:** ângulo, grau, ângulo reto, agudo e complementares; triângulo retângulo, hipotenusa e catetos; triângulos semelhantes e lados correspondentes; área do quadrado, do retângulo e do triângulo retângulo; seno, cosseno e tangente de um ângulo agudo, como razões e como funções do ângulo; ângulos notáveis; ângulo de elevação; altura de um triângulo equilátero.
- **Resultados provados:** a razão entre dois lados não depende do tamanho; $a^2 + b^2 = c^2$ (quatro triângulos num quadrado); $\cos\theta = \text{sen}(90° - \theta)$; $\text{sen}^2\theta + \cos^2\theta = 1$; $\text{tg}\,\theta = \text{sen}\,\theta / \cos\theta$; valores de $30°$, $45°$ e $60°$.
- **Aceito sem prova:** soma dos ângulos do triângulo (I.32); lados iguais opostos a ângulos iguais (I.5); lados proporcionais em triângulos semelhantes (VI.4); a recíproca de Pitágoras (I.48).
- **História:** Tales e a sombra da pirâmide; YBC 7289 e Plimpton 322; Pitágoras; Hiparco, Ptolomeu e as cordas; Aryabhata e a palavra "seno".
- **Notação:** $\alpha$, $\beta$, $\theta$; $°$; $\text{sen}$, $\cos$, $\text{tg}$; $\text{sen}^2\theta$.
- **Termos:** ângulo, grau, ângulo reto, agudo, complementares, triângulo retângulo, hipotenusa, cateto oposto, cateto adjacente, triângulos semelhantes, seno, cosseno, tangente, ângulo notável, ângulo de elevação.
- **Python:** `math.sin`, `math.cos`, `math.tan`, `math.radians`, `math.hypot`, `math.isclose`; $\pi$ citado.
- **Fora do escopo, deixado para depois:** círculo trigonométrico, ângulos obtusos, radianos, lei dos senos e dos cossenos; vetores e lançamento oblíquo (o próximo da trilha).

### 10. O que o velocímetro mede num instante? Limite e derivada (`_2026/limite_derivada`)

- **Conceitos:** limite como aproximação; limite que não existe; secante; quociente de diferenças; reta tangente; derivada num ponto e como função; aproximação pela tangente; unidade da derivada; máximo e mínimo onde a derivada zera; derivada numérica.
- **Resultados provados:** $(ax + b)' = a$; $(x^2)' = 2x$; $(ax^2 + bx + c)' = 2ax + b$, que reencontra o vértice; a tangente a $x^2$ em $1$ só toca a parábola nesse ponto; $|x|$ não tem derivada em $0$; $(x^3)' = 3x^2$ (exercício).
- **Aceito sem prova:** nas expressões em $h$ sem divisão por $h$, o limite em zero é a troca por zero.
- **História:** Fermat (máximos, mínimos e tangentes); Newton e o tratado das fluxões (out. 1666); Leibniz (1684); Keill, a Royal Society e o relatório de 1713; Berkeley (*The Analyst*, 1734); Cauchy.
- **Notação:** $\lim_{h \to 0}$; $f'(x)$; $v_m$; $h$ para o intervalo.
- **Termos:** limite, secante, tangente, quociente de diferenças, derivada.
- **Python:** derivada numérica, diferença central, erro por cancelamento.
- **Fora do escopo, deixado para depois:** definição formal de limite, regras do produto, quociente e cadeia, integral, o número $e$.

### 11. Como somar de 1 a 100 sem somar cem vezes? Progressões aritméticas e geométricas (`_2026/progressoes`)

- **Conceitos:** sequência como função dos naturais positivos; termo, índice e termo geral; progressão aritmética (PA) e razão $r$, a PA como a função afim vista nos naturais; progressão geométrica (PG) e razão $q$, a PG como a exponencial vista nos naturais; PG crescente, decrescente, alternada e constante; soma dos $n$ primeiros termos da PA e da PG; soma infinita da PG com $-1 < q < 1$, vista como aproximação (retoma o limite); dízima periódica como soma de PG; juros compostos com depósito mensal.
- **Resultados provados:** $a_n = a_1 + (n - 1) \cdot r$ e $a_n = a_1 \cdot q^{n-1}$ (contagem de passos); $a_k + a_{n+1-k} = a_1 + a_n$ e $S_n = \frac{n \cdot (a_1 + a_n)}{2}$ (soma de Gauss, a prova geral); $1 + 3 + \dots + (2n - 1) = n^2$; $S_n = a_1 \cdot \frac{q^n - 1}{q - 1}$ para $q \neq 1$ (multiplicar por $q$ e subtrair), e $S_n = n \cdot a_1$ para $q = 1$; $S = \frac{a_1}{1 - q}$ para $-1 < q < 1$ (pelo limite de $q^n$, sem formalismo); $0{,}999\dots = 1$ e $0{,}333\dots = \frac{1}{3}$.
- **Aceito sem prova:** que $q^n$ se aproxima de zero quando $-1 < q < 1$ (tabela de valores); o critério de que a soma infinita da PG só existe nesse caso.
- **História:** Gauss aos sete anos e a soma de 1 a 100 (MacTutor); Arquimedes e a *Quadratura da parábola*, o segmento de parábola vale $\frac{4}{3}$ do triângulo, com a Proposição 23 (tradução de Heath).
- **Notação:** $a_n$ com índice (avisando que $a_3$ não é $a$ vezes $3$); $r$ e $q$ para as razões; $S_n$ e $S$; $\sum_{k=1}^{n} a_k$; $2^n - 1$.
- **Termos:** sequência, termo, índice, termo geral, progressão aritmética, progressão geométrica, razão, soma dos termos, soma infinita.
- **Python:** `sum(range(...))`, a fórmula `n * (n + 1) // 2`, `sum(2**k for k in range(8))`, e a soma de $0{,}5^k$ que arredonda para `2.0`.
- **Fora do escopo, deixado para depois:** sequências recorrentes em geral (Fibonacci), séries de potências, convergência formal ($\varepsilon$-$N$), a derivada de $x^n$ pela soma da PG (regras de derivação), $2^n$ como número de subconjuntos (combinatória).

### 12. Como derivar sem calcular o limite toda vez? Regras de derivação (`_2026/regras_derivacao`)

- **Conceitos:** regras de derivação como atalho da definição; linearidade (soma e múltiplo); regra da potência para $n$ natural; derivar polinômios termo a termo; reta tangente de um polinômio; regra do produto (com a figura do retângulo); regra do quociente, via $\frac{1}{g}$; regra da potência com expoente inteiro negativo; composição e regra da cadeia (taxas que se multiplicam); pontos onde a derivada zera, com análise de sinal; otimização (a caixa de volume máximo).
- **Resultados provados:** $(f + g)' = f' + g'$; $(c \cdot f)' = c \cdot f'$; $(x^n)' = n x^{n-1}$ pela soma da PG de razão $\frac{a}{x}$; $(f \cdot g)' = f' g + f g'$; $\left(\frac{1}{g}\right)' = -\frac{g'}{g^2}$ e a regra do quociente; $(x^{-n})' = -n x^{-n-1}$; regra da cadeia no caso intuitivo ($\Delta u \neq 0$); $V(x) = x(30 - 2x)^2$ tem máximo $2000\ \text{cm}^3$ em $x = 5$.
- **Aceito sem prova:** limite da soma, do produto e do quociente como soma, produto e quociente dos limites; o caso $\Delta u = 0$ da cadeia.
- **História:** Leibniz (regra do produto em 21/11/1675, regra da potência no outono de 1676, artigo de 1684 sem demonstrações, opinião de Jacob Bernoulli); Fermat (máximos e mínimos).
- **Notação:** $(f \cdot g)'$, $f'$, $g'$; $f(g(x))$ para composição; $p'(x)$; $V(x)$; $x \neq 0$.
- **Termos:** linear (derivada linear), composição, regra da cadeia, diferença central.
- **Python:** diferença à frente e diferença central, comparadas na derivada do volume da caixa; erro de ponto flutuante com `h` muito pequeno.
- **Fora do escopo, deixado para depois:** derivadas de seno, cosseno, exponencial e logaritmo (precisam do número $e$ e dos radianos), derivação implícita, integral.

### 13. Quantas senhas existem? Análise combinatória e a arte de contar sem listar (`_2026/combinatoria`)

- **Conceitos:** análise combinatória; árvore de possibilidades; princípio multiplicativo e princípio aditivo (com a condição de casos sem sobreposição e o erro de contar duas vezes); $n^k$ para escolhas que repetem; fatorial, permutação, $0! = 1$ e o crescimento de $n!$ (custo $O(n!)$ de testar todas as ordens); arranjo; combinação; simetria $\binom{n}{k} = \binom{n}{n-k}$; dupla contagem; triângulo de Pascal e relação de Stifel; soma de cada linha igual a $2^n$ (subconjuntos e sequências de bits); binômio de Newton e coeficientes binomiais.
- **Resultados provados:** $\binom{n}{k} = \frac{n!}{k!(n-k)!}$ por dupla contagem dos arranjos; relação de Stifel por casos (a pessoa está ou não no grupo); $\sum_k \binom{n}{k} = 2^n$ contando subconjuntos de dois jeitos; $(a+b)^n = \sum_k \binom{n}{k} a^{n-k} b^k$ escolhendo em quais fatores sai o $b$; $\binom{n}{2} = 1 + 2 + \dots + (n-1)$ (exercício).
- **História:** Pascal (1623-1662), o *Tratado do triângulo aritmético* e as cartas com Fermat em 1654; Yang Hui (1261) e Jia Xian; Pingala, segundo a OpenStax; Wallis e Newton.
- **Notação:** $n!$; $A(n, k)$ para o arranjo; $\binom{n}{k}$ ("$n$ escolhe $k$"); $\sum_{k=0}^{n}$; $\cdots$.
- **Termos:** análise combinatória, árvore de possibilidades, princípio multiplicativo, princípio aditivo, fatorial, permutação, arranjo, combinação, dupla contagem, triângulo de Pascal, relação de Stifel, binômio de Newton, coeficiente binomial.
- **Python:** `math.factorial`, `math.perm`, `math.comb`; `itertools.product`, `permutations` e `combinations`; tempo de força bruta de uma senha de 8 caracteres.
- **Fora do escopo, deixado para depois:** inclusão e exclusão, permutação com elementos repetidos em geral, funções geradoras, partições; probabilidade (próximo artigo da série).

### 14. Por que uma volta tem 360 graus? Radianos e o círculo trigonométrico (`_2026/radianos`)

- **Conceitos:** o grau como convenção histórica (Hiparco, origem incerta do 360); ângulo central e arco; radiano como $\theta = \frac{s}{r}$, independente do raio; $s = r\theta$; $2\pi\ \text{rad} = 360°$ e conversão entre graus e radianos; o radiano como unidade derivada do SI de valor $1$; círculo trigonométrico (raio $1$), seno e cosseno como ordenada e abscissa do ponto, para qualquer ângulo (obtuso, negativo, maior que uma volta); quadrantes e sinais; redução ao primeiro quadrante por simetria; $\text{sen}^2\theta + \cos^2\theta = 1$ como equação do círculo; gráfico do seno e do cosseno, domínio, imagem, período e amplitude; $\text{sen}\,\theta \approx \theta$ para ângulo pequeno.
- **Resultados provados:** $2\pi\ \text{rad} = 360°$; as regras $\text{sen}(\pi - \theta)$, $\text{sen}(\pi + \theta)$, $\text{sen}(-\theta)$ e as de cosseno, por simetria; $\cos x = \text{sen}(x + \frac{\pi}{2})$; período de $A\,\text{sen}(bx)$ igual a $\frac{2\pi}{b}$; $\text{sen}\,\theta < \theta < \text{tg}\,\theta$ por áreas e $\lim_{\theta \to 0} \frac{\text{sen}\,\theta}{\theta} = 1$ pelo argumento do espremido.
- **Aceito sem prova:** a área do círculo $\pi r^2$; que o setor cobre o triângulo pequeno e cabe no grande (pelo desenho); que $\cos\theta$ tende a $1$ quando $\theta$ tende a zero.
- **História:** Hiparco (por volta de 140 a.C.), a tabela de cordas e o 360 levado à Grécia; Ptolomeu; a origem incerta do 360 (triângulo equilátero e ano de 360 dias, hipóteses); Roger Cotes (1682 a 1716) e a medida em radianos; o nome "radian", James Thomson (5/6/1873), Thomas Muir e a disputa de 1910.
- **Notação:** $\theta$ em radianos sem unidade; $\text{rad}$; $(\cos\theta,\ \text{sen}\,\theta)$; $\text{sen}(\pi - \theta)$; $A\,\text{sen}(bx)$; $s = r\theta$; $\mathbb{R}$ como domínio; $[-1, 1]$.
- **Termos:** radiano, arco, ângulo central, círculo trigonométrico, quadrante, periódica, período, amplitude, setor.
- **Python:** `math.radians`, `math.degrees`, `math.pi`, `math.sin(math.pi)` (resíduo de ponto flutuante), `math.isclose` com `abs_tol`.
- **Fora do escopo, deixado para depois:** identidades de soma e do arco duplo, lei dos senos e dos cossenos, funções inversas, números complexos, a derivada do seno; movimento circular (próximo artigo).

### 15. Por que 23 pessoas bastam para repetir um aniversário? Probabilidade (`_2026/probabilidade`)

- **Conceitos:** experimento, resultado, espaço amostral e evento como conjuntos (união, interseção, complemento, eventos mutuamente exclusivos); probabilidade clássica $\frac{n(E)}{n(S)}$ com resultados igualmente prováveis, e a hipótese como fonte de erro (soma de dois dados); probabilidade condicional como espaço amostral reduzido; regra do produto; eventos independentes, e exclusivo não é independente; o paradoxo do aniversário (complemento e arranjo); o problema dos três portões (Monty Hall), com simulação; frequência relativa e lei dos grandes números (só a ideia); falácia do apostador; falso positivo em exame, com números inventados; o problema dos pontos numa versão simples.
- **Resultados provados:** $0 \leq P(E) \leq 1$, $P(S) = 1$ e $P(\varnothing) = 0$; $P(\overline{E}) = 1 - P(E)$; $P(E \cup F) = P(E) + P(F) - P(E \cap F)$, por contagem; a regra do produto, a partir da definição de condicional; $P(\text{alguma repetição}) = 1 - \frac{A(365, n)}{365^n}$, com $n = 23$ dando cerca de $50{,}7\%$; trocar de porta nos três portões ganha com chance $\frac{2}{3}$.
- **Aceito sem prova:** a lei dos grandes números.
- **História:** Cardano (1501-1576) e o *Liber de Ludo Aleae* (concluído em 1563 ou antes, publicado em 1663); as cinco cartas de Pascal e Fermat no verão de 1654, o problema dos dados e o problema dos pontos.
- **Notação:** espaço amostral $S$; $n(E)$; $P(E)$; complemento $\overline{E}$; $P(A \mid B)$ (a barra lê-se "dado que"); $E \cap F$ e $E \cup F$.
- **Termos:** probabilidade, experimento, espaço amostral, evento, complemento, mutuamente exclusivos, probabilidade condicional, regra do produto, independentes, frequência relativa, lei dos grandes números, falácia do apostador, falso positivo.
- **Python:** `itertools.product` para o espaço amostral de dois dados; `math.perm` no aniversário; `random.seed`, `random.random`, `random.randrange` nas simulações; gerador Mersenne Twister, determinístico, e `secrets` para segurança.
- **Fora do escopo, deixado para depois:** variáveis aleatórias, esperança e variância, distribuições binomial e normal, teorema de Bayes em geral, prova da lei dos grandes números; estatística (próximo passo da trilha).
