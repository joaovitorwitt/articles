---
titulo: "O número que dá a volta: como o computador guarda os negativos"
slug: o-numero-que-da-a-volta-como-o-computador-guarda-os-negativos
descricao: "Complemento de dois: por que 11111111 vale -1, como inverter os bits troca o sinal e como o mesmo circuito que soma também subtrai."
serie: computacao
ordem: 5
tags: [ciência da computação]
requisitos: [existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario, os-atomos-da-aritmetica-divisibilidade-e-numeros-primos, como-uma-chave-aprende-a-somar-portas-logicas-e-o-circuito-que-soma]
data: "2026-12-19"
status: pronto
---

Imagine o hodômetro de um carro, daqueles de rodinhas, com seis algarismos, zerado: $000000$. Agora gire as rodinhas um quilômetro para trás.

O que aparece é $999999$. Cada rodinha passa do $0$ para o $9$, e não sobra lugar nenhum para escrever um sinal de menos.

Um computador faz a mesma coisa. Se você tirar $1$ de um zero guardado em $8$ bits, o que fica lá é $11111111$, oito algarismos $1$. No [artigo sobre bases numéricas](/articles/existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario) isso era o $255$. E se, desta vez, esse desenho de bits for o $-1$?

É exatamente essa a escolha que os computadores fazem. Ela se chama **complemento de dois**, e com ela o circuito que soma, aquele que montamos no [artigo de portas lógicas](/articles/como-uma-chave-aprende-a-somar-portas-logicas-e-o-circuito-que-soma), passa a somar negativos e a subtrair quase sem peça nova.

Então pegue papel e caneta, e vamos lá.

## Subtrair somando

A ideia de fazer uma subtração com uma máquina que só sabe somar é bem mais velha que o computador.

Entre 1642 e 1645, o francês Blaise Pascal trabalhou numa calculadora mecânica para ajudar o pai, que cobrava impostos. Ela ficou conhecida como **Pascalina**, e fazia essencialmente somas. Para subtrair, usava o **complemento de nove**: trocar cada algarismo $d$ por $9 - d$.

Veja com $2015 - 373$, escrevendo os dois números com quatro algarismos:

1. O complemento de nove de $2015$ é $7984$ (porque $9 - 2 = 7$, $9 - 0 = 9$, e assim por diante).
2. Some o $0373$: $7984 + 0373 = 8357$.
3. Tire o complemento de nove do resultado: $1642$.

E $2015 - 373 = 1642$ mesmo. Nenhuma subtração de verdade foi feita, só trocas de algarismos e uma soma. Funciona porque o complemento de nove de um número de quatro algarismos é $9999$ menos o número, e a conta toda é $9999 - \big((9999 - 2015) + 373\big) = 2015 - 373$.

Trezentos anos depois, o problema voltou em binário. Em 30 de junho de 1945, o matemático John von Neumann assinou o rascunho de um relatório sobre o EDVAC, um computador eletrônico que estava sendo projetado com a Universidade da Pensilvânia. Nele, o algarismo mais à esquerda de um número fica reservado para o sinal, e para subtrair $x$ o rascunho manda somar $2^i - x$, em que $i$ é a quantidade de algarismos. Na prática: trocar cada algarismo de $x$ pelo outro, somar uma unidade e usar o mesmo somador.

É essa receita que vamos entender, peça por peça.

## A largura fixa e a volta

No papel, um número pode ter quantos algarismos quiser. Dentro do computador, não. Cada número é guardado num espaço com uma quantidade fixa de bits, como o registrador que apareceu no [artigo sobre ponto flutuante](/articles/como-o-computador-guarda-numeros-com-virgula): $8$, $16$, $32$ ou $64$, por exemplo. Essa quantidade é a **largura**.

Para as contas caberem na tela, vamos usar uma largura de $4$ bits. São $2^4 = 16$ desenhos diferentes, de $0000$ a $1111$.

E o que acontece quando o resultado não cabe? Some $1111 + 0001$ coluna por coluna e você chega a $10000$, com cinco bits. O quinto não tem onde ficar e é descartado. Sobra $0000$.

