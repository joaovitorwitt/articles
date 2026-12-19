---
titulo: "Por que 0,1 + 0,2 não dá 0,3? Como o computador guarda números com vírgula"
slug: como-o-computador-guarda-numeros-com-virgula
descricao: "Por que o Python diz que 0.1 + 0.2 dá 0.30000000000000004: frações em binário, o padrão IEEE 754, arredondamento e como comparar números sem errar."
serie: computacao
ordem: 2
tags: [ciência da computação]
requisitos: [os-axiomas-por-tras-da-aritmetica, os-atomos-da-aritmetica-divisibilidade-e-numeros-primos, por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes, existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario, quantos-graos-de-areia-cabem-no-universo-notacao-cientifica-e-o-si]
data: "2026-11-09"
status: pronto
---

Abra o Python e digite uma conta que qualquer criança do fundamental resolve:

```python
>>> 0.1 + 0.2
0.30000000000000004
```

Não é erro de digitação nem defeito do seu computador, e não é coisa do Python: a causa está no jeito como praticamente todo computador guarda números com vírgula. E se você perguntar ao Python se a soma é igual a $0{,}3$, ele responde sem hesitar:

```python
>>> 0.1 + 0.2 == 0.3
False
```

Na maior parte do tempo, um erro na décima sétima casa decimal não faz diferença nenhuma. Mas em 25 de fevereiro de 1991, em Dhahran, na Arábia Saudita, uma bateria de mísseis Patriot deixou de interceptar um míssil Scud, que caiu sobre um alojamento do exército americano e matou 28 soldados. A causa, segundo o relatório do governo americano, foi um erro no cálculo do tempo que crescia quanto mais o sistema ficava ligado. E na raiz desse erro estava o mesmo número que aparece na conta acima: o $0{,}1$.

Este artigo fecha o primeiro ciclo da trilha. Vamos juntar as frações e as dízimas do [artigo de axiomas](/articles/os-axiomas-por-tras-da-aritmetica), a fatoração em primos do de [divisibilidade](/articles/os-atomos-da-aritmetica-divisibilidade-e-numeros-primos), as [potências](/articles/por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes), o [sistema binário](/articles/existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario) e a [notação científica](/articles/quantos-graos-de-areia-cabem-no-universo-notacao-cientifica-e-o-si) para responder a uma pergunta só: por que o computador não consegue guardar $0{,}1$?

Então abra o Python (ou pegue papel e caneta), e vamos lá.

## Frações em binário

No artigo sobre bases numéricas, vimos que no número $(1011)_2$ cada posição vale uma potência de 2: da direita para a esquerda, $2^0$, $2^1$, $2^2$ e $2^3$. O índice $2$ embaixo avisa que o número está em base 2.

Depois da vírgula, a ideia continua, só que com expoentes negativos. Em base 10, a primeira casa depois da vírgula vale $10^{-1}$, a segunda vale $10^{-2}$, e assim por diante. Em base 2, as casas valem $2^{-1} = \frac{1}{2}$, $2^{-2} = \frac{1}{4}$, $2^{-3} = \frac{1}{8}$, e por aí vai. Então:

$$(0{,}1)_2 = \frac{1}{2} \qquad (0{,}01)_2 = \frac{1}{4} \qquad (0{,}011)_2 = \frac{1}{4} + \frac{1}{8} = \frac{3}{8}$$

Até aqui, tudo tranquilo. Agora tente o $\frac{1}{10}$.

Para converter a parte depois da vírgula para binário, existe um processo parecido com as divisões sucessivas que usamos para os inteiros, só que ao contrário: em vez de dividir por 2, **multiplicamos por 2**. Se o resultado for $1$ ou mais, o próximo dígito é 1 e jogamos fora a parte inteira; se for menor que $1$, o próximo dígito é 0. Funciona porque multiplicar por 2 empurra a vírgula uma casa para a direita, e o dígito que atravessa a vírgula é justamente o próximo da expansão.

Começando com $0{,}1$:

| Conta | Resultado | Dígito |
|---|---|---|
| $0{,}1 \cdot 2$ | $0{,}2$ | 0 |
| $0{,}2 \cdot 2$ | $0{,}4$ | 0 |
| $0{,}4 \cdot 2$ | $0{,}8$ | 0 |
| $0{,}8 \cdot 2$ | $1{,}6$ | 1 |
| $0{,}6 \cdot 2$ | $1{,}2$ | 1 |
| $0{,}2 \cdot 2$ | $0{,}4$ | 0 |

