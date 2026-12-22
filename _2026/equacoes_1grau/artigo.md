---
titulo: "Por que chutar errado dá a resposta certa? Equações e inequações do 1º grau"
slug: por-que-chutar-errado-da-a-resposta-certa-equacoes-e-inequacoes-do-1-grau
descricao: "Do chute de um escriba egípcio ao sinal de igual: como resolver equações e inequações do 1º grau sabendo o porquê de cada passo."
serie: matematica-basica
ordem: 5
tags: [matemática]
requisitos: [os-axiomas-por-tras-da-aritmetica, qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao, subiu-10-e-caiu-10-voltou-ao-mesmo-preco-fracoes-razao-e-porcentagem]
data: "2026-10-12"
status: pronto
---

Há uns 3.600 anos, um escriba egípcio chamado Ahmes copiou num rolo de papiro este problema: uma quantidade somada à sua quarta parte dá $15$. Qual é a quantidade?

O jeito dele de resolver parece trapaça. Ahmes chuta um número fácil, o $4$, porque a quarta parte de $4$ é $1$, uma conta sem frações. Só que $4 + 1 = 5$, e não $15$. O chute errou. Mas $15$ é o triplo de $5$, então ele multiplica o chute por $3$ e responde $12$. E acerta: a quarta parte de $12$ é $3$, e $12 + 3 = 15$.

Por que um chute errado, corrigido desse jeito, dá a resposta certa? E por que, se você tentar o mesmo truque em outros problemas, ele às vezes falha?

Para responder, precisamos do assunto deste artigo: as equações do 1º grau. Você já resolveu muitas. No [artigo de cinemática](/articles/qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao), isolamos letras sem cerimônia, e no [artigo de frações](/articles/subiu-10-e-caiu-10-voltou-ao-mesmo-preco-fracoes-razao-e-porcentagem), a regra de três já era uma equação. Aqui, o que era hábito vira método, e cada passo vai ter a sua razão, tirada dos axiomas. No fim, vêm as inequações, em que um único passo exige cuidado.

Então pegue papel e caneta, e vamos lá.

## Do chute de Ahmes ao sinal de igual

O problema da quarta parte está no Papiro de Rhind, o mesmo dos pães repartidos do artigo de frações. Ahmes escreveu o rolo por volta de 1650 a.C., copiando um documento uns 200 anos mais velho. O método do chute corrigido ganhou o nome de **falsa posição**: você "põe" um valor falso no lugar da resposta e conserta depois. Ele aparece em vários problemas do papiro e continuou sendo ensinado por uns três mil anos.

Repare que Ahmes não escrevia nenhuma letra, nenhum $x$, nenhum sinal de igual. O problema inteiro era dito em palavras. E isso não mudou tão cedo.

Uns 2.400 anos depois, em Bagdá, trabalhava o matemático al-Khwarizmi (por volta de 780 a 850). Ele era um dos sábios da Casa da Sabedoria, a academia fundada pelo califa al-Mamun, e dedicou ao califa um livro chamado *Hisab al-jabr w'al-muqabala*, considerado o primeiro livro sobre álgebra. O título nomeia as duas operações que o livro usa para simplificar uma equação.

**Al-jabr** quer dizer "completar": é tirar um termo que está sendo subtraído de um lado, somando-o aos dois lados. **Al-muqabala** quer dizer "equilibrar": quando a mesma espécie de termo aparece dos dois lados, reduz-se o que for comum. Num exemplo nosso, de 1º grau, al-jabr transforma $3x - 4 = 11$ em $3x = 15$, e al-muqabala transforma $5 + 3x = 2 + 4x$ em $3 = x$.

Da palavra *al-jabr* veio "álgebra". E do nome do autor, latinizado como *Algoritmi* nas traduções de outro livro dele, veio "algoritmo". Mas al-Khwarizmi também escrevia tudo em palavras, sem um único símbolo.

O sinal de igual só apareceu em 1557, num livro do galês Robert Recorde (1510–1558), *The Whetstone of Witte*. No lugar das palavras "é igual a", ele propôs dois segmentos paralelos, "porque não há 2 coisas que possam ser mais iguais" (no inglês da época, "bicause noe 2 thynges can be moare equalle"). O símbolo demorou a pegar, mas pegou.

## Equação, incógnita e solução

Uma **equação** é uma igualdade com um número desconhecido, a **incógnita**, que costuma ser representada por uma letra. Por exemplo,

