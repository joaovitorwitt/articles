---
titulo: "Em quanto tempo uma dívida dobra? Exponencial e logaritmo"
slug: em-quanto-tempo-uma-divida-dobra-exponencial-e-logaritmo
descricao: "Juros compostos, função exponencial e logaritmo explicados a partir de uma dívida que cresce 15% ao mês, com as propriedades provadas e um pouco de história."
serie: matematica-basica
ordem: 8
tags: [matemática]
requisitos: [por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes, existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario, subiu-10-e-caiu-10-voltou-ao-mesmo-preco-fracoes-razao-e-porcentagem, o-que-o-taximetro-calcula-funcoes-e-graficos]
data: "2026-12-19"
status: pronto
---

Suponha que você deve $1000$ reais no cartão, com juros de $15\%$ ao mês, e não paga nada. Em quanto tempo a dívida vira $2000$?

A conta que muita gente faz de cabeça é $100 \div 15$: quase sete meses. A resposta certa é cinco. Os juros de cada mês são cobrados também sobre os juros dos meses anteriores, e a dívida anda mais rápido do que parece.

Já sabemos calcular a dívida depois de um número de meses. O que não sabemos é o caminho de volta: começar no valor e chegar ao número de meses. Para isso precisamos de um número novo, o **logaritmo**, que nasceu há mais de 400 anos para poupar o trabalho dos astrônomos.

Então pegue papel e caneta, e vamos lá.

## Juros sobre juros

No [artigo de frações e porcentagem](/articles/subiu-10-e-caiu-10-voltou-ao-mesmo-preco-fracoes-razao-e-porcentagem) vimos que aumentar um valor em $15\%$ é multiplicá-lo pelo fator $1{,}15$, e que aumentos seguidos se multiplicam. Então a nossa dívida, mês a mês, fica assim:

| Meses | Fator | Dívida (reais) |
|:---:|:---:|:---:|
| $0$ | $1$ | $1000{,}00$ |
| $1$ | $1{,}15$ | $1150{,}00$ |
| $2$ | $1{,}15^2$ | $1322{,}50$ |
| $3$ | $1{,}15^3$ | $1520{,}88$ |
| $4$ | $1{,}15^4$ | $1749{,}01$ |
| $5$ | $1{,}15^5$ | $2011{,}36$ |

Depois de $n$ meses, o fator é $1{,}15$ multiplicado por ele mesmo $n$ vezes, ou seja, $1{,}15^n$. No caso geral, uma quantia $C$ que cresce a uma taxa $i$ por período vale, depois de $n$ períodos,

$$C \cdot (1 + i)^n$$

em que $i$ é a taxa escrita como número ($15\%$ é $i = 0{,}15$). Isso é o regime de **juros compostos**: os juros entram na conta e passam a render juros também.

### E se os juros fossem simples?

Nos **juros simples**, a taxa incide sempre sobre o valor original. Os $15\%$ viram $150$ reais fixos por mês, e a dívida depois de $n$ meses é

$$S(n) = 1000 + 150n$$

Essa é uma [função afim](/articles/o-que-o-taximetro-calcula-funcoes-e-graficos): valor inicial $1000$, inclinação $150$, gráfico em linha reta. Ela dobra quando $150n = 1000$, em quase sete meses (a conta de cabeça do começo).

A diferença parece pequena no início e depois fica enorme. Em um ano, a dívida com juros simples chega a $2800$ reais. Com juros compostos, passa de $5350$.

## A função exponencial

Na função afim, a variável é multiplicada por um número. Em $1{,}15^n$, a variável está no **expoente**. Essa troca de lugar muda tudo.

Uma **função exponencial** é uma função da forma

$$f(x) = a^x$$

em que a base $a$ é um número real positivo e diferente de $1$, e o domínio são todos os reais.

No [artigo de potências e raízes](/articles/por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes), demos sentido a $a^x$ quando $x$ é natural, inteiro negativo ou fração (com $a > 0$). Falta o caso irracional, como $2^{\sqrt{2}}$. A ideia é usar frações cada vez mais próximas de $\sqrt{2}$: $2^{1{,}4}$, depois $2^{1{,}41}$, depois $2^{1{,}414}$. Os resultados se acumulam em torno de um número, e esse número é $2^{\sqrt{2}}$. Fazer isso com rigor pede ferramentas que ainda não temos, então vamos aceitar duas coisas sem prova: $a^x$ existe para todo real $x$, e as propriedades que provamos para expoentes naturais continuam valendo:

$$a^x \cdot a^y = a^{x+y} \qquad \frac{a^x}{a^y} = a^{x-y} \qquad (a^x)^y = a^{x \cdot y}$$

### Por que a base é positiva?

Com base negativa, a função ficaria cheia de buracos. $(-2)^2$ é $4$, mas $(-2)^{\frac{1}{2}}$ seria a raiz quadrada de $-2$, que não existe entre os reais. Com base zero, $0^{-1}$ pediria uma divisão por zero.

E a base $1$ fica de fora por ser sem graça: $1^x = 1$ para qualquer $x$. É uma função constante.

### Crescer e encolher

Aumente o expoente em uma unidade:

$$f(x + 1) = a^{x+1} = a \cdot a^x = a \cdot f(x)$$

Cada passo de $1$ na entrada **multiplica** a resposta por $a$. Compare com a função afim, em que cada passo **soma** a mesma quantidade. Essa frase resume a diferença entre as duas.

Se $a > 1$, multiplicar por $a$ aumenta, e a função é crescente. Se $0 < a < 1$, multiplicar por $a$ diminui, e a função é decrescente. (Entre expoentes inteiros, a prova sai de $a^{n+1} - a^n = a^n \cdot (a - 1)$, que tem o sinal de $a - 1$. Para os demais reais, vamos aceitar.)

Um exemplo que encolhe: um carro que perde $20\%$ do valor a cada ano tem o preço multiplicado por $0{,}8$ todo ano. Depois de $t$ anos, sobra a fração $0{,}8^t$ do preço original. Em três anos, $0{,}8^3 = 0{,}512$, pouco mais da metade (e não $40\%$, como daria tirar $20$ pontos por ano).

Repare também que $a^x$ nunca é zero nem negativo. O carro fica cada vez mais barato, mas não chega a valer nada.

![Gráficos de 2 elevado a x e de logaritmo de x na base 2, um o espelho do outro em relação à reta y igual a x. A exponencial passa por (0, 1), (1, 2), (2, 4) e (3, 8); o logaritmo passa pelos pontos com as coordenadas trocadas.](imagens/exp-log.svg)

*A curva de $2^x$ e, espelhada na reta tracejada, a curva de que vamos falar agora.*

## A pergunta ao contrário

A exponencial responde: dado o expoente, qual é a potência? Agora queremos o inverso: dada a potência, qual era o expoente?

$2$ elevado a quanto dá $8$? Essa é fácil: $3$. A resposta a essa pergunta se chama **logaritmo de $8$ na base $2$**, e se escreve $\log_2 8 = 3$.

Em geral, para uma base $b > 0$ com $b \neq 1$, e um número $x > 0$,

$$\log_b x = y \quad \text{se, e somente se,} \quad b^y = x$$

O $b$ é a **base** e o $x$ é o **logaritmando**. Ler $\log_b x$ como "a que expoente eu elevo $b$ para chegar em $x$?" resolve quase tudo:

- $\log_2 32 = 5$, porque $2^5 = 32$;
- $\log_{10} 1000 = 3$, porque $10^3 = 1000$;
- $\log_{10} 0{,}01 = -2$, porque $10^{-2} = \frac{1}{100}$;
- $\log_4 8 = \frac{3}{2}$, porque $4^{\frac{3}{2}} = (\sqrt{4})^3 = 8$.

Dois casos valem para qualquer base: $\log_b 1 = 0$, porque $b^0 = 1$, e $\log_b b = 1$, porque $b^1 = b$. E a própria definição diz que $b^{\log_b x} = x$: o logaritmo é o expoente que faz essa conta voltar para o $x$.

A restrição $x > 0$ vem da exponencial. Como $b^y$ é sempre positivo, não existe expoente que produza $0$ ou $-4$. Então $\log_2 0$ e $\log_2 (-4)$ não são números reais.

E para os outros positivos, o expoente existe mesmo? Vamos aceitar que sim. E ele é um só, porque a exponencial é sempre crescente ou sempre decrescente, e nunca passa duas vezes pela mesma altura.

No gráfico, isso é uma troca de coordenadas. Se o ponto $(3, 8)$ está na curva de $2^x$, o ponto $(8, 3)$ está na curva de $\log_2 x$. Trocar as coordenadas de um ponto é espelhá-lo na reta $y = x$, e por isso as duas curvas da figura são uma o reflexo da outra.

### A base 10

