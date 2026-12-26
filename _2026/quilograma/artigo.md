---
titulo: "Como se define um quilograma? Do cilindro de Paris à balança de Kibble"
slug: como-se-define-um-quilograma-do-cilindro-de-paris-a-balanca-de-kibble
descricao: "Por mais de um século o quilograma foi um cilindro num cofre perto de Paris. Hoje vem da constante de Planck, e a balança de Kibble mostra como."
serie: fisica-basica
ordem: 10
tags: [física]
requisitos: [quantos-graos-de-areia-cabem-no-universo-notacao-cientifica-e-o-si, por-que-o-martelo-e-a-pena-caem-juntos-as-leis-de-newton, por-que-dobrar-a-velocidade-quadruplica-a-freada-trabalho-e-energia]
data: "2026-12-25"
status: pronto
---

Em Sèvres, nos arredores de Paris, existe um cofre com três fechaduras. Lá dentro, debaixo de uma redoma de vidro, fica um cilindro polido de platina e irídio do tamanho de uma bola de golfe.

Esse cilindro foi fundido em 1879 e tem um apelido, *Le Grand K*, "o Grande K". Ele não era uma cópia do quilograma nem um modelo dele: era o próprio quilograma. Por mais de um século, um quilograma foi, por definição, a massa exata daquele objeto, e a exatidão de toda balança do planeta, da farmácia ao laboratório, dependia de quão bem ela estava ligada a ele.

Desde 20 de maio de 2019, não é mais. O cilindro continua no cofre, mas agora é só um objeto cuja massa se mede, como qualquer outro. E a sua balança de cozinha não mudou de resposta.

Como se define uma unidade de massa sem apontar para um objeto? E como se pesa algo "segundo a constante de Planck"? A resposta passa por uma máquina chamada **balança de Kibble** e termina numa equação curta, $IV = mgv$, que vamos deduzir juntos.

Vamos usar o que já vimos sobre o [SI e suas constantes definidoras](/articles/quantos-graos-de-areia-cabem-no-universo-notacao-cientifica-e-o-si), sobre massa, peso e newton nas [leis de Newton](/articles/por-que-o-martelo-e-a-pena-caem-juntos-as-leis-de-newton) e sobre joule e watt em [trabalho e energia](/articles/por-que-dobrar-a-velocidade-quadruplica-a-freada-trabalho-e-energia). Corrente, tensão e potência elétrica aparecem aqui só no que a balança pede, e o artigo sobre eletricidade trata deles com calma.

Pegue papel e caneta, e vamos lá.

## Um padrão que não pode errar

O problema de definir uma unidade por um objeto é que o objeto não tem como errar. Se o cilindro perdesse um grão de poeira, ele continuaria sendo exatamente um quilograma, por definição, e o resto do mundo é que teria ganhado massa.

Isso vai além de uma esquisitice lógica. Em 1889, a primeira Conferência Geral de Pesos e Medidas, a CGPM, sancionou o cilindro e declarou que ele seria, a partir dali, "a unidade de massa". Foram feitos quarenta protótipos parecidos, ajustados para ter praticamente a mesma massa, e a maioria foi entregue aos países que tinham assinado a Convenção do Metro. De tempos em tempos, essas cópias nacionais passavam por uma verificação, em que eram comparadas com o original.

E as verificações mostraram um incômodo. Já na de 1946, em média as massas das cópias estavam se afastando da massa do protótipo internacional. A terceira verificação, feita de 1989 a 1991, confirmou: a diferença mediana nas cópias originais era de cerca de 25 microgramas.

Vinte e cinco microgramas em um quilograma é uma fração de

$$\frac{25 \times 10^{-6}\ \text{g}}{1000\ \text{g}} = 2{,}5 \times 10^{-8},$$

uma parte em quarenta milhões. Numa balança de padaria isso nem aparece. E repare no que a medida não diz: ela mostra que as massas se afastaram umas das outras, não *quem* mudou. Pela regra, o cilindro de Paris nunca mudava.

Havia um segundo problema, mais prático, que o NIST, o instituto de metrologia dos Estados Unidos, descreve assim. Comparar um padrão de $1\ \text{kg}$ com outro de $1\ \text{kg}$ dá uma incerteza de poucas partes em um bilhão. Mas, para chegar a um miligrama, é preciso uma longa cadeia de comparações, e cada degrau soma incerteza: um miligrama medido contra o mesmo quilograma fica com incerteza de poucas partes em dez mil. Quanto menor a massa, pior o resultado.