$$x + \frac{x}{4} = 15$$

é o problema de Ahmes escrito com os símbolos de hoje. A letra $x$ é a quantidade que ele procurava.

A igualdade não é verdadeira para qualquer $x$. Com $x = 4$, o lado esquerdo vale $5$, e a frase "$5 = 15$" é falsa. Com $x = 12$, vale $15$, e a frase é verdadeira. Um número que torna a igualdade verdadeira é uma **solução** (ou raiz) da equação, e **resolver** uma equação é achar todas as soluções.

Isso já dá um jeito de conferir qualquer resposta: substituir o número na equação **original** e ver se a igualdade fica verdadeira. Faça isso sempre. Leva dez segundos e pega a maioria dos erros de conta.

Duas equações são **equivalentes** quando têm exatamente as mesmas soluções. Resolver uma equação é trocá-la por equivalentes cada vez mais simples, até chegar numa da forma "$x = $ número", em que a resposta está escrita.

## A balança: o mesmo dos dois lados

Que trocas são permitidas? No [artigo de axiomas](/articles/os-axiomas-por-tras-da-aritmetica), vimos a propriedade de operar dos dois lados de uma igualdade: se $a = b$, então $a + c = b + c$ e $a \cdot c = b \cdot c$. A imagem é a de uma balança em equilíbrio. Se você puser o mesmo peso nos dois pratos, ou tirar o mesmo peso dos dois, ela continua equilibrada.

![Duas balanças de pratos. Na primeira, o prato esquerdo tem a caixa x e três pesos de 1; o direito, oito pesos de 1. Uma seta indica tirar 3 dos dois pratos. Na segunda balança, a caixa x sozinha equilibra cinco pesos de 1.](imagens/balanca.svg)

*Em $x + 3 = 8$, tirar $3$ dos dois pratos mantém o equilíbrio e deixa $x = 5$.*

Somar o mesmo número aos dois lados leva a uma equação equivalente, e não só a uma consequência: se depois você somar o oposto, volta à equação de antes. O mesmo vale para multiplicar os dois lados por um número **diferente de zero**, que se desfaz multiplicando pelo inverso. Multiplicar por zero não pode: transforma qualquer equação em $0 = 0$, que todo número satisfaz, inclusive os que não eram solução.

Na prática, para resolver $3x - 4 = 11$, some $4$ aos dois lados:

$$3x - 4 + 4 = 11 + 4, \quad \text{ou seja,} \quad 3x = 15$$

Depois, multiplique os dois lados pelo inverso de $3$:

$$\frac{1}{3} \cdot 3x = \frac{1}{3} \cdot 15, \quad \text{ou seja,} \quad x = 5$$

Conferindo na original: $3 \cdot 5 - 4 = 11$. Certo.

### "Passa para o outro lado trocando o sinal"

Na escola, você aprendeu a resolver essa equação dizendo que o $-4$ "passa para o outro lado" como $+4$, e que o $3$, que está multiplicando, "passa dividindo". Funciona, mas a frase esconde o que acontece. Nada passa para lado nenhum.

O que acontece é a propriedade da balança. Somar $4$ aos dois lados faz aparecer $-4 + 4 = 0$ do lado esquerdo, que some pelo elemento neutro, e um $+4$ do lado direito. O efeito visível é o de um número que mudou de lado e de sinal. Do mesmo jeito, multiplicar os dois lados pelo inverso de $3$ faz o $3$ sumir da esquerda e aparecer dividindo à direita.

Vale entender isso porque a frase decorada leva a erros. Quem "passa o $3$ para o outro lado trocando o sinal" em $3x = 15$ escreve $x = 15 - 3$, e erra. O $3$ não está somando, está multiplicando, e o que desfaz uma multiplicação é o inverso, não o oposto.

## A equação do 1º grau

Toda equação que, depois de simplificada, fica na forma

$$ax + b = 0, \qquad \text{com } a \neq 0$$

é uma **equação do 1º grau** na incógnita $x$. Os números $a$ e $b$ são os **coeficientes**. O nome vem do expoente: a incógnita aparece só com expoente $1$, sem $x^2$ nem potências maiores. (A de $x^2$ é a equação do 2º grau, assunto de um artigo mais adiante.)

**Teorema.** Se $a \neq 0$, a equação $ax + b = 0$ tem uma única solução, $x = -\dfrac{b}{a}$.