Na última linha voltamos ao $0{,}2$, que já apareceu na segunda. Daqui para a frente, as contas se repetem para sempre:

$$\frac{1}{10} = (0{,}0001100110011\dots)_2$$

O bloco $0011$ se repete sem fim. Em base 2, o $\frac{1}{10}$ é uma **dízima periódica**, exatamente como o $\frac{1}{3} = 0{,}333\dots$ em base 10.

E o computador tem memória finita. Em algum momento ele precisa cortar a dízima, e o número que sobra não é mais $\frac{1}{10}$. É um número muito parecido, mas é outro.

## Quem tem fim e quem não tem

Por que $\frac{3}{8}$ cabe em três casas binárias e $\frac{1}{10}$ não cabe em nenhuma quantidade? Dá para saber sem fazer a conta, só olhando os primos do denominador.

**Teorema.** Seja $\frac{p}{q}$ uma fração irredutível, com $q > 0$, e seja $b \geq 2$ uma base. A expansão de $\frac{p}{q}$ na base $b$ é finita se, e somente se, todo primo que divide $q$ também divide $b$.

Antes da prova, os exemplos. Em base 10, os primos de $b$ são $2$ e $5$:

- $\frac{1}{8} = 0{,}125$ é finita, porque $8 = 2^3$;
- $\frac{3}{20} = 0{,}15$ é finita, porque $20 = 2^2 \cdot 5$;
- $\frac{1}{3} = 0{,}333\dots$ não termina, porque o $3$ não divide $10$.

Em base 2, o único primo de $b$ é o próprio $2$. Então só têm expansão finita as frações cujo denominador é uma potência de 2. E $10 = 2 \cdot 5$. O $5$ estraga tudo.

**Prova.** Uma expansão finita com $k$ casas depois da vírgula é um número da forma $\frac{N}{b^k}$, com $N$ inteiro. Por exemplo, $0{,}125 = \frac{125}{10^3}$.

*Ida.* Suponha que $\frac{p}{q} = \frac{N}{b^k}$. Então $p \cdot b^k = q \cdot N$, ou seja, $q$ divide $p \cdot b^k$. Como a fração é irredutível, $q$ não tem nenhum primo em comum com $p$. Pegue um primo $r$ que divide $q$. Ele divide $p \cdot b^k$, então aparece na fatoração de $p \cdot b^k$, que, pela unicidade, é a fatoração de $p$ junto com a de $b^k$. Como $r$ não está na de $p$, está na de $b^k$, e os primos de $b^k$ são os mesmos de $b$.

*Volta.* Suponha que todo primo de $q$ divide $b$. Escolha $k$ maior que todos os expoentes da fatoração de $q$. Então $q$ divide $b^k$, ou seja, $b^k = q \cdot m$ para algum inteiro $m$. Multiplicando em cima e embaixo por $m$:

$$\frac{p}{q} = \frac{p \cdot m}{q \cdot m} = \frac{p \cdot m}{b^k}$$

que é uma expansão finita com $k$ casas. $\blacksquare$

Repare numa consequência curiosa. Como $2$ divide $10$, toda fração que termina em binário também termina em decimal. O contrário é falso: o $0{,}1$, o número mais "redondo" que existe para nós, é redondo só porque contamos em base 10.

## Notação científica em base 2

No artigo de notação científica, escrevemos números como $a \times 10^n$, com $1 \leq |a| < 10$. A mesma ideia funciona em base 2, trocando o $10$ por $2$:

$$\pm 1{,}m \times 2^e$$

A parte $1{,}m$ é chamada de **mantissa** (nos textos técnicos em inglês aparece mais como *significand*, mas mantissa é o termo mais comum em português), e $e$ é o **expoente**. Por exemplo, $6 = (110)_2$, e empurrando a vírgula duas casas para a esquerda:

$$6 = (1{,}1)_2 \times 2^2$$

Confira: $(1{,}1)_2 = 1 + \frac{1}{2} = \frac{3}{2}$, e $\frac{3}{2} \cdot 4 = 6$.