Um padrão que deriva e que não escala. O metro e o segundo já tinham passado por problemas parecidos, e se livraram deles antes.

## O metro e o segundo saíram na frente

Em 1960, a 11.ª CGPM deu ao sistema o nome de Sistema Internacional de Unidades, o SI. Foi também o ano em que o metro trocou a barra de platina pela luz do criptônio, e o segundo acabaria trocando o céu pelo átomo poucos anos depois. Cada unidade fez esse caminho à sua maneira.

| Unidade | Do que partiu | No meio do caminho | Hoje |
|---|---|---|---|
| metro | $\frac{1}{10\,000\,000}$ do quarto de meridiano terrestre (1791) | barra de platina (1799 e 1889); em 1960, $1\,650\,763{,}73$ comprimentos de onda da luz do criptônio 86 | a distância que a luz percorre em $\frac{1}{299\,792\,458}$ de segundo (1983) |
| segundo | $\frac{1}{86\,400}$ do dia solar médio, como se fazia antes de 1960 | $\frac{1}{31\,556\,925{,}9747}$ do ano tropical de 1900 (1956 e 1960) | $9\,192\,631\,770$ períodos da radiação do césio 133 (1967 e 1968) |
| quilograma | massa de um decímetro cúbico de água; depois, o "quilograma dos arquivos", de platina (1799) | o cilindro de Paris (1889) | $h$ fixada em $6{,}626\,070\,15 \times 10^{-34}\ \text{J s}$ (2019) |

O metro nasceu da Terra. A ideia, de março de 1791, era medir um quarto do meridiano e tomar a décima milionésima parte. A triangulação para achar o comprimento do meridiano levou anos e, em 1799, o padrão de platina foi depositado nos Arquivos da República, em Paris, dedicado "a todos os tempos e a todos os homens". Em 1889 veio o protótipo internacional, de platina e irídio. Depois vieram a luz do criptônio e, por fim, a velocidade da luz, que desde 1983 manda no metro.

O segundo vinha do céu: antes de 1960, era uma fração do dia solar médio. Só que as medidas mostraram irregularidades na rotação da Terra, e uma definição que depende delas não é estável. A primeira saída foi trocar o dia pelo ano tropical de 1900. A segunda, em 1967 e 1968, foi trocar o planeta por um átomo: o césio 133, cuja transição se reproduz com muito mais exatidão.

Em cada caso, o padrão deixou de ser um objeto (ou o movimento de um objeto) e passou a ser uma propriedade da natureza. Com o quilograma foi igual, só que mais tarde. Depois de 1960, segundo o NIST, ele era a única unidade do SI ainda definida por um objeto fabricado, e o BIPM, o Bureau Internacional de Pesos e Medidas, que guarda os padrões, o descreve como a unidade cuja definição passou pela mudança mais fundamental.

## Uma constante no lugar do cilindro

Qual propriedade da natureza serviria para a massa? A escolha foi a **constante de Planck**, $h$.

Ela vem de 1900, quando Max Planck propôs que a energia de uma radiação só pode ser emitida em pacotes, e que a energia de cada pacote é proporcional à frequência $\nu$ (a letra grega "ni"):

$$E = h\nu$$

Por outro lado, a fórmula de Einstein, $E = mc^2$, diz que a massa pode ser medida em energia. Juntando as duas, a massa de qualquer coisa, mesmo de objetos do dia a dia, fica ligada a $h$. É uma ligação sutil, e o jeito de transformá-la numa definição está na **unidade** de $h$.

A constante $h$ se mede em joule vezes segundo. Lembrando que um joule é um newton vezes um metro e que um newton é um quilograma vezes metro por segundo ao quadrado:

$$\text{J s} = \text{N m s} = \frac{\text{kg} \cdot \text{m}}{\text{s}^2} \cdot \text{m} \cdot \text{s} = \text{kg} \cdot \text{m}^2/\text{s}$$

Tem um quilograma dentro da unidade de $h$. O metro e o segundo já estavam fixados, desde 1983 e 1967, pela velocidade da luz $c$ e pela frequência do césio, $\Delta\nu_{\text{Cs}}$. Então, se alguém declarar que o valor numérico de $h$ é exato, a conta fecha sozinha e sobra uma única unidade livre, o quilograma. Foi o que a CGPM fez em 2018. O texto da definição, na brochura do SI, diz:

> O quilograma, símbolo kg, é a unidade de massa do SI. Ele é definido tomando o valor numérico fixo da constante de Planck, $h$, como $6{,}626\,070\,15 \times 10^{-34}$ quando expressa na unidade $\text{J s}$, que é igual a $\text{kg m}^2\,\text{s}^{-1}$, em que o metro e o segundo são definidos em termos de $c$ e $\Delta\nu_{\text{Cs}}$.
>
> (Tradução nossa, da brochura do SI.)

Isolando o quilograma, a mesma brochura traz a conta de trás para a frente:

$$1\ \text{kg} = \left(\frac{h}{6{,}626\,070\,15 \times 10^{-34}}\right) \text{m}^{-2}\,\text{s}$$

Dá para ler isso de um jeito mais concreto. Pela brochura, o quilograma vale cerca de $1{,}4755214 \times 10^{40}$ vezes a quantidade $\frac{h\,\Delta\nu_{\text{Cs}}}{c^2}$. Essa quantidade é a massa que a fórmula $E = mc^2$ associa à energia $h\,\Delta\nu_{\text{Cs}}$ de um pacote de radiação na frequência do césio. Ninguém está pesando luz: é só uma régua escrita em quilogramas. Um quilograma é um número enorme dessas réguas:

```python
>>> h = 6.62607015e-34         # J s, exato
>>> c = 299_792_458            # m/s, exato
>>> dnu = 9_192_631_770        # Hz, exato
>>> energia = h * dnu          # J
>>> energia
6.091102297113866e-24
>>> massa_equivalente = energia / c**2   # kg
>>> massa_equivalente
6.777265312312068e-41
>>> f"{1 / massa_equivalente:.7e}"
'1.4755214e+40'
```

O resultado bate com o da brochura: $1{,}4755214 \times 10^{40}$.

A definição diz *o que é* um quilograma, mas não entrega uma massa na mão. Para isso serve a pergunta seguinte: com a $h$ fixada, como se *realiza* o quilograma, isto é, como se faz uma massa que valha um?

## Como pesar usando a constante de Planck

A brochura diz que dá para realizar o quilograma por qualquer equação da física que ligue massa, $h$, $c$ e a frequência do césio, e cita, entre outras, duas. Uma é contar os átomos de uma esfera de silício de cerca de $1\ \text{kg}$ (a esfera do projeto Avogadro). A outra é a balança de Kibble, que vamos montar agora. Ela é o assunto principal deste artigo, e a ideia dela é bem mais simples do que o nome faz parecer.

### O que a balança precisa

Três ideias de eletricidade bastam. Se você já leu o artigo sobre eletricidade, é revisão; se não, é o mínimo para acompanhar:

- A **corrente** $I$ é a quantidade de **carga elétrica** (medida em coulomb, $\text{C}$) que passa por segundo, e se mede em ampere: $1\ \text{A} = 1\ \text{C/s}$.
- A **tensão** $V$ é a energia por carga, e se mede em volt: $1\ \text{V} = 1\ \text{J/C}$.
- A **potência elétrica** é a energia por segundo. Como a tensão dá a energia por carga e a corrente dá as cargas por segundo, o produto é energia por segundo:

$$P_{\text{ot}} = I \cdot V$$

Do magnetismo, a balança usa duas leis. A primeira: um fio de comprimento $L$, atravessado por uma corrente $I$ e perpendicular a um campo magnético de intensidade $B$, sofre uma força

$$F = B L I.$$

A segunda é de Michael Faraday: se o mesmo fio se move com velocidade $v$ dentro do campo, aparece nele uma tensão

$$V = B L v.$$

Repare que $B$ e $L$ aparecem nas duas. Esse é o truque da balança.

### Dois modos, uma equação

A balança de Kibble foi concebida em 1975 por Bryan Kibble, no Laboratório Nacional de Física do Reino Unido (NPL). Uma bobina (um fio enrolado) fica dentro de um campo magnético de um ímã, e a balança trabalha em dois modos.

![Balança de Kibble em dois modos. No modo força, uma massa m está pendurada na bobina, que está dentro de um campo B; a força BLI para cima equilibra o peso mg. No modo velocidade, não há massa: a bobina sobe com velocidade v e um voltímetro mede a tensão BLv.](imagens/kibble.svg)

*A mesma bobina e o mesmo campo nos dois modos.*