**Prova.** São duas coisas: que esse número é solução, e que não existe outra.

*Existência.* O número $-\frac{b}{a}$ é $(-b) \cdot \frac{1}{a}$. Substituindo, pela comutatividade e pela associatividade,

$$a \cdot (-b) \cdot \frac{1}{a} + b = (-b) \cdot \left(a \cdot \frac{1}{a}\right) + b = -b + b = 0$$

Então $-\frac{b}{a}$ é solução.

*Unicidade.* Suponha que $x$ seja uma solução qualquer, ou seja, $ax + b = 0$. Somando $-b$ aos dois lados, $ax = -b$. Multiplicando os dois lados pelo inverso de $a$, que existe porque $a \neq 0$, sobra $x = -\frac{b}{a}$. Toda solução é esse número, então só há uma.

E se $a = 0$? Aí a equação vira $0 \cdot x + b = 0$, ou seja, $b = 0$, que não depende de $x$ (lembre que $0 \cdot x = 0$, provado no artigo de axiomas). Há dois casos:

- se $b \neq 0$, a frase é falsa para todo $x$, e a equação **não tem solução**. Por exemplo, $2x + 3 = 2x + 5$ simplifica para $3 = 5$;
- se $b = 0$, a frase é verdadeira para todo $x$, e **todo número real é solução**. Por exemplo, $2(x + 1) = 2x + 2$ simplifica para $0 = 0$.

O teorema mostra por que o caso $a = 0$ fica de fora da definição: o passo que isolou o $x$ foi multiplicar pelo inverso de $a$, e zero não tem inverso.

## Por que o chute de Ahmes funciona

Agora dá para responder à pergunta da abertura. O lado esquerdo da equação de Ahmes pode ser reescrito pela distributividade:

$$x + \frac{x}{4} = \left(1 + \frac{1}{4}\right) \cdot x = \frac{5}{4} \cdot x$$

O problema é, portanto, $\frac{5}{4} \cdot x = 15$. Ele tem a forma $a \cdot x = c$: o desconhecido só aparece multiplicado por um número fixo, sem nada somado. E é exatamente nesse tipo de equação que a falsa posição funciona.

Veja por quê. Se o chute $g$ dá o resultado $r$, ou seja, $a \cdot g = r$ com $r \neq 0$, então multiplicar o chute por $\frac{c}{r}$ multiplica o resultado pelo mesmo fator:

$$a \cdot \left(g \cdot \frac{c}{r}\right) = (a \cdot g) \cdot \frac{c}{r} = r \cdot \frac{c}{r} = c$$

pela associatividade. No problema, $g = 4$, $r = 5$ e $c = 15$, então o fator é $\frac{15}{5} = 3$. É uma regra de três direta escondida: o resultado é proporcional ao chute, como o preço do queijo era proporcional ao peso no artigo de frações.

E quando o truque falha? Quando há um número somado. Tente a falsa posição em $x + 3 = 10$. Chutando $x = 4$, o lado esquerdo dá $7$. Para chegar a $10$, o método mandaria multiplicar o chute por $\frac{10}{7}$, dando $\frac{40}{7}$. Mas $\frac{40}{7} + 3 = \frac{61}{7}$, que não é $10$. A resposta certa é $7$. O $3$ somado não cresce junto com o chute, e a proporção se quebra.

Ahmes escolhia bem os problemas em que usava o método. Hoje, com a balança, não precisamos escolher.

## Incógnita dos dois lados e frações

### Dos dois lados

Em $5x - 7 = 2x + 8$, a incógnita aparece nos dois lados. A estratégia é juntar os termos com $x$ de um lado e os números do outro, sempre com a mesma operação nos dois lados.

Somando $-2x$ aos dois lados, fica $3x - 7 = 8$. Somando $7$, fica $3x = 15$. E, multiplicando por $\frac{1}{3}$, $x = 5$.

No primeiro passo, $5x - 2x = 3x$ é a distributividade, $(5 - 2) \cdot x$. É o al-muqabala de al-Khwarizmi. Conferindo: $5 \cdot 5 - 7 = 18$ e $2 \cdot 5 + 8 = 18$.

### Com frações

Quando a equação tem frações, dá para resolver com as regras do artigo de frações. Mas fica mais fácil se você se livrar delas logo no começo, multiplicando os dois lados por um número que todos os denominadores dividem. O melhor é o mmc deles. Em

$$\frac{x}{2} + \frac{x}{3} = 10$$