Isso é um relógio. Num relógio de ponteiros, três horas depois das onze são duas, porque o ponteiro deu a volta. O nosso registrador é um relógio com $16$ marcas no lugar de $12$: depois do $15$ vem o $0$.

Em linguagem de matemática, com $n$ bits o que se guarda de um resultado é o **resto** da divisão dele por $2^n$, a divisão com resto do [artigo de divisibilidade](/articles/os-atomos-da-aritmetica-divisibilidade-e-numeros-primos). Com $4$ bits:

$$16 = 16 \cdot 1 + 0 \qquad\qquad 19 = 16 \cdot 1 + 3 \qquad\qquad -1 = 16 \cdot (-1) + 15$$

Olhe o último. O resto nunca é negativo, então o resto da divisão de $-1$ por $16$ é $15$, ou $(1111)_2$. O $-1$ e o $15$ caem na mesma marca do relógio. Voltar uma casa a partir do zero é o mesmo que avançar quinze.

## A primeira ideia: um bit para o sinal

Antes de aceitar que $1111$ é $-1$, vale testar a ideia que quase todo mundo tem primeiro. Se precisamos guardar o sinal, separe um bit só para ele: o da esquerda, com $0$ para mais e $1$ para menos. Os outros três guardam o tamanho do número.

Essa representação se chama **sinal e magnitude**. Nela, $0011$ é $3$ e $1011$ é $-3$. Fácil de ler, e com dois problemas.

O primeiro é que existem dois zeros: $0000$ é "$+0$" e $1000$ é "$-0$". Um desenho de bits é desperdiçado, e a máquina precisa lembrar que os dois são iguais.

O segundo é pior. Tente somar $-2$ com $1$ usando o somador que já temos:

$$1010 + 0001 = 1011$$

O resultado, lido em sinal e magnitude, é $-3$. O certo era $-1$. Para essa representação funcionar, o circuito teria que olhar os sinais, decidir se soma ou subtrai os tamanhos e, depois, escolher o sinal da resposta. Queremos uma coisa melhor: que o somador não precise saber de sinal nenhum.

## Complemento de dois

Volte ao relógio. O **oposto** de $x$, o $-x$, é o número que somado com $x$ dá zero. No registrador de $4$ bits, "dar zero" é dar uma volta completa, porque o $16$ vira $0000$. Então o oposto de $3$ pode ser guardado como $13$, já que $3 + 13 = 16$.

Essa é a definição do **complemento de dois**: com $n$ bits, o número $-x$ é guardado com o desenho de

$$2^n - x$$

Com $4$ bits:

| Número | Conta | Desenho |
|:---:|:---:|:---:|
| $-1$ | $16 - 1 = 15$ | $1111$ |
| $-3$ | $16 - 3 = 13$ | $1101$ |
| $-5$ | $16 - 5 = 11$ | $1011$ |

E $2^n - x$ é justamente o resto da divisão de $-x$ por $2^n$ (para $x$ entre $1$ e $2^n$). Não inventamos nada: guardamos o negativo do mesmo jeito que guardamos qualquer outro resultado.

### Inverter e somar um

Calcular $2^n - x$ parece exigir uma subtração, justo o que queríamos evitar. Mas há um atalho.

**Inverter** um número é trocar cada $0$ por $1$ e cada $1$ por $0$, ou seja, passar uma porta NOT em cada bit. Vamos escrever o resultado como $\neg x$. Para $x = 3 = (0011)_2$, temos $\neg x = (1100)_2$.

Agora some os dois:

$$0011 + 1100 = 1111$$

Isso acontece com qualquer $x$. Em cada coluna, um dos dois tem $0$ e o outro tem $1$, então a soma é $1$ em todas as colunas, sem nenhum vai um. E o número com $n$ algarismos $1$ é o maior que cabe em $n$ bits, o $2^n - 1$. Logo:

$$x + \neg x = 2^n - 1 \quad\Rightarrow\quad \neg x + 1 = 2^n - x$$

O lado direito é o complemento de dois de $x$. Está provado: **para trocar o sinal, inverta todos os bits e some $1$**.

Com o $3$: inverte $0011$, dá $1100$; soma $1$, dá $1101$, que é o $-3$ da tabela. E o caminho de volta é o mesmo: inverte $1101$, dá $0010$; soma $1$, dá $0011$. O oposto do oposto é o próprio número, como tinha que ser.