A base $10$ é tão usada que ganhou um atalho: $\log x$, sem número embaixo, quer dizer $\log_{10} x$. Os outros logaritmos vêm sempre com a base escrita, como $\log_2 x$. (Existe também o $\ln x$, o logaritmo natural, que usa como base um número chamado $e$. Ele fica para outro dia.)

## Propriedades

Um logaritmo é um expoente. Então cada propriedade das potências vira uma propriedade dos logaritmos, só que lida ao contrário.

Nas provas abaixo, $b$ é uma base válida e $x$ e $y$ são positivos. Chame $u = \log_b x$ e $v = \log_b y$, o que é o mesmo que dizer $x = b^u$ e $y = b^v$.

### O produto vira soma

**Teorema.** $\log_b (x \cdot y) = \log_b x + \log_b y$.

**Prova.** Multiplicando os dois números,

$$x \cdot y = b^u \cdot b^v = b^{u+v}$$

Ou seja, o expoente que leva $b$ até $x \cdot y$ é $u + v$.

Exemplo: $\log_2 (8 \cdot 32) = 3 + 5 = 8$, e de fato $8 \cdot 32 = 256 = 2^8$.

### O quociente vira subtração

**Teorema.** $\log_b \dfrac{x}{y} = \log_b x - \log_b y$.

**Prova.** $\dfrac{x}{y} = \dfrac{b^u}{b^v} = b^{u-v}$.

### O expoente desce

**Teorema.** Para qualquer real $r$, $\log_b (x^r) = r \cdot \log_b x$.

**Prova.** $x^r = (b^u)^r = b^{r \cdot u}$.

É a propriedade que vai resolver a nossa dívida, porque ela tira a incógnita lá de cima. Ela também transforma raiz em divisão: como $\sqrt{x} = x^{\frac{1}{2}}$, temos $\log_b \sqrt{x} = \frac{1}{2} \log_b x$.

Um aviso: não existe propriedade para o logaritmo de uma **soma**. $\log (10 + 10) = \log 20$, que é mais ou menos $1{,}3$, enquanto $\log 10 + \log 10 = 2$.

### Trocar de base

A calculadora não tem um botão para cada base. Para isso existe a **mudança de base**.

**Teorema.** Para outra base válida $c$,

$$\log_b x = \frac{\log_c x}{\log_c b}$$

**Prova.** Seja $u = \log_b x$, de modo que $b^u = x$. Tirando o logaritmo na base $c$ dos dois lados e descendo o expoente, fica $u \cdot \log_c b = \log_c x$. Como $b \neq 1$, o número $\log_c b$ não é zero, e podemos dividir por ele.

Com isso, um único tipo de logaritmo basta para calcular todos.

## A máquina de calcular dos astrônomos

Hoje o logaritmo aparece na escola como o inverso da exponencial. Mas ele foi inventado para outra coisa: fazer conta.

### Napier

John Napier (1550–1617) era um proprietário de terras escocês que fazia matemática nas horas vagas. Em 1614, publicou em latim uma descrição da sua invenção, *Mirifici logarithmorum canonis descriptio*. No prefácio, explica o motivo: nada atrapalhava mais quem calculava do que multiplicar, dividir e extrair raízes de números grandes, que além de demorar davam margem a muitos erros.

A saída dele era uma tabela. Se o produto vira soma, basta consultar o logaritmo de cada número, somar e procurar na tabela a quem pertence o resultado. Multiplicar, que é demorado, vira somar, que é rápido.

Os logaritmos de Napier não eram bem os nossos (o de $1$ não dava zero, por exemplo). Ele também inventou a palavra *logarithmus*, juntando os termos gregos *logos* e *arithmos*. A leitura mais comum é "número de razão", embora o próprio Napier não tenha explicado a escolha.

### Briggs e a base 10

Henry Briggs (1561–1630), professor de geometria em Londres, leu o livro e ficou encantado. No verão de 1615, fez a viagem até a Escócia, pelo menos quatro dias a cavalo e de carruagem, e passou um mês com Napier. Das conversas saiu a versão mais prática: logaritmos na base $10$, com $\log 1 = 0$.

Briggs publicou uma primeira tabela em 1617 e, em 1624, a *Arithmetica Logarithmica*, com os logaritmos dos números de $1$ a $20\,000$ e de $90\,000$ a $100\,000$, calculados com 14 casas decimais. Tudo à mão. O buraco no meio foi preenchido numa edição de 1628, impressa na Holanda por Adriaan Vlacq.

### Bürgi