**Modo força.** A massa que se quer pesar fica numa bandeja presa à bobina. Ela puxa a bobina para baixo com o seu peso, $mg$, em que $g$ é a aceleração da gravidade no local (o peso que vimos nas leis de Newton). Aplica-se então uma corrente na bobina, e a força magnética a puxa para cima. Ajusta-se $I$ até as duas forças se igualarem:

$$B L I = m g$$

Poderíamos parar aqui e calcular $m$, mas o produto $B L$ é muito difícil de medir direto com a exatidão necessária. A balança dá a volta nisso.

**Modo velocidade.** Agora tira-se a massa e desliga-se a corrente. A bobina é movida a velocidade constante $v$ dentro do mesmo campo, e a tensão induzida nela é medida:

$$V = B L v$$

Cada modo dá uma equação em que aparece o mesmo $B L$. Isolando $B L$ nas duas:

$$B L = \frac{m g}{I} \qquad \text{e} \qquad B L = \frac{V}{v}$$

Igualando:

$$\frac{m g}{I} = \frac{V}{v} \quad \Rightarrow \quad \boxed{I \cdot V = m \cdot g \cdot v}$$

O campo $B$ e o comprimento $L$ sumiram, e o que sobrou é uma igualdade entre duas potências. Do lado esquerdo, a potência elétrica. Do direito, $m \cdot g \cdot v$ é uma força vezes uma velocidade, ou seja, a potência mecânica: energia por segundo, como no artigo sobre trabalho e energia. A balança compara dois watts. O nome original dela era justamente balança de watt, e foi rebatizada depois em homenagem a Kibble.

Resolvendo para a massa:

$$m = \frac{I \cdot V}{g \cdot v}$$

**Um exemplo com números redondos** (que não são os de uma balança de verdade). Suponha que, no modo velocidade, a bobina suba a $v = 2{,}0\ \text{mm/s}$ e a tensão induzida seja $V = 1{,}00\ \text{V}$. No modo força, a corrente que equilibra a massa é $I = 19{,}6\ \text{mA}$. Com $g = 9{,}8\ \text{m/s}^2$:

```python
>>> g = 9.8          # m/s², no local
>>> v = 0.0020       # m/s
>>> V = 1.00         # V
>>> I = 0.0196       # A
>>> round(V * I / (g * v), 6)
1.0
```

Deu um quilograma. Os dois lados da igualdade também fecham nas unidades: $V \cdot I$ é volt vezes ampere, e um volt vezes um ampere é um watt, porque $\frac{\text{J}}{\text{C}} \cdot \frac{\text{C}}{\text{s}} = \frac{\text{J}}{\text{s}}$; do outro lado, $\text{kg} \cdot \text{m/s}^2 \cdot \text{m/s} = \text{kg}\,\text{m}^2/\text{s}^3$, que é joule por segundo, também um watt.

### Onde está o h

A equação $IV = mgv$ ainda não tem a constante de Planck em lugar nenhum. Ela entra na maneira de medir $V$ e $I$, e é aí que a balança se liga à definição.

Dois efeitos quânticos permitem isso. O **efeito Josephson** relaciona tensão e frequência num circuito supercondutor: no primeiro degrau do efeito, a frequência $f$ dividida pela tensão é a constante de Josephson, $K_{\text{J}} = \frac{2e}{h}$, em que $e$ é a carga elementar. (A frequência é a mesma $\nu$ de antes; aqui ela leva a letra $f$, que nas leis de Newton era o atrito.) Então, medindo uma frequência, que é a grandeza que melhor se mede (como nos relógios atômicos), obtém-se uma tensão:

$$V = \frac{f}{K_{\text{J}}} = \frac{f\,h}{2e}$$

O **efeito Hall quântico** faz o análogo com a resistência: no primeiro patamar, a tensão de Hall dividida pela corrente é a constante de von Klitzing, $R_{\text{K}} = \frac{h}{e^2}$. Com um resistor de resistência $R$, mede-se a corrente pela tensão $V_2$ sobre ele: $I = V_2 / R$.

Vamos juntar tudo num modelo de brinquedo, usando só o primeiro degrau e o primeiro patamar de cada efeito e supondo que o resistor tenha exatamente a resistência $R = R_{\text{K}} = \frac{h}{e^2}$. Seja $V_1$ a tensão induzida no modo velocidade, medida com uma frequência $f_1$, e $V_2$ a tensão sobre o resistor no modo força, medida com uma frequência $f_2$. A potência elétrica é