Repare numa coisa. Em base 10, o primeiro dígito pode ser qualquer um de $1$ a $9$. Em base 2, o único dígito diferente de zero é o $1$. Então, num número escrito assim, o dígito antes da vírgula é **sempre** $1$ (o zero é a exceção, e tem uma representação especial), e não precisa ser guardado. É um bit de graça.

O $\frac{1}{10}$ fica assim:

$$\frac{1}{10} = (1{,}100110011\dots)_2 \times 2^{-4}$$

Esse jeito de escrever é o que se chama de **ponto flutuante**: a vírgula (o "ponto", em inglês) flutua para onde o expoente mandar. O mesmo formato serve para a massa de um elétron e para a distância até outra galáxia, porque o expoente cuida do tamanho e a mantissa cuida dos dígitos.

### De Zuse a Kahan

A ideia não é nova. Em 1941, em Berlim, o engenheiro alemão Konrad Zuse terminou a Z3, uma máquina de calcular programável feita de relés. Enquanto outras máquinas da época trabalhavam com a vírgula numa posição fixa, a Z3 já guardava os números no que Zuse chamava de notação "semilogarítmica": 1 bit de sinal, 7 de expoente e 14 de mantissa, com o $1$ da frente subentendido, sem ocupar espaço.

Nos anos 1960 e 1970, cada linha de computadores tinha o seu próprio formato e arredondava as contas do seu jeito, e escrever um programa numérico que funcionasse bem em várias máquinas ficava cada vez mais caro. A partir de 1976, o matemático William Kahan, da Universidade da Califórnia em Berkeley, trabalhou como consultor da Intel no projeto do coprocessador 8087, e boa parte do que foi pensado para o 8087 acabou levada para um comitê da IEEE (a associação internacional de engenheiros eletricistas e eletrônicos). O resultado foi o padrão **IEEE 754**, de 1985, de que Kahan foi o principal arquiteto. Em 1989, ele recebeu o Prêmio Turing, da ACM, a associação internacional de computação.

O padrão foi revisado em 2008 e em 2019, e é ele que praticamente todo computador usa hoje.

## Os 64 bits de um double

O formato do IEEE 754 que o Python usa no tipo `float` é o de 64 bits, chamado de **precisão dupla**, ou simplesmente **double**. Os 64 bits se dividem em três partes:

- **1 bit de sinal:** $0$ para positivo, $1$ para negativo;
- **11 bits de expoente:** guardam $e$, deslocado em $1023$ para não precisar de sinal (o expoente $-4$ é guardado como $1019$);
- **52 bits de mantissa:** os dígitos depois da vírgula de $1{,}m$. Com o $1$ subentendido, a precisão real é de 53 bits.

Veja como fica o $0{,}1$:

![Os 64 bits do número 0,1 num double: o bit de sinal 0, os 11 bits de expoente 01111111011 e os 52 bits de mantissa 1001 repetido, terminando em 1010.](imagens/bits-double.svg)

*Os 64 bits do $0{,}1$. O expoente guardado é $1019$, ou seja, $e = 1019 - 1023 = -4$.*

Olhe o final da mantissa. O padrão $1001$ se repete treze vezes, ocupando os 52 bits, mas o último grupo virou $1010$. É que a dízima continuava, e o que vinha depois do corte (mais um $1001\dots$) passava da metade de uma unidade da última casa. Então o computador **arredondou para cima**.

Por isso o $0{,}1$ que o Python guarda é um pouquinho maior que $\frac{1}{10}$. Quanto, exatamente? O próprio Python mostra, se você pedir com o módulo `decimal`:

```python
>>> from decimal import Decimal
>>> Decimal(0.1)
Decimal('0.1000000000000000055511151231257827021181583404541015625')
```

Esse é o valor exato guardado na memória: a fração $\frac{3602879701896397}{2^{55}}$, que passa de $\frac{1}{10}$ por cerca de $5{,}55 \times 10^{-18}$.

E por que o Python mostra `0.1`, e não esse número enorme? Porque, desde a versão 3.1, ele exibe o decimal **mais curto** que, convertido de volta, cai no mesmo double. Vários decimais diferentes ($0{,}1$, $0{,}10000000000000001$ e o número enorme acima) são guardados exatamente do mesmo jeito, e o Python escolhe o mais curto deles. O `0.1` na tela é uma cortesia: o que está na memória é outro número.