Enquanto isso, o suíço Jost Bürgi (1552–1632), relojoeiro e construtor de instrumentos, tinha chegado à mesma ideia por conta própria, provavelmente por volta de 1588. Ele guardou para si por muito tempo. Suas tabelas só foram impressas em 1620, por insistência de Kepler, seis anos depois do livro de Napier.

Quase dois séculos mais tarde, o francês Laplace resumiu o efeito da invenção: ao encurtar o trabalho, os logaritmos dobraram a vida do astrônomo.

### Fazendo conta com logaritmo

Dá para sentir o gosto da coisa com dois valores, arredondados em cinco casas: $\log 2 \approx 0{,}30103$ e $\log 3 \approx 0{,}47712$.

Só com eles já saem vários outros. $\log 6 = \log 2 + \log 3 \approx 0{,}77815$. E $\log 5 = \log \frac{10}{2} = 1 - \log 2 \approx 0{,}69897$.

Quantos algarismos tem $2^{64}$? Descendo o expoente,

$$\log (2^{64}) = 64 \cdot \log 2 \approx 19{,}27$$

Então $2^{64}$ está entre $10^{19}$ e $10^{20}$, e tem $20$ algarismos. Ninguém precisou fazer as 63 multiplicações.

### Somar comprimentos

A tabela ainda pedia consulta. Em 1620, o inglês Edmund Gunter desenhou os logaritmos numa régua: cada número fica a uma distância do $1$ proporcional ao seu logaritmo. Na década seguinte, William Oughtred pôs duas dessas réguas para deslizar uma sobre a outra, e nasceu a **régua de cálculo**.

![Duas réguas com escala logarítmica. A de baixo está deslocada de modo que o seu 1 fica embaixo do 2 da de cima; assim, o seu 3 fica embaixo do 6.](imagens/regua.svg)

*Somar o comprimento do $2$ com o comprimento do $3$ leva ao $6$.*

Repare que a distância de $1$ a $2$ é igual à de $2$ a $4$ e à de $4$ a $8$. Nessa régua, passos iguais não somam a mesma quantidade, mas multiplicam pelo mesmo número.

## Escalas logarítmicas

Essa ideia é útil sempre que uma grandeza varia de valores minúsculos a valores enormes. Numa **escala logarítmica**, cada passo multiplica.

O exemplo mais conhecido é o **pH**, que mede o quanto uma solução é ácida. Ele é definido a partir da concentração de íons hidrônio, $[\text{H}_3\text{O}^+]$, em mols por litro:

$$\text{pH} = -\log [\text{H}_3\text{O}^+]$$

Na água pura a $25\ ^\circ\text{C}$, essa concentração é $10^{-7}$, e o pH é $7$. O sinal de menos está ali para o resultado sair positivo, já que o logaritmo de um número menor que $1$ é negativo.

Como a base é $10$, cada unidade de pH é um fator de dez. Uma solução de pH $4$ é dez vezes mais ácida que uma de pH $5$, e cem vezes mais que uma de pH $6$. (Por causa do sinal de menos, quanto menor o pH, mais ácida a solução.)

## Quantos bits?

No [artigo de bases numéricas](/articles/existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario), vimos que $n$ bits guardam $2^n$ valores diferentes. A pergunta prática costuma ser a contrária: para distinguir $N$ coisas, quantos bits preciso?

A resposta é o menor natural $n$ com $2^n \geq N$, ou seja, $\log_2 N$ arredondado para cima. Para $1000$ coisas, $\log_2 1000 \approx 9{,}97$, então são $10$ bits (que dão conta de $1024$).

Cada bit a mais dobra o que cabe. Lido ao contrário: dobrar a quantidade de coisas custa só um bit. Um milhão de itens cabem em $20$ bits e um bilhão, em $30$. O logaritmo cresce muito devagar, e é essa lentidão que faz dele a medida de vários algoritmos rápidos.

## De volta ao cartão

Agora temos o que faltava. A dívida dobra quando

$$1{,}15^n = 2$$

Tirando o logaritmo dos dois lados e descendo o expoente, $n \cdot \log 1{,}15 = \log 2$, e portanto

$$n = \frac{\log 2}{\log 1{,}15} \approx \frac{0{,}30103}{0{,}06070} \approx 4{,}96$$

Como os juros da nossa dívida entram uma vez por mês, o dobro aparece na cobrança do quinto mês, como na tabela.