$$I \cdot V_1 = \frac{V_2}{R} \cdot V_1 = V_1 V_2 \cdot \frac{e^2}{h} = \frac{f_1 h}{2e} \cdot \frac{f_2 h}{2e} \cdot \frac{e^2}{h} = \frac{f_1 f_2}{4}\, h$$

A carga $e$ cancelou e sobrou só $h$ multiplicada por frequências. Portanto, no modelo de brinquedo,

$$m \cdot g \cdot v = \frac{f_1 f_2}{4}\, h \quad \Rightarrow \quad m = \frac{f_1 f_2\, h}{4\, g\, v}$$

A brochura do SI escreve a versão da balança real como $mgv = C h$, em que $C$ é uma constante de calibração que reúne as frequências medidas. A forma é a mesma. O que o brinquedo mostra é o essencial: **a massa sai como $h$ vezes coisas que se medem em metros e segundos**. O $g$ vem de um gravímetro absoluto, um aparelho que mede a gravidade no próprio local. A velocidade $v$ vem de acompanhar a bobina por interferometria a laser, que usa como régua o comprimento de onda da luz. As frequências são o que melhor se mede. E o valor de $h$ é, desde 2019, exato.

### A mesma equação, lida de dois jeitos

Antes de 2019, era a massa que estava fixada (o cilindro valia $1\ \text{kg}$ exato) e $h$ que precisava ser medida, e a balança de Kibble já servia a isso: com uma massa conhecida, ela dá o valor de $h$. Depois da redefinição, lê-se a mesma equação ao contrário: com $h$ exata, ela dá a massa. Nas palavras do NIST, a balança mede $h$ quando a massa é exatamente conhecida, e mede uma massa desconhecida quando $h$ é exata.

Esse caminho de ida e volta foi o que permitiu trocar o cilindro. Em 1999, dois cientistas do NIST, Peter Mohr e Barry Taylor, propuseram fixar o valor de $h$. A CGPM aceitou a ideia com condições: ao menos três experimentos deviam medir $h$ com incerteza relativa de até $50$ partes por bilhão, um deles com até $20$, e todos deviam concordar entre si. Em meados de 2017 as condições foram cumpridas, por balanças de Kibble de vários laboratórios e também por medidas da esfera de silício. O valor final de $h$ saiu com incerteza de cerca de $10$ partes por bilhão, e foi esse valor que virou o valor exato da definição.

## O que mudou na prática: nada

Em novembro de 2018, representantes de 60 países votaram a nova definição, que entrou em vigor em 20 de maio de 2019. A data foi escolhida de propósito: é o Dia Mundial da Metrologia, aniversário da assinatura da Convenção do Metro, em 1875.

E a sua balança de cozinha não notou. O motivo é o número escolhido para $h$. A brochura diz que o valor $6{,}626\,070\,15 \times 10^{-34}$ foi tomado de modo que, no momento da adoção, o quilograma ficasse igual à massa do protótipo, com incerteza relativa de $1 \times 10^{-8}$, a incerteza dos melhores valores de $h$ da época. Por isso o quilograma de 2019 é o mesmo de 2018, dentro do que se conseguia medir.

O que mudou foi o papel de cada coisa. Antes, o protótipo valia $1\ \text{kg}$ exato e $h$ era medida. Agora $h$ é exata e a massa do protótipo é que passa a ser medida: se o cilindro perder um grão de poeira, o quilograma continua o mesmo, e o cilindro é que será medido com um pouco menos de $1\ \text{kg}$. O paradoxo do início desaparece. O cilindro, aliás, continua guardado no BIPM, nas condições fixadas em 1889.

E o que melhorou? Duas coisas. A primeira é que o quilograma deixou de depender de um único objeto num cofre: a definição vale para qualquer laboratório com os meios de realizá-la, seja por uma balança de Kibble, seja por uma esfera de silício. A segunda é a escala: a brochura nota que, com a definição atual, uma realização primária pode ser feita, em princípio, em qualquer ponto da escala de massa, e a cadeia de comparações que fazia a incerteza crescer na direção dos miligramas era justamente o problema apontado pelo NIST.