E o zero? Inverte $0000$, dá $1111$; soma $1$, dá $10000$, o quinto bit cai e sobra $0000$. Um zero só.

(Só inverter, sem somar $1$, também é uma representação, o **complemento de um**, parente binário do complemento de nove da Pascalina. Ela volta a ter dois zeros, $0000$ e $1111$.)

## Quem é negativo?

Falta combinar uma coisa. O desenho $1101$ é $13$ ou é $-3$? Os bits são os mesmos, quem decide é a leitura. Quando o número é lido **sem sinal**, só há naturais, de $0$ a $2^n - 1$. Quando é lido **com sinal**, metade dos desenhos passa a ser negativa.

A divisão escolhida é pelo bit da esquerda: os desenhos que começam com $0$ continuam valendo o que valiam, e os que começam com $1$ são negativos. Na figura, comece no $0000$, no alto, e ande pelo círculo:

![Círculo com os 16 padrões de 4 bits: no sentido horário, de 0000 a 0111 os dois valores coincidem, de 0 a 7; de 1000 a 1111 o valor sem sinal vai de 8 a 15 e o valor com sinal vai de -8 a -1.](imagens/circulo-4-bits.svg)

*Por fora, a leitura sem sinal; por dentro, a leitura em complemento de dois. O traço vermelho marca o salto do 7 para o −8.*

Para ler um desenho que começa com $1$, há dois caminhos. Ou você o lê sem sinal e tira $2^n$ (para $1101$: $13 - 16 = -3$), ou aplica o "inverte e soma um" e põe o sinal de menos na frente.

Há ainda um terceiro, que é o mais bonito. No sistema posicional, cada posição tem um peso: $8$, $4$, $2$ e $1$. Em complemento de dois, **o peso do bit da esquerda fica negativo**: $-8$, $4$, $2$ e $1$. Então

$$1101 \;\rightarrow\; -8 + 4 + 0 + 1 = -3$$

Isso é só a conta do $13 - 16$ escrita de outro jeito: quando o bit da esquerda é $1$, ele contribuía com $+8$, e tirar $16$ faz a contribuição virar $8 - 16 = -8$.

### O intervalo

Com $4$ bits, vamos de $-8$ a $7$. Com $n$ bits:

$$\text{de } -2^{n-1} \text{ a } 2^{n-1} - 1$$

| Largura | Menor | Maior |
|:---:|:---:|:---:|
| $8$ bits | $-128$ | $127$ |
| $16$ bits | $-32\,768$ | $32\,767$ |
| $32$ bits | $-2\,147\,483\,648$ | $2\,147\,483\,647$ |

Repare que o intervalo não é simétrico: há um negativo a mais. O zero ocupa um dos desenhos que começam com $0$, e por isso o maior positivo é $2^{n-1} - 1$. O $-8$ fica sem par. Se você aplicar o "inverte e soma um" em $1000$, sai $0111$ mais $1$, que é $1000$ de novo.

## O mesmo somador

Agora o prêmio. Some $-3$ com $5$, como se fossem dois naturais:

$$1101 + 0101 = 10010$$

Descarte o quinto bit: $0010$, que é $2$. Certo. Some $-2$ com $-3$: $1110 + 1101 = 11011$, sobra $1011$, que é $-5$. Certo de novo.

Por que funciona? O desenho de um número $a$ representa sempre o resto de $a$ por $2^n$, ou seja, $a$ mais algum múltiplo de $2^n$. Somando dois desenhos, obtemos $a + b$ mais múltiplos de $2^n$, e descartar os bits que sobram só tira ou põe múltiplos de $2^n$. O que fica é o desenho de $a + b$. O somador não precisa saber quem é negativo.

E a subtração? Subtrair é somar o oposto, e o oposto é "inverter e somar um":

$$a - b = a + \neg b + 1$$

Com $5 - 7$: o $7$ é $0111$, invertido fica $1000$, e

$$0101 + 1000 + 1 = 1110$$

que é $-2$.