Repare que o valor da dívida sumiu da conta. Os $1000$ reais dobram no mesmo tempo que $50$ ou que um milhão. O **tempo de dobrar** depende só da taxa. E, se ele é de uns cinco meses, em dez a dívida é mais ou menos o quádruplo e em quinze, umas oito vezes maior.

> **Para programadores: cuidado com `math.log`**
>
> Em Python, `math.log(x)`, com um argumento só, é o logaritmo natural, e não o de base 10. Para as bases mais comuns existem `math.log10` e `math.log2`. Para as outras, `math.log(x, b)` faz a mudança de base: calcula `log(x)/log(b)`, com os dois logaritmos naturais.
>
> Como cada um deles é arredondado (veja o [artigo de ponto flutuante](/articles/como-o-computador-guarda-numeros-com-virgula)), o resultado pode sair torto:
>
> ```python
> >>> import math
> >>> math.log(1000, 10)
> 2.9999999999999996
> >>> math.log10(1000)
> 3.0
> ```
>
> A documentação avisa que `log10(x)` costuma ser mais preciso que `log(x, 10)`. Um `int()` no primeiro resultado daria $2$.
>
> Para contar bits de um inteiro, não use logaritmo nenhum. O método `bit_length` devolve quantos bits o número ocupa e é exato:
>
> ```python
> >>> (1000).bit_length()
> 10
> >>> n = 2**53 - 1
> >>> n.bit_length()
> 53
> >>> int(math.log2(n)) + 1
> 54
> ```
>
> Para um número positivo, `n.bit_length()` é $\log_2 n$ arredondado para baixo, mais $1$. A versão com `float` erra porque $\log_2 (2^{53} - 1)$ está tão perto de $53$ que é arredondado para $53$.

## Resumo

| Termo | O que quer dizer |
|---|---|
| Juros compostos | $C \cdot (1 + i)^n$ |
| Função exponencial | $f(x) = a^x$, com $a > 0$ e $a \neq 1$ |
| Crescimento ou decaimento | $a > 1$ cresce, $0 < a < 1$ decresce |
| Logaritmo | $\log_b x = y$ quer dizer $b^y = x$ |
| Condições | $b > 0$, $b \neq 1$, $x > 0$ |
| Produto | $\log_b (xy) = \log_b x + \log_b y$ |
| Quociente | $\log_b \frac{x}{y} = \log_b x - \log_b y$ |
| Potência | $\log_b (x^r) = r \log_b x$ |
| Mudança de base | $\log_b x = \frac{\log_c x}{\log_c b}$ |
| $\log x$ | logaritmo na base $10$ |
| Escala logarítmica | cada passo multiplica |

## Exercícios

Nos que precisarem, use $\log 2 \approx 0{,}30103$ e $\log 3 \approx 0{,}47712$.

1. Calcule $\log_3 81$, $\log_5 \frac{1}{25}$ e $\log_9 3$.

   ::: resposta
   $\log_3 81 = 4$, porque $3^4 = 81$. $\log_5 \frac{1}{25} = -2$, porque $5^{-2} = \frac{1}{25}$. $\log_9 3 = \frac{1}{2}$, porque $9^{\frac{1}{2}} = 3$.
   :::

2. Uma aplicação de $2000$ reais rende $1\%$ ao mês em juros compostos. Quanto há nela depois de $3$ meses?

   ::: resposta
   $2000 \cdot 1{,}01^3 = 2000 \cdot 1{,}030301 \approx 2060{,}60$ reais.
   :::

3. Calcule $\log 12$ e $\log 50$.

   ::: resposta
   $\log 12 = \log (2^2 \cdot 3) = 2 \log 2 + \log 3 \approx 1{,}07918$. $\log 50 = \log \frac{100}{2} = 2 - \log 2 \approx 1{,}69897$.
   :::

4. Resolva $2^x = 9$.

   ::: resposta
   $x = \log_2 9$. Pela mudança de base, $x = \frac{\log 9}{\log 2} = \frac{2 \log 3}{\log 2} \approx 3{,}17$.
   :::

5. Quantos algarismos tem $3^{40}$?

   ::: resposta
   $\log (3^{40}) = 40 \cdot \log 3 \approx 19{,}08$. Então $3^{40}$ está entre $10^{19}$ e $10^{20}$ e tem $20$ algarismos.
   :::

6. Um carro perde $20\%$ do valor por ano. Em quanto tempo passa a valer metade?

   ::: resposta
   $0{,}8^t = 0{,}5$ dá $t = \frac{\log 0{,}5}{\log 0{,}8}$. Como $\log 0{,}5 = -\log 2$ e $\log 0{,}8 = \log \frac{8}{10} = 3 \log 2 - 1$, fica $t = \frac{-0{,}30103}{-0{,}09691} \approx 3{,}1$ anos.
   :::