Uma observação sobre o ampere, já que a balança usa corrente. Ele também mudou em 2019: era definido pela força entre dois fios com corrente e hoje é definido fixando o valor da carga elementar $e$. A brochura diz que se tomou grande cuidado para que as novas definições fossem consistentes com as anteriores: a ideia, de novo, era que o valor não mudasse na prática.

## Resumo

| Ideia | Em uma linha |
|---|---|
| Padrão por objeto | o cilindro de Paris era o quilograma, por definição; as cópias se afastaram dele, em mediana, cerca de $25\ \mu\text{g}$ |
| Metro e segundo | saíram do meridiano e do dia para a luz e para o césio |
| Definição atual | $h = 6{,}626\,070\,15 \times 10^{-34}\ \text{kg m}^2\text{/s}$, exato; metro e segundo já fixados por $c$ e $\Delta\nu_{\text{Cs}}$ |
| Balança de Kibble | modo força: $B L I = m g$; modo velocidade: $V = B L v$ |
| Equação final | $I \cdot V = m \cdot g \cdot v$: potência elétrica igual à mecânica |
| Onde entra $h$ | tensão pelo efeito Josephson, resistência pelo Hall quântico; $m g v = C h$ |
| Na prática | o número de $h$ foi escolhido para o quilograma não mudar |

## Exercícios

1. Partindo de $1\ \text{N} = 1\ \text{kg} \cdot \text{m/s}^2$ e $1\ \text{J} = 1\ \text{N} \cdot \text{m}$, mostre que $1\ \text{J s} = 1\ \text{kg} \cdot \text{m}^2/\text{s}$.

   ::: resposta
   $1\ \text{J s} = 1\ \text{N} \cdot \text{m} \cdot \text{s} = 1\ \frac{\text{kg} \cdot \text{m}}{\text{s}^2} \cdot \text{m} \cdot \text{s} = 1\ \frac{\text{kg} \cdot \text{m}^2 \cdot \text{s}}{\text{s}^2} = 1\ \text{kg} \cdot \text{m}^2/\text{s}$. Por isso a unidade de $h$ carrega o quilograma.
   :::

2. Uma cópia do protótipo, de $1\ \text{kg}$, se afasta $25\ \mu\text{g}$ da massa original. Qual é a fração, em notação científica? Depois, a incerteza relativa de $1 \times 10^{-8}$ na escolha de $h$ vale quantos microgramas em $1\ \text{kg}$, e quantas vezes ela cabe nos $25\ \mu\text{g}$?

   ::: resposta
   A fração é $\frac{25 \times 10^{-6}\ \text{g}}{1000\ \text{g}} = 2{,}5 \times 10^{-8}$. A incerteza de $1 \times 10^{-8}$ em $1000\ \text{g}$ é $10^{-5}\ \text{g} = 10\ \mu\text{g}$, e $\frac{25}{10} = 2{,}5$: a deriva mediana é $2{,}5$ vezes essa incerteza.
   :::

3. Numa balança de Kibble, no modo velocidade, a bobina sobe a $v = 1{,}0\ \text{mm/s}$ e a tensão induzida é $V = 0{,}50\ \text{V}$. No modo força, a corrente que equilibra a massa é $I = 9{,}8\ \text{mA}$. Com $g = 9{,}8\ \text{m/s}^2$, qual é a massa?

   ::: resposta
   $m = \frac{I \cdot V}{g \cdot v} = \frac{0{,}0098 \cdot 0{,}50}{9{,}8 \cdot 0{,}0010}\ \text{kg} = \frac{0{,}0049}{0{,}0098}\ \text{kg} = 0{,}50\ \text{kg}$. A potência elétrica é $4{,}9\ \text{mW}$, igual à mecânica, $m \cdot g \cdot v = 0{,}50 \cdot 9{,}8 \cdot 0{,}0010\ \text{W}$.
   :::

4. Confira a unidade do modelo de brinquedo: mostre que $h \cdot f_1 \cdot f_2$, com $h$ em $\text{J s}$ e as frequências em $\text{Hz} = \text{s}^{-1}$, tem unidade de potência.

   ::: resposta
   $\text{J s} \cdot \text{s}^{-1} \cdot \text{s}^{-1} = \text{J} \cdot \text{s}^{-1} = \text{J/s} = \text{W}$.
   :::