o $\text{mmc}(2, 3) = 6$. Multiplicando os dois lados por $6$ e distribuindo, cada fração perde o denominador:

$$6 \cdot \frac{x}{2} + 6 \cdot \frac{x}{3} = 60 \quad \Rightarrow \quad 3x + 2x = 60 \quad \Rightarrow \quad 5x = 60 \quad \Rightarrow \quad x = 12$$

Conferindo: $\frac{12}{2} + \frac{12}{3} = 6 + 4 = 10$.

Dois cuidados. Primeiro, o $6$ multiplica **todos** os termos dos dois lados, inclusive o $10$, que não tinha denominador. Esquecer de multiplicar um termo é o erro mais comum aqui. Segundo, quando o numerador tem mais de um termo, ele vai inteiro para dentro de parênteses: $6 \cdot \frac{x + 1}{3} = 2 \cdot (x + 1) = 2x + 2$, e não $2x + 1$.

O problema de Ahmes também sai assim. Multiplicando $x + \frac{x}{4} = 15$ por $4$, temos $4x + x = 60$, ou $5x = 60$, e $x = 12$. Sem chute nenhum.

## Isolar uma letra numa fórmula

Uma fórmula da física também é uma equação, só que com várias letras. Isolar uma delas é resolver a equação tratando as outras como números conhecidos. Os passos são os mesmos.

No artigo de cinemática, a velocidade de um corpo com aceleração constante é

$$v = v_0 + at$$

Suponha que você queira saber **quando** o corpo atinge certa velocidade, ou seja, quer o $t$. Somando $-v_0$ aos dois lados, $v - v_0 = at$. Multiplicando pelo inverso de $a$, desde que $a \neq 0$:

$$t = \frac{v - v_0}{a}$$

Um carro a $20\ \text{m/s}$ perde rapidez com aceleração constante de $-5\ \text{m/s}^2$. Quando ele para? Parar é chegar a $v = 0$, então $t = \frac{0 - 20}{-5} = 4\ \text{s}$.

A condição $a \neq 0$ não é detalhe. Com $a = 0$, a velocidade não muda. Se a velocidade pedida é diferente de $v_0$, ela nunca chega lá, e a equação não tem solução; se é igual, qualquer instante serve. São os dois casos de $a = 0$, aparecendo na física.

## Do texto para a equação

A parte mais difícil de muitos problemas não é resolver a equação, é montá-la. Um roteiro ajuda:

1. Leia o problema até o fim e diga, numa frase, o que ele pergunta.
2. Dê uma letra a esse número desconhecido, dizendo o que ela representa e em que unidade.
3. Traduza cada frase do problema em termos da letra, até chegar a uma igualdade.
4. Resolva a equação.
5. Confira a resposta no **texto** do problema, não só na equação, e veja se ela faz sentido.

Um exemplo. Uma corrida de aplicativo custa $5$ reais de tarifa fixa mais $2$ reais por quilômetro. Uma corrida saiu por $37$ reais. Quantos quilômetros ela teve?

A pergunta é a distância. Chamando de $x$ o número de quilômetros, o preço é $5 + 2x$, e o problema diz que $5 + 2x = 37$. Somando $-5$, $2x = 32$, e multiplicando por $\frac{1}{2}$, $x = 16$. Conferindo no texto: $16$ quilômetros a $2$ reais dão $32$, mais os $5$ da tarifa, $37$. Certo.

O último passo pega erros que a equação não pega. Se a resposta desse $-16$ quilômetros, a conta poderia estar certa e a equação, mal montada. Não existe corrida de distância negativa.

## Inequações

Agora mude a pergunta da corrida: você tem $37$ reais. Até quantos quilômetros consegue andar? Aqui não procuramos o número que dá **exatamente** $37$, e sim todos os que não passam disso:

$$5 + 2x \leq 37$$

Uma desigualdade com incógnita é uma **inequação**. A solução quase nunca é um número só: é um conjunto de números.

### O que pode e o que vira

Os passos são os da balança, com uma exceção. No artigo de axiomas, vimos que somar o mesmo número aos dois lados de uma desigualdade não muda o sentido dela, e que multiplicar por um número **positivo** também não. Então

$$5 + 2x \leq 37 \quad \Rightarrow \quad 2x \leq 32 \quad \Rightarrow \quad x \leq 16$$

Como a distância também não pode ser negativa, a resposta é: de $0$ a $16$ quilômetros.