7. Quantos bits são necessários para numerar as $52$ cartas de um baralho?

   ::: resposta
   $2^5 = 32$ não chega, e $2^6 = 64$ chega. São $6$ bits.
   :::

8. O suco A tem pH $3$ e o suco B, pH $5$. Quantas vezes a concentração de íons hidrônio de A é maior que a de B?

   ::: resposta
   São $10^{-3}$ em A e $10^{-5}$ em B. A razão é $10^{-3} \div 10^{-5} = 10^2$: cem vezes.
   :::

9. Onde está o erro? "Como $\frac{1}{4} < \frac{1}{2}$, temos $\left(\frac{1}{2}\right)^2 < \left(\frac{1}{2}\right)^1$. Tirando o logaritmo na base $\frac{1}{2}$ dos dois lados, $2 < 1$."

   ::: resposta
   A base $\frac{1}{2}$ está entre $0$ e $1$, então o logaritmo nessa base é decrescente, e aplicá-lo inverte o sentido da desigualdade. O certo é $2 > 1$.
   :::

## Concluindo

A dívida do começo não soma a mesma quantia a cada mês: ela multiplica pelo mesmo fator. Toda vez que isso acontece, a função é exponencial, e a pergunta "quando?" se responde com um logaritmo.

Para Napier, ele era um jeito de trocar multiplicação por soma. A calculadora acabou com esse emprego, mas não com o logaritmo, que continua sendo a maneira de achar um expoente e de medir coisas que crescem multiplicando, como no pH ou na contagem de bits.

No próximo artigo, sobre busca binária, o $\log_2$ volta para responder uma pergunta de computação: quantas tentativas são necessárias para achar um nome numa lista com um milhão deles?

Até a próxima!

## Fontes

- [MacTutor, biografia de Napier](https://mathshistory.st-andrews.ac.uk/Biographies/Napier/): o livro de 1614, o motivo dado no prefácio, a diferença para os logaritmos atuais e a frase de Laplace.
- [MacTutor, biografia de Briggs](https://mathshistory.st-andrews.ac.uk/Biographies/Briggs/): a visita a Napier em 1615, a base 10, as tabelas de 1617 e 1624 e a edição de Vlacq em 1628.
- [MacTutor, biografia de Bürgi](https://mathshistory.st-andrews.ac.uk/Biographies/Burgi/): a invenção independente, por volta de 1588, e a impressão das tabelas em 1620 por insistência de Kepler.
- [Jeff Miller, *Earliest Known Uses of Some of the Words of Mathematics* (MacTutor)](https://mathshistory.st-andrews.ac.uk/Miller/mathword/l/): a origem da palavra "logaritmo".
- [MacTutor, biografia de Oughtred](https://mathshistory.st-andrews.ac.uk/Biographies/Oughtred/): a régua logarítmica de Gunter (1620) e as duas réguas deslizantes de Oughtred.
- [OpenStax, *College Algebra 2e*, seção 6.1](https://openstax.org/books/college-algebra-2e/pages/6-1-exponential-functions): a função exponencial, a condição sobre a base e os juros compostos.
- [OpenStax, *College Algebra 2e*, seção 6.3](https://openstax.org/books/college-algebra-2e/pages/6-3-logarithmic-functions): a definição de logaritmo e as suas condições.
- [OpenStax, *College Algebra 2e*, seção 6.5](https://openstax.org/books/college-algebra-2e/pages/6-5-logarithmic-properties): as propriedades e a mudança de base.
- [OpenStax, *Chemistry 2e*, seção 14.2](https://openstax.org/books/chemistry-2e/pages/14-2-ph-and-poh): o pH como escala logarítmica e o valor da água pura.
- [Documentação do Python, módulo `math`](https://docs.python.org/pt-br/3/library/math.html): `log`, `log2`, `log10` e a precisão de cada um.
- Gelson Iezzi, Osvaldo Dolce e Carlos Murakami, *Fundamentos de Matemática Elementar*, vol. 2 (Logaritmos), Atual, caps. II (Função exponencial), III (Logaritmos) e IV (Função logarítmica): definição, propriedades, mudança de base e gráficos.
- James Stewart, *Cálculo*, vol. 1, Cengage, cap. 1 (Funções e modelos), seções sobre a função exponencial e as funções inversas e logaritmos.