5. Com $h = 6{,}626\,070\,15 \times 10^{-34}\ \text{J s}$ e $\Delta\nu_{\text{Cs}} = 9\,192\,631\,770\ \text{Hz}$, calcule a energia $h\,\Delta\nu_{\text{Cs}}$ e a massa equivalente $\frac{h\,\Delta\nu_{\text{Cs}}}{c^2}$. Quantas vezes essa massa cabe em $1\ \text{kg}$?

   ::: resposta
   $E = h\,\Delta\nu_{\text{Cs}} \approx 6{,}0911 \times 10^{-24}\ \text{J}$. Dividindo por $c^2 = (299\,792\,458)^2\ \text{m}^2/\text{s}^2$: $m \approx 6{,}777 \times 10^{-41}\ \text{kg}$. E $\frac{1\ \text{kg}}{6{,}777 \times 10^{-41}\ \text{kg}} \approx 1{,}4755 \times 10^{40}$, o número da brochura do SI.
   :::

## Concluindo

Começamos com um cilindro num cofre de três fechaduras. Por mais de um século ele foi o quilograma, e esse era o problema: um padrão que é um objeto não tem como estar errado, e quando as cópias passaram a se afastar dele, a definição não tinha como dizer quem mudou.

A saída foi a mesma que o metro e o segundo já tinham trilhado: trocar o objeto por uma propriedade da natureza, no caso a constante de Planck, e deixar que a balança de Kibble, com o seu $IV = mgv$, faça a ponte entre uma massa que se segura na mão e um número que se fixa no papel. Uma mudança tão grande não alterou nenhuma balança de padaria, porque o valor de $h$ foi escolhido para que o quilograma ficasse onde estava.

Vale guardar o método, mais do que o número. Duas potências, uma elétrica e uma mecânica, medidas pela mesma bobina e pelo mesmo campo, cancelam o que é difícil de medir e deixam só o que se mede bem.

Até a próxima!

## Fontes

- [BIPM, *The International System of Units (SI Brochure)*, 9.ª ed.](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf): a definição do quilograma, o valor exato de $h$ e a expressão em $h\,\Delta\nu_{\text{Cs}}/c^2$, as definições do metro e do segundo, o histórico dos padrões, a divergência das cópias, a escolha do valor de $h$ e a equação $mgv = Ch$.
- [NIST, Kilogram: The Kibble Balance](https://www.nist.gov/si-redefinition/kilogram-kibble-balance): os dois modos da balança, $F = IBL$, $V = vBL$ e $IV = mgv$, o gravímetro, o interferômetro e o papel de $h$.
- [NIST, Kilogram: Mass and Planck's Constant](https://www.nist.gov/si-redefinition/kilogram-mass-and-plancks-constant): $E = h\nu$, $E = mc^2$, a constante de Josephson e a de von Klitzing.
- [NIST, Kilogram: Introduction](https://www.nist.gov/si-redefinition/kilogram-introduction): o cilindro, o cofre, a deriva e a escala da incerteza, a proposta de 1999 e os critérios de 2017.
- [NIST, Kilogram: The Past](https://www.nist.gov/si-redefinition/kilogram-past): o quilograma dos arquivos (1799) e a liga do protótipo, 90% de platina e 10% de irídio.
- [LNE, The historical evolution of units](https://metrologie-francaise.lne.fr/en/metrology/history-units): o metro de 1791 como um décimo-milionésimo do quarto de meridiano, os padrões de 1799 e a Convenção do Metro.
- [OpenStax, University Physics Vol. 2, 9.1 Electrical Current](https://openstax.org/books/university-physics-volume-2/pages/9-1-electrical-current), [7.2 Electric Potential and Potential Difference](https://openstax.org/books/university-physics-volume-2/pages/7-2-electric-potential-and-potential-difference) e [9.5 Electrical Energy and Power](https://openstax.org/books/university-physics-volume-2/pages/9-5-electrical-energy-and-power): corrente, tensão e a potência $P = IV$.
- [OpenStax, University Physics Vol. 2, 11.4 Magnetic Force on a Current-Carrying Conductor](https://openstax.org/books/university-physics-volume-2/pages/11-4-magnetic-force-on-a-current-carrying-conductor) e [13.3 Motional Emf](https://openstax.org/books/university-physics-volume-2/pages/13-3-motional-emf): a força sobre um fio com corrente e a tensão induzida num fio em movimento.
- H. Moysés Nussenzveig, *Curso de Física Básica*, vol. 3 (Eletromagnetismo), Blucher, cap. 7 (Campo magnético) e cap. 9 (A lei da indução): o campo magnético e a indução eletromagnética.