O formato tem ainda alguns valores especiais, como o infinito, o NaN (*not a number*, "não é um número", o resultado de contas como $\infty - \infty$) e os números subnormais, que preenchem o espaço perto do zero. Eles ficam para outro dia.

## Arredondamento e o épsilon da máquina

Com 52 bits guardados de mantissa, de uma potência de 2 (incluída) até a seguinte (excluída) cabem exatamente $2^{52}$ doubles, igualmente espaçados. O detalhe importante é que o intervalo entre $1$ e $2$ tem o mesmo número de pontos que o intervalo entre $1024$ e $2048$, que é mil vezes maior. Quanto mais longe do zero, mais espaçados ficam os números que o computador consegue representar.

A imagem mostra a mesma ideia num formato de brinquedo, com só 3 bits de mantissa:

![Reta numérica de 0 a 8 com os números representáveis num formato de 3 bits de mantissa. Entre 1 e 2 os pontos estão a 1/8 de distância, entre 2 e 4 a 1/4 e entre 4 e 8 a 1/2.](imagens/reta-flutuante.svg)

*Num formato com 3 bits de mantissa, cada intervalo entre potências de 2 tem 8 pontos. Quando o intervalo dobra, o passo também dobra.*

Lembra da reta numérica do artigo de axiomas, que não tinha buraco nenhum? A reta do computador é cheia de buracos. Todo número que cai num buraco precisa ser trocado por um dos pontos vizinhos.

E aqui entra a regra mais importante do IEEE 754: em toda soma, subtração, multiplicação, divisão e raiz quadrada, o resultado tem que ser **exatamente arredondado**. Ou seja, o computador age como se fizesse a conta com precisão infinita e só no fim trocasse o resultado pelo double mais próximo. Se o resultado cair exatamente no meio de dois doubles, vence o que termina em bit $0$ (o desempate "para o par").

### O épsilon

A distância entre $1$ e o próximo double é chamada de **épsilon da máquina**. Em precisão dupla, ela vale $2^{-52}$:

```python
>>> import sys
>>> sys.float_info.epsilon
2.220446049250313e-16
>>> 1.0 + 2**-52 == 1.0
False
>>> 1.0 + 2**-53 == 1.0
True
```

Somar $2^{-52}$ a $1$ dá o próximo double. Somar a metade disso cai exatamente no meio do caminho, e o desempate devolve o próprio $1$. (Alguns livros, como o texto clássico de David Goldberg, chamam de épsilon essa metade, $2^{-53}$. O nome muda de autor para autor, a ideia é a mesma.)

### Erro absoluto e erro relativo

Agora, duas formas de medir o tamanho de um erro. O **erro absoluto** é a distância entre o valor certo e o valor guardado. O **erro relativo** é essa distância dividida pelo valor certo, ou seja, o erro como fração do próprio número.

Errar por $1$ metro na altura de uma pessoa é um desastre; errar por $1$ metro na distância entre São Paulo e Manaus não faz diferença nenhuma. O erro absoluto é o mesmo, o erro relativo é completamente diferente.

No ponto flutuante, o erro absoluto cresce com o tamanho do número. Perto de $2^{53}$, os doubles estão a $2$ unidades um do outro, e o computador nem consegue somar $1$:

```python
>>> 2.0**53 + 1 == 2.0**53
True
```

O erro relativo, por outro lado, fica sempre pequeno. Como o arredondamento troca o resultado pelo vizinho mais próximo, o erro é de no máximo meio passo, e o passo é proporcional ao tamanho do número. Longe dos extremos do formato, o erro relativo de cada operação não passa de $2^{-53}$, cerca de $1{,}1 \times 10^{-16}$. Na prática, um double guarda uns 15 ou 16 algarismos significativos, seja o número grande ou pequeno.

É exatamente o espírito da notação científica: o que importa é quantos algarismos estão certos, não onde a vírgula está.

## 0,1 + 0,2, passo a passo

Agora temos todas as peças. Vamos acompanhar a conta do começo do artigo.

**Passo 1: guardar os números.** Nenhum dos três números da conta tem expansão finita em binário, então os três são arredondados. O $0{,}1$ e o $0{,}2$ são arredondados para cima, e o $0{,}3$ para baixo:

$$0{,}1 \to 0{,}1000000000000000055511151231257827\dots$$

$$0{,}2 \to 0{,}2000000000000000111022302462515654\dots$$

$$0{,}3 \to 0{,}2999999999999999888977697537484345\dots$$

**Passo 2: somar.** A soma exata dos dois valores guardados é

$$0{,}3000000000000000166533453693773481\dots$$

Esse número não é um double. Ele cai num buraco da reta, entre dois vizinhos: o double que o Python usa para $0{,}3$, que fica abaixo, e o próximo double, $0{,}3000000000000000444089209850062616\dots$, que fica acima.

**Passo 3: arredondar.** E aqui vem a surpresa: a soma cai **exatamente no meio** dos dois vizinhos. A distância até cada um é a mesma, cerca de $2{,}78 \times 10^{-17}$. Vale então o desempate para o par. O double de baixo termina em bit $1$, o de cima termina em bit $0$, e o resultado vai para cima.

**Passo 4: comparar.** O resultado da soma é o double logo acima daquele que representa $0{,}3$. São números vizinhos, mas são diferentes, e o `==` só responde `True` quando os dois valores são exatamente o mesmo número. Por isso a resposta é `False`. E quando o Python mostra o resultado, o decimal mais curto que identifica esse double é `0.30000000000000004`.

Resumindo: dois erros pequenos, os dois para cima, se somaram; o $0{,}3$ errou para baixo; e o arredondamento final empurrou o resultado para o lado oposto. Nenhuma regra foi quebrada. Cada passo foi o mais preciso possível, e mesmo assim o resultado não é o que você esperava.

Já com frações que terminam em binário, nada disso acontece:

```python
>>> 0.5 + 0.25 == 0.75
True
```

## Como conviver com isso

Agora que sabemos de onde vem o erro, dá para programar contando com ele.

### Não compare com `==`

Para saber se dois floats são "iguais", pergunte se eles estão **perto o bastante**. O Python tem uma função pronta para isso, a `math.isclose`:

```python
>>> import math
>>> math.isclose(0.1 + 0.2, 0.3)
True
```

Por padrão, ela usa uma tolerância relativa de $10^{-9}$: os dois números são considerados próximos se a diferença entre eles for no máximo um bilionésimo do maior deles. Erro relativo de novo.

Só tem uma pegadinha. Perto do zero, o erro relativo perde o sentido (um bilionésimo de zero é zero), e a comparação falha:

```python
>>> math.isclose(1e-20, 0)
False
>>> math.isclose(1e-20, 0, abs_tol=1e-12)
True
```

Para comparar com zero, passe também uma tolerância absoluta, o `abs_tol`, escolhida de acordo com o seu problema.

O erro também se acumula. Somar $0{,}1$ dez vezes num laço não dá $1$:

```python
>>> total = 0.0
>>> for _ in range(10):
...     total += 0.1
...
>>> total
0.9999999999999999
```

(Curiosamente, `sum([0.1] * 10)` dá exatamente `1.0` nas versões recentes do Python, porque a função `sum` guarda os resultados intermediários com precisão extra. Mas não dá para contar com isso em toda conta.)

### Dinheiro não é float

Para dinheiro, onde um centavo a mais ou a menos importa, há dois caminhos.

O primeiro é guardar tudo em **centavos**, como número inteiro. R\$ 0,10 vira `10`, R\$ 0,20 vira `20`, e `10 + 20` dá exatamente `30`. Inteiros não têm parte depois da vírgula para arredondar.

O segundo é usar o módulo `decimal`, que faz as contas em base 10:

```python
>>> from decimal import Decimal
>>> Decimal('0.1') + Decimal('0.2') == Decimal('0.3')
True
```

Repare nas aspas. `Decimal('0.1')` lê o texto "0.1" e guarda exatamente um décimo. Já `Decimal(0.1)`, sem aspas, recebe o float que o Python já arredondou, e guarda o número enorme que vimos lá atrás. Esquecer as aspas leva o erro para dentro do `decimal`.

## De volta a Dhahran