No circuito, isso custa quase nada. O somador de 4 bits já tinha uma entrada de vai um na primeira coluna, que ficava presa em $0$. Chame de $m$ um fio que vale $0$ para somar e $1$ para subtrair. Ligue $m$ nessa entrada: é o $+1$. E, antes de cada bit $b_i$ entrar no seu somador, passe-o por uma porta XOR com $m$, porque

$$b_i \oplus 0 = b_i \qquad\qquad b_i \oplus 1 = \neg b_i$$

Com $m = 0$, o circuito calcula $a + b$. Com $m = 1$, calcula $a + \neg b + 1$, que é $a - b$. Quatro portas XOR, uma por bit, e o somador virou somador e subtrator.

## Estouro: dois positivos, um negativo

O relógio tem um preço. Some $7 + 1$ com $4$ bits:

$$0111 + 0001 = 1000$$

Lido com sinal, $1000$ é $-8$. Somamos dois positivos e saiu um negativo.

O circuito não errou a soma. O $8$ é que não existe no intervalo de $-8$ a $7$, e a conta deu a volta. Isso se chama **estouro** (em inglês, *overflow*). Com dois negativos acontece o contrário: $-7 + (-3)$ é $1001 + 1101 = 10110$, sobra $0110$, que é $6$.

A regra para detectar é curta: **há estouro quando os dois números somados têm o mesmo sinal e o resultado sai com o sinal contrário**. Com sinais diferentes, nunca há, porque a soma de um negativo com um não negativo fica entre os dois, e portanto dentro do intervalo.

Na subtração vale a mesma regra, olhando os dois números que de fato entram no somador: $a$ e $\neg b$.

Cuidado para não confundir com o bit descartado. Em $-3 + 5$ um quinto bit caiu fora e o resultado estava certo. Em $7 + 1$ nenhum bit caiu e o resultado estava errado. Quem denuncia o estouro na leitura com sinal são os sinais, não o quinto bit.

## Negativos no código

> **Para programadores: `~x`, máscaras e estouro**
>
> O Python tem um operador que inverte os bits, o `~`. A documentação define `~x` como $-(x + 1)$, e agora dá para ver de onde isso vem: se $\neg x + 1$ é o $-x$, então $\neg x$ é $-x - 1$.
>
> ```python
> >>> ~3
> -4
> >>> ~3 + 1
> -3
> >>> all(~x + 1 == -x for x in range(-1000, 1000))
> True
> ```
>
> Os inteiros do Python não têm largura fixa (a documentação diz que têm precisão ilimitada), então não estouram. As operações bit a bit se comportam como um complemento de dois com infinitos bits de sinal à esquerda: o $-1$ é uma fileira de $1$ que não acaba.
>
> Para ver o desenho de um negativo em $8$ bits, use `& 0xFF`, que fica só com os $8$ bits da direita:
>
> ```python
> >>> -1 & 0xFF
> 255
> >>> bin(-3 & 0xFF)
> '0b11111101'
> ```
>
> E o caminho de volta, lendo com sinal o que está nesses $8$ bits, é a regra do $-2^n$:
>
> ```python
> >>> def com_sinal(v, n=8):
> ...     v = v % 2**n
> ...     return v - 2**n if v >= 2**(n - 1) else v
> ...
> >>> com_sinal(0b11111101)
> -3
> >>> com_sinal(127 + 1)
> -128
> ```
>
> A última linha é o estouro imitado à mão. Em linguagens com inteiros de largura fixa, o que acontece num estouro depende da linguagem, e vale consultar a documentação antes de contar com a volta.

## Resumo

| Ideia | Em $n$ bits |
|---|---|
| Resultado que não cabe | fica o resto da divisão por $2^n$ |
| Desenho de $-x$ | o de $2^n - x$ |
| Trocar o sinal | inverter os bits e somar $1$ |
| Sinal | bit da esquerda, com peso $-2^{n-1}$ |
| Intervalo | de $-2^{n-1}$ a $2^{n-1} - 1$ |
| Subtração | $a - b = a + \neg b + 1$ |
| Estouro | operandos de mesmo sinal, resultado de sinal contrário |

## Exercícios

1. Escreva $-6$ em complemento de dois com $4$ bits.

   ::: resposta
   $6 = (0110)_2$. Invertendo, $1001$; somando $1$, $1010$. Confira: $16 - 6 = 10 = (1010)_2$.
   :::