A exceção é a multiplicação por um número **negativo**, que inverte a desigualdade. Isso foi provado no artigo de axiomas, e um exemplo mostra que não tinha como ser diferente: $2 < 3$, mas $-2 > -3$. Multiplicar por $-1$ espelha a reta numérica em torno do zero, e quem estava à esquerda passa para a direita.

Veja a inequação $3 - 2x < 7$. Somando $-3$ aos dois lados, o sentido fica: $-2x < 4$. Agora, para isolar o $x$, é preciso multiplicar por $-\frac{1}{2}$, que é negativo, e o sentido vira:

$$-2x < 4 \quad \Rightarrow \quad x > -2$$

Numa inequação não dá para conferir todas as soluções, porque são infinitas. Mas dá para testar uma. O $0$ está entre elas, e de fato $3 - 2 \cdot 0 = 3 < 7$. E um número de fora, como $-5$, deve falhar: $3 - 2 \cdot (-5) = 13$, que não é menor que $7$. Se o sentido não tivesse virado, a resposta seria $x < -2$, e o teste com o $-5$ teria acusado o erro.

### A solução na reta e como intervalo

Um conjunto como "todos os $x$ maiores que $-2$" se desenha bem na reta numérica. Pinta-se a parte da reta que serve, e na ponta, uma bolinha vazia diz que o $-2$ não entra; uma bolinha cheia diria que entra.

![Duas retas numéricas. Na primeira, a parte à direita de menos 2 está pintada, com uma bolinha vazia em menos 2, e embaixo a notação x maior que menos 2, igual ao intervalo de menos 2 a mais infinito, aberto. Na segunda, o trecho de 0 a 16 está pintado, com bolinhas cheias nas duas pontas, e embaixo o intervalo fechado de 0 a 16.](imagens/reta-inequacao.svg)

*Bolinha vazia: a ponta não entra. Bolinha cheia: entra.*

Esses conjuntos se chamam **intervalos**, e têm uma notação própria. O colchete diz que a ponta entra, e o parêntese, que não:

- $[a, b]$ são os $x$ com $a \leq x \leq b$, o intervalo **fechado**;
- $(a, b)$ são os $x$ com $a < x < b$, o intervalo **aberto**;
- $[a, b)$ e $(a, b]$ misturam as duas coisas, e fecham só uma ponta.

Quando o intervalo não tem fim, usa-se o símbolo $+\infty$ (mais infinito) ou $-\infty$. Ele não é um número, só diz que o intervalo segue para sempre naquele sentido, e por isso leva sempre parêntese. A solução de $3 - 2x < 7$ é o intervalo $(-2, +\infty)$, e a da corrida é $[0, 16]$.

