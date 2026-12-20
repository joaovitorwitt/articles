# Modelo de voz

Trechos copiados de `_2026/axiomas/artigo.md`, o artigo de referência, para pegar o ritmo sem reler um artigo inteiro. Vale junto com a seção "Voz do autor" do [guia de estilo](guia-de-estilo.md#voz-do-autor). Se a voz dos artigos novos piorar, volte a ler um artigo inteiro.

As marcas `[...]` separam os trechos.

## Abertura

> "Deus criou os números inteiros; todo o resto é obra do homem."
>
> Leopold Kronecker

Toda vez que você olha o relógio, está usando uma ideia de uns 4 mil anos.

Os sumérios, na antiga Mesopotâmia, contavam em grupos de 60. Os babilônios herdaram esse costume, os astrônomos gregos o usaram nas tabelas deles, e é dessa herança que a hora ganhou 60 minutos e o minuto, 60 segundos. Impérios caíram, línguas morreram, mas o 60 dos sumérios sobreviveu até o seu celular.

Os números estão tão presentes no dia a dia que parece que sempre existiram, prontos. Você aprendeu cedo que $2 + 3 = 3 + 2$, que não se divide por zero e que "menos com menos dá mais". Mas alguma vez alguém te explicou **por quê**?

Essa pergunta parece boba, mas não é. Grande parte dos erros em física, cálculo ou numa prova do ENEM não está no assunto difícil. Depois que você interpretou o enunciado, montou o raciocínio e escreveu as fórmulas, todo o resto é matemática básica: um sinal trocado, uma fração mal simplificada, uma desigualdade que deveria ter virado e não virou.

Neste artigo vamos voltar ao começo de tudo. Vamos ver de onde vieram os números, como eles se organizam em conjuntos e, principalmente, quais são as poucas regras, os **axiomas**, das quais toda a aritmética sai. No fim, você vai conseguir provar que menos com menos dá mais usando só essas regras.

Então pegue papel e caneta, e vamos lá.

## História antes da teoria

### Os babilônios e o valor da posição

Os sumérios, que viveram no sul da Mesopotâmia, já contavam em grupos de 60. Mas o salto de verdade veio com os babilônios, que tomaram o lugar deles por volta de 2000 a.C.: eles criaram o primeiro **sistema posicional** que se conhece.

E o que isso quer dizer? Que o valor de um símbolo depende da **posição** em que ele aparece. Nós fazemos o mesmo com o nosso sistema decimal: no número $222$, o primeiro $2$ vale duzentos, o segundo vale vinte e o último vale dois. Mesmo símbolo, três valores diferentes.

Os babilônios faziam isso com base 60. Uma curiosidade: por muito tempo eles não tiveram um símbolo para o zero. Quando uma posição estava vazia, deixavam um espaço, e quem lia precisava adivinhar pelo contexto. Só por volta de 400 a.C. passaram a usar um sinal para marcar a posição vazia.

[...]

Na Índia, em 628, o matemático Brahmagupta escreveu o *Brahmasphutasiddhanta*, o primeiro livro conhecido a tratar o zero como um número de verdade e a dar regras para contas com ele e com os negativos. Brahmagupta chamava os positivos de **fortunas** e os negativos de **dívidas**, e uma das regras dele dizia que dívida vezes dívida dá fortuna. Guarde isso, porque vamos provar essa regra mais adiante.

Na Europa, a resistência durou séculos. Em 1544, o alemão Michael Stifel ainda chamava os negativos de *numeri absurdi*, "números absurdos". Hoje eles aparecem no extrato do banco e na previsão do tempo, e ninguém acha absurdo.

## Definição, exemplo e aviso ao leitor

### Os números racionais

Agora entram as frações. Um número é **racional** quando pode ser escrito como uma fração de dois inteiros, com o de baixo diferente de zero:

$$\mathbb{Q} = \left\{ \frac{a}{b} \;\middle|\; a \in \mathbb{Z},\ b \in \mathbb{Z},\ b \neq 0 \right\}$$

A barra vertical se lê "tal que". Em palavras: $\mathbb{Q}$ é o conjunto das frações $\frac{a}{b}$ tais que $a$ e $b$ são inteiros e $b$ é diferente de zero. A letra vem de **quociente**, o resultado de uma divisão.

Alguns exemplos: $\frac{1}{2}$, $-\frac{3}{4}$, $\frac{7}{1}$ e $0{,}25 = \frac{1}{4}$.

E aqui tem uma pegadinha que derruba muita gente: **dízimas periódicas também são racionais**. O número $0{,}333\dots$ tem infinitas casas decimais, mas é igual a $\frac{1}{3}$. Todo número com expansão decimal que termina ou que se repete em algum momento é racional.

E os inteiros? Todo inteiro $n$ pode ser escrito como $\frac{n}{1}$, com denominador $1$, que é diferente de zero. Então **todo** inteiro é racional:

$$\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q}$$

## Propriedade: enunciado, palavras, exemplo

### Associatividade da multiplicação

**Axioma.** Para quaisquer $a, b, c \in \mathbb{R}$,

$$(a \cdot b) \cdot c = a \cdot (b \cdot c)$$

**Em palavras:** ao multiplicar três números, o agrupamento não altera o produto.

**Exemplo:**

$$(5 \cdot 4) \cdot 3 = 20 \cdot 3 = 60$$

$$5 \cdot (4 \cdot 3) = 5 \cdot 12 = 60$$

**Contraexemplo:** a divisão de novo.

$$(16 \div 4) \div 2 = 4 \div 2 = 2$$

$$16 \div (4 \div 2) = 16 \div 2 = 8$$


## Fechamento

## Concluindo

Começamos com uma pergunta que parecia boba: por que $2 + 3 = 3 + 2$? E a resposta mais honesta é: porque essa é uma das regras do jogo. Um punhado de axiomas, que cabem numa tabela, sustenta toda a aritmética que você já fez na vida. Não se divide por zero porque isso faria $1 = 0$. Menos com menos dá mais porque os axiomas obrigam. E a desigualdade vira porque multiplicar por um negativo espelha a reta.

Kronecker dizia que Deus criou os inteiros. Talvez. Mas as regras que nos deixam fazer contas com eles foram escritas por gente: sumérios contando em grupos de 60, escribas egípcios repartindo pães, Brahmagupta somando dívidas, Peano organizando tudo em uma lista. Nós só herdamos o resultado.

Nos próximos artigos da série, essas regras vão estar por trás de cada conta. Agora que você sabe de onde elas vêm, nenhum sinal vai te pegar desprevenido.

Até a próxima!