E o Patriot? O relatório do GAO, o órgão de auditoria do Congresso americano, publicado em fevereiro de 1992, explica o que aconteceu. O relógio interno do sistema contava o tempo em **décimos de segundo**, como um número inteiro. Para prever onde o Scud ia aparecer, o computador precisava converter esse tempo para segundos, e os registradores da máquina (as memórias de trabalho rápidas do processador, onde as contas são feitas), um projeto dos anos 1970, tinham só 24 bits. A conversão perdia precisão, e o erro crescia com o tempo ligado.

Em 1992, o cientista da computação Robert Skeel mostrou, num artigo para a *SIAM News*, de onde vinham os números do relatório. O computador guardava $\frac{1}{10}$ em binário com 24 bits, cortando a dízima. O valor guardado era

$$\frac{1}{10} \cdot \left(1 - 2^{-20}\right)$$

ou seja, um erro relativo de $2^{-20}$, cerca de um milionésimo. Parece nada. Mas depois de 100 horas ligado, o relógio marcava $3\,600\,000$ décimos de segundo, e o erro chegava a

$$3\,600\,000 \cdot \frac{1}{10} \cdot 2^{-20} \approx 0{,}3433 \text{ s}$$

O valor confere com a tabela do relatório, e uma conta rápida no Python reproduz também as outras linhas: $0{,}0034$ s depois de uma hora, $0{,}0275$ s depois de oito. Segundo o GAO, depois de umas 20 horas o alvo já ficava fora da janela que o radar vigiava. A bateria de Dhahran estava ligada havia mais de 100 horas, e a janela tinha se deslocado cerca de 687 metros. O radar procurou o Scud no lugar errado.

Skeel acrescenta um detalhe. O radar não usa o tempo absoluto, e sim a diferença entre os tempos de dois pulsos. Se o erro fosse o mesmo nos dois, ele se cancelaria na subtração. O problema é que o software tinha sido corrigido pela metade: uma rotina de conversão mais precisa tinha sido incluída, mas não era chamada em todos os lugares necessários. Um tempo preciso menos um tempo impreciso, e o erro deixou de se cancelar. A versão corrigida do software chegou a Dhahran em 26 de fevereiro de 1991, um dia depois do ataque.

O $\frac{1}{10}$ do Patriot não estava no formato IEEE 754, e sim em vírgula fixa de 24 bits, sem expoente. Mas a raiz é a mesma deste artigo inteiro: $\frac{1}{10}$ não cabe em binário.

## Resumo

| Ideia | O que lembrar |
|---|---|
| Frações em base 2 | as casas depois da vírgula valem $\frac{1}{2}, \frac{1}{4}, \frac{1}{8}, \dots$ |
| Critério | $\frac{p}{q}$ irredutível termina na base $b$ se, e somente se, todo primo de $q$ divide $b$ |
| Ponto flutuante | $\pm 1{,}m \times 2^e$, com o $1$ da frente subentendido |
| Double (IEEE 754) | 1 bit de sinal, 11 de expoente, 52 de mantissa (53 de precisão) |
| Arredondamento | cada operação dá o double mais próximo do resultado exato; empate vai para o par |
| Épsilon da máquina | distância de $1$ ao próximo double: $2^{-52} \approx 2{,}22 \times 10^{-16}$ |
| Erro | o absoluto cresce com o número; o relativo fica abaixo de $2^{-53}$ |
| Na prática | comparar com `math.isclose`; dinheiro em centavos inteiros ou com `decimal` |

## Exercícios

1. Sem fazer a divisão, diga quais frações têm expansão finita em binário: $\frac{5}{8}$, $\frac{1}{5}$, $\frac{3}{12}$, $\frac{7}{20}$.
2. Converta para binário pelo método de multiplicar por 2: a) $0{,}375$; b) $0{,}6$.
3. Em base 3, o $\frac{1}{3}$ tem expansão finita? E o $\frac{1}{2}$?
4. Escreva $10$ na forma $(1{,}m)_2 \times 2^e$.
5. Por que `0.5 + 0.25 == 0.75` dá `True`, enquanto `0.1 + 0.2 == 0.3` dá `False`?
6. Uma loja soma os preços com float e compara o total com o valor pago usando `==`. O que pode dar errado, e como você corrigiria?