Muitos livros escrevem o intervalo aberto com os colchetes virados para fora: $]a, b[$ no lugar de $(a, b)$. É a mesma coisa. Você já viu essa notação de intervalo no [artigo de ponto flutuante](/articles/como-o-computador-guarda-numeros-com-virgula), nos $[2^e, 2^{e+1})$ que guardam $2^{52}$ doubles cada um: o $2^e$ entra, e o $2^{e+1}$ já é do intervalo seguinte.

> **Para programadores: resolvendo com `Fraction`**
>
> O teorema do 1º grau cabe numa função. Com `fractions.Fraction`, do artigo de frações, a solução sai exata, sem o arredondamento do ponto flutuante:
>
> ```python
> >>> from fractions import Fraction
> >>> def resolve(a, b):
> ...     """Soluções de a*x + b = 0, com a e b inteiros."""
> ...     if a != 0:
> ...         return Fraction(-b, a)
> ...     return "todo real" if b == 0 else "sem solução"
> ...
> >>> resolve(3, -15)
> Fraction(5, 1)
> >>> resolve(6, 4)
> Fraction(-2, 3)
> >>> resolve(0, 5)
> 'sem solução'
> ```
>
> A conferência também é exata. Com `float`, a mesma conta pode errar por um fio, porque $\frac{29}{7}$ não cabe num double:
>
> ```python
> >>> 7 * (29 / 7) - 29
> 3.552713678800501e-15
> >>> x = resolve(7, -29)
> >>> 7 * x - 29 == 0
> True
> ```
>
> Os três ramos do `if` são os três casos do teorema: $a \neq 0$, solução única; $a = 0$ e $b = 0$, todo real; $a = 0$ e $b \neq 0$, nenhuma.

## Resumo

| Situação | O que fazer | Exemplo |
|---|---|---|
| Número somado ou subtraído | somar o oposto aos dois lados | $x + 3 = 8 \Rightarrow x = 5$ |
| Número multiplicando ($\neq 0$) | multiplicar os dois lados pelo inverso | $3x = 15 \Rightarrow x = 5$ |
| Incógnita dos dois lados | juntar os termos com $x$ de um lado | $5x - 7 = 2x + 8 \Rightarrow x = 5$ |
| Frações | multiplicar tudo pelo mmc dos denominadores | $\frac{x}{2} + \frac{x}{3} = 10 \Rightarrow x = 12$ |
| $ax + b = 0$, $a \neq 0$ | solução única $-\frac{b}{a}$ | $2x + 6 = 0 \Rightarrow x = -3$ |
| $a = 0$ | sem solução ($b \neq 0$) ou todo real ($b = 0$) | $3 = 5$; $0 = 0$ |
| Inequação, por positivo | o sentido fica | $2x \leq 32 \Rightarrow x \leq 16$ |
| Inequação, por negativo | o sentido vira | $-2x < 4 \Rightarrow x > -2$ |

Intervalos: colchete quando a ponta entra, parêntese quando não entra, e sempre parêntese no $\pm\infty$.

## Exercícios

1. Resolva $7x - 3 = 4x + 12$ e confira a resposta.

   ::: resposta
   Somando $-4x$ e depois $3$ aos dois lados, $3x = 15$, e $x = 5$. Conferindo: $7 \cdot 5 - 3 = 32$ e $4 \cdot 5 + 12 = 32$.
   :::

2. Resolva $\dfrac{x}{3} + \dfrac{x}{4} = 14$.

   ::: resposta
   Multiplicando tudo por $\text{mmc}(3, 4) = 12$: $4x + 3x = 168$, então $7x = 168$ e $x = 24$. Conferindo: $8 + 6 = 14$.
   :::

3. Resolva $\dfrac{x - 1}{2} = \dfrac{x + 3}{5}$.

   ::: resposta
   Multiplicando por $10$: $5(x - 1) = 2(x + 3)$, ou $5x - 5 = 2x + 6$. Então $3x = 11$ e $x = \frac{11}{3}$. Conferindo: os dois lados dão $\frac{4}{3}$.
   :::

4. Uma quantidade somada à sua sétima parte dá $19$. Resolva pela falsa posição, chutando $7$, e confira pela equação.

   ::: resposta
   Com $7$, o resultado é $7 + 1 = 8$. O fator de correção é $\frac{19}{8}$, e a resposta é $7 \cdot \frac{19}{8} = \frac{133}{8}$. Pela equação, $x + \frac{x}{7} = 19$ vira $8x = 133$ multiplicando por $7$, e $x = \frac{133}{8}$, o mesmo valor.
   :::

5. Na fórmula do movimento uniforme, $x = x_0 + vt$, isole $v$. Que condição é preciso impor?

   ::: resposta
   Somando $-x_0$, $x - x_0 = vt$. Multiplicando pelo inverso de $t$, $v = \frac{x - x_0}{t}$, com $t \neq 0$.
   :::

6. Quais destas equações não têm solução, e quais têm todo real como solução? (a) $3(x - 2) = 3x - 6$; (b) $4x + 1 = 4x - 1$; (c) $2x = 0$.

   ::: resposta
   (a) Simplifica para $0 = 0$: todo real é solução. (b) Simplifica para $1 = -1$: sem solução. (c) Tem $a = 2 \neq 0$, então tem solução única, $x = 0$. Ter o zero como resposta não é o mesmo que não ter solução.
   :::

7. Resolva $-3x + 2 \geq 11$ e escreva a solução como intervalo.

   ::: resposta
   Somando $-2$, $-3x \geq 9$. Multiplicando por $-\frac{1}{3}$, o sentido vira: $x \leq -3$. Como intervalo, $(-\infty, -3]$.
   :::

8. O plano A de um celular cobra $30$ reais fixos mais $0{,}50$ real por minuto, e o plano B, $50$ reais fixos mais $0{,}25$ real por minuto. A partir de quantos minutos o plano B fica mais barato?

   ::: resposta
   Com $x$ minutos, B é mais barato quando $50 + 0{,}25x < 30 + 0{,}50x$. Somando $-0{,}25x$ e $-30$: $20 < 0{,}25x$. Multiplicando por $4$: $x > 80$. Acima de $80$ minutos, o B ganha; com exatamente $80$, os dois custam $70$ reais.
   :::

9. Um aluno escreveu: "$-2x < 6$, logo $x < -3$". Encontre o erro e teste a resposta dele com $x = 0$.

   ::: resposta
   Ao multiplicar por $-\frac{1}{2}$, o sentido tinha que virar: a resposta certa é $x > -3$. O $x = 0$ mostra o erro: $-2 \cdot 0 = 0 < 6$, então $0$ é solução, mas não satisfaz $x < -3$.
   :::

## Concluindo

O chute de Ahmes funciona porque o problema dele era da forma $a \cdot x = c$. Nela, o resultado cresce na mesma proporção que o chute, e corrigir o chute por uma regra de três dá a resposta certa. Quando aparece um número somado, a proporção se quebra, e o truque falha.

O método que vale sempre é o da balança: fazer o mesmo dos dois lados. Tudo o mais é consequência dele. "Passar para o outro lado trocando o sinal" é somar o oposto; "passar dividindo" é multiplicar pelo inverso; e a solução única de $ax + b = 0$ existe porque todo número diferente de zero tem inverso. Nas inequações, só uma coisa muda: multiplicar por negativo vira o sentido, como os axiomas já tinham provado.

A equação $ax + b = 0$ também pode ser lida de outro jeito. Em vez de procurar o $x$ que zera $ax + b$, dá para perguntar o que acontece com $ax + b$ para cada $x$. Essa troca de pergunta leva às funções e aos gráficos, o próximo assunto da série, em que a reta da cinemática volta com nome próprio.

Até a próxima!

## Fontes

- [MacTutor, *Egyptian Papyri*](https://mathshistory.st-andrews.ac.uk/HistTopics/Egyptian_papyri/): o problema da quantidade somada à sua quarta parte, o chute $4$ corrigido pelo fator $3$ e o método da falsa posição, usado em vários problemas do Papiro de Rhind e ensinado por uns três mil anos.
- [MacTutor, *An overview of Egyptian mathematics*](https://mathshistory.st-andrews.ac.uk/HistTopics/Egyptian_mathematics/): o Papiro de Rhind escrito por Ahmes por volta de 1650 a.C., copiado de um documento uns 200 anos mais velho.
- [MacTutor, biografia de al-Khwarizmi](https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/): as datas aproximadas, a Casa da Sabedoria de al-Mamun, o livro *Hisab al-jabr w'al-muqabala*, o sentido de *al-jabr* e *al-muqabala*, a álgebra escrita só em palavras e a origem de "álgebra" e "algoritmo".
- [MacTutor, biografia de Robert Recorde](https://mathshistory.st-andrews.ac.uk/Biographies/Recorde/): as datas, o sinal de igual em *The Whetstone of Witte* (1557) e a justificativa "bicause noe 2 thynges can be moare equalle".
- [OpenStax, *Elementary Algebra 2e*, seções 2.1](https://openstax.org/books/elementary-algebra-2e/pages/2-1-solve-equations-using-the-subtraction-and-addition-properties-of-equality) e [2.3](https://openstax.org/books/elementary-algebra-2e/pages/2-3-solve-equations-with-variables-and-constants-on-both-sides): as propriedades da igualdade, a incógnita dos dois lados e a conferência da solução na equação original.
- [OpenStax, *Elementary Algebra 2e*, seção 2.5](https://openstax.org/books/elementary-algebra-2e/pages/2-5-solve-equations-with-fractions-or-decimals): eliminar as frações multiplicando os dois lados pelo mmc dos denominadores.
- [OpenStax, *Elementary Algebra 2e*, seção 2.7](https://openstax.org/books/elementary-algebra-2e/pages/2-7-solve-linear-inequalities): as propriedades das desigualdades, a inversão do sentido ao multiplicar por negativo e a notação de intervalos, com parêntese no infinito.
- [Documentação do Python, módulo `fractions`](https://docs.python.org/3/library/fractions.html): a classe `Fraction` e o resultado exato das operações com frações de inteiros.
- Gelson Iezzi e Carlos Murakami, *Fundamentos de Matemática Elementar*, vol. 1 (Conjuntos e funções), Atual, cap. VI (Função constante, função afim): o zero da função afim e as inequações do 1º grau.