2. Escreva $-20$ em complemento de dois com $8$ bits.

   ::: resposta
   $20 = (0001\,0100)_2$. Invertendo, $1110\,1011$; somando $1$, $1110\,1100$, que sem sinal é $236 = 256 - 20$.
   :::

3. Que número é $11110000$ em $8$ bits, lido sem sinal? E com sinal?

   ::: resposta
   Sem sinal, $128 + 64 + 32 + 16 = 240$. Com sinal, $240 - 256 = -16$.
   :::

4. Calcule $3 - 6$ com $4$ bits usando $a + \neg b + 1$.

   ::: resposta
   $a = 0011$ e $b = 0110$, então $\neg b = 1001$. A soma $0011 + 1001 + 1$ dá $1101$, que é $13 - 16 = -3$.
   :::

5. Com $4$ bits, quais destas somas estouram: $5 + 4$, $-4 + (-4)$, $6 + (-7)$?

   ::: resposta
   Só $5 + 4 = 9$, que passa do $7$: o resultado $1001$ é lido como $-7$. A soma $-4 + (-4) = -8$ cabe no intervalo, e $6 + (-7)$ tem sinais diferentes, então não pode estourar.
   :::

6. Em $8$ bits, o que acontece se você inverter e somar $1$ no desenho de $-128$?

   ::: resposta
   $-128$ é $1000\,0000$. Invertendo, $0111\,1111$; somando $1$, $1000\,0000$ de novo. O $+128$ não cabe no intervalo, que vai até $127$.
   :::

7. Quanto o Python devolve para `~10` e para `-10 & 0xFF`?

   ::: resposta
   `~10` é $-(10 + 1) = -11$. `-10 & 0xFF` é o desenho de $-10$ em $8$ bits, lido sem sinal: $256 - 10 = 246$.
   :::

## Concluindo

A pergunta do começo era se $11111111$ podia ser o $-1$. Pode, e não por decreto: somando $1$ a ele, o relógio dá a volta e marca zero, que é tudo o que se espera do oposto de $1$.

Com essa escolha, o computador ganhou os negativos sem precisar de um circuito novo para somá-los, e a subtração saiu por algumas portas XOR. O preço é o intervalo: como no hodômetro, passar da ponta é voltar pela outra, e quem programa precisa saber onde a ponta fica.

O próximo artigo da trilha volta à matemática, com funções e gráficos.

Até a próxima!

## Fontes

- [MacTutor, biografia de Blaise Pascal](https://mathshistory.st-andrews.ac.uk/Biographies/Pascal/): a calculadora feita para ajudar o pai no trabalho com impostos, entre 1642 e 1645.
- [Pershin e outros, *A Memcomputing Pascaline*](https://arxiv.org/pdf/1503.04673): a subtração na Pascalina pelo complemento de nove, com o exemplo $2015 - 373$.
- [Von Neumann, *First Draft of a Report on the EDVAC*](https://fab.cba.mit.edu/classes/862.16/notes/computation/vonNeumann-1945.pdf), cópia do MIT: a data de 30 de junho de 1945, o algarismo da esquerda como sinal e a subtração com o somador por $2^i - x$.
- [Thomas Finley, Cornell, *Two's Complement*](https://www.cs.cornell.edu/~tomf/notes/cps104/twoscomp.html): inverter os bits e somar um, o negativo como $2^n - x$, o descarte dos bits que sobram e o mesmo circuito para somar e subtrair.
- [Cornell, CS 3410, *Numbers & Arithmetic*](https://cs.cornell.edu/courses/cs3410/2025sp/lectures/02-nums-arith-notes.pdf): os problemas do sinal e magnitude, o intervalo com sinal e a regra do estouro.
- [Documentação do Python, operadores unários](https://docs.python.org/3/reference/expressions.html#unary-arithmetic-and-bitwise-operations): a definição de `~x` como $-(x+1)$.
- [Documentação do Python, operações bit a bit](https://docs.python.org/3/library/stdtypes.html#bitwise-operations-on-integer-types): o complemento de dois com infinitos bits de sinal e a precisão ilimitada dos inteiros.