**Respostas.** 1: $\frac{5}{8}$ e $\frac{3}{12} = \frac{1}{4}$ são finitas; $\frac{1}{5}$ e $\frac{7}{20}$ não, por causa do primo $5$ (lembre de simplificar a fração antes de olhar o denominador). 2: a) $(0{,}011)_2$; b) $(0{,}100110011001\dots)_2$, com o bloco $1001$ se repetindo. 3: o $\frac{1}{3}$ sim, $(0{,}1)_3$; o $\frac{1}{2}$ não, $(0{,}111\dots)_3$, porque o $2$ não divide $3$. 4: $10 = (1010)_2 = (1{,}01)_2 \times 2^3$. 5: $\frac{1}{2}$, $\frac{1}{4}$ e $\frac{3}{4}$ têm denominadores que são potências de 2, então são guardados exatamente e a soma também é exata; $0{,}1$, $0{,}2$ e $0{,}3$ são arredondados. 6: um total que deveria bater pode diferir na última casa binária e ser recusado; guarde os valores em centavos inteiros ou use `Decimal` com os valores entre aspas.

## Concluindo

Começamos com uma conta que parecia um defeito: $0{,}1 + 0{,}2$ dando $0{,}30000000000000004$. E a explicação passou por quase tudo o que a série construiu até aqui. O $\frac{1}{10}$ é uma dízima em binário porque o primo $5$ não divide $2$. O computador guarda os números em notação científica de base 2, com 53 algarismos binários. E cada conta é arredondada para o vizinho mais próximo, o que mantém o erro relativo minúsculo, mas não deixa o erro sumir.

O computador não erra a conta. Ele faz exatamente o que o padrão manda, com os números que consegue guardar. Quem precisa saber disso é quem escreve o programa: não comparar floats com `==`, não guardar dinheiro em float e desconfiar de erros pequenos que se acumulam com o tempo. Em Dhahran, um erro de um milionésimo, repetido durante 100 horas, custou 28 vidas.

Este artigo fecha o primeiro ciclo da trilha. Daqui em diante, a trilha segue para assuntos novos, e a física já usa tudo isso para descrever o movimento, no [artigo de cinemática](/articles/qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao). E sempre que um resultado aparecer com um $4$ perdido na décima sétima casa, você já sabe de onde ele veio.

Até a próxima!

## Fontes

- [U.S. GAO, *Patriot Missile Defense: Software Problem Led to System Failure at Dhahran* (1992)](https://www.gao.gov/products/imtec-92-26): o ataque de 25 de fevereiro de 1991, os 28 mortos e os registradores de 24 bits.
- [R. Skeel, "Roundoff Error and the Patriot Missile" (*SIAM News*, 1992), cópia do texto](https://mate.uprh.edu/~pnegron/notas4061/patriot.htm): o erro relativo de $2^{-20}$ no valor de $\frac{1}{10}$.
- [R. Rojas, *Sixty Years of Computation: The Machines of Konrad Zuse* (ZIB, 1996)](https://opus4.kobv.de/opus4-zib/files/220/SC-96-09.pdf): a Z3, de 1941, e o formato de 1 + 7 + 14 bits.
- [MacTutor: Konrad Zuse](https://mathshistory.st-andrews.ac.uk/Biographies/Zuse/): a Z3 de relés, de 1941.
- [C. Severance, *An Interview with the Old Man of Floating-Point* (1998)](https://people.eecs.berkeley.edu/~wkahan/ieee754status/754story.html): os formatos incompatíveis dos anos 1960 e 1970, Kahan e o Intel 8087.
- [IEEE, *754-2019: Standard for Floating-Point Arithmetic*](https://standards.ieee.org/ieee/754/6210/): a norma atual e a que ela substitui.
- [D. Goldberg, *What Every Computer Scientist Should Know About Floating-Point Arithmetic* (1991)](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html): o arredondamento exato, o bit oculto, o viés 1023 e a definição de épsilon.
- [Python: tutorial de ponto flutuante](https://docs.python.org/3/tutorial/floatingpoint.html): o binary64 e $\frac{3602879701896397}{2^{55}}$ como valor guardado para $0{,}1$.
- [Python: módulo `math`](https://docs.python.org/3/library/math.html): `math.isclose` e suas tolerâncias.
- [Python: módulo `decimal`](https://docs.python.org/3/library/decimal.html): `Decimal('0.1')` diferente de `Decimal(0.1)`.
