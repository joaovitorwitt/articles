---
titulo: "Por que a lâmpada acende na hora se os elétrons quase não andam? Carga, corrente, tensão e a lei de Ohm"
slug: por-que-a-lampada-acende-na-hora-se-os-eletrons-quase-nao-andam-carga-corrente-tensao-e-a-lei-de-ohm
descricao: "Carga, corrente, tensão e a lei de Ohm, a potência do chuveiro, o fusível e os circuitos em série e em paralelo, com as contas feitas passo a passo."
serie: fisica-basica
ordem: 7
tags: [física]
requisitos: [por-que-o-martelo-e-a-pena-caem-juntos-as-leis-de-newton, por-que-dobrar-a-velocidade-quadruplica-a-freada-trabalho-e-energia, o-que-o-taximetro-calcula-funcoes-e-graficos, quantos-graos-de-areia-cabem-no-universo-notacao-cientifica-e-o-si]
data: "2027-02-08"
status: pronto
---

Você aperta o interruptor e a lâmpada acende. Não existe intervalo: nenhum "carregando", nenhuma espera. Mas pense no que está acontecendo dentro do fio, porque a conta é estranha.

Num fio de cobre de instalação residencial, com a corrente máxima que ele costuma aguentar, cada elétron anda a cerca de $0{,}45\ \text{mm/s}$. Se o interruptor ficasse a um metro da lâmpada, o elétron que saiu dele agora só chegaria lá daqui a uns 37 minutos. E a lâmpada acende em menos de um piscar de olhos.

Então o que acende a lâmpada? E o que é, afinal, essa tal de "eletricidade" que a conta de luz cobra? Neste artigo vamos montar o vocabulário todo, passo a passo: **carga**, **corrente**, **tensão** e **resistência**. No fim, você vai resolver as contas de um chuveiro, de uma bateria de celular e de um fusível com uma única fórmula de três letras, $V = R \cdot I$.

Pegue papel e caneta, que a conta sai fácil.

## Uma pilha de discos

Essa história começa com uma rã dissecada. O médico italiano Luigi Galvani estudava a eletricidade nos músculos desses bichos e defendia a existência de uma "eletricidade animal". O físico Alessandro Volta, amigo dele, desconfiou: para Volta, o ingrediente que importava era usar dois metais diferentes junto com um tecido úmido.

Volta fez então os próprios experimentos. Quando separava duas placas de metais diferentes, como prata e zinco, ou cobre e zinco, com papel ou pano molhado em água salgada, as placas geravam uma pequena corrente elétrica. Para multiplicar o efeito, ele cortou discos de metal e os empilhou, cada par separado por papel molhado. Nascia a **pilha** de Volta, e o nome vem do jeito mesmo: uma pilha de discos.

Em 20 de março de 1800, Volta contou tudo numa carta ao presidente da Royal Society, Joseph Banks. A carta foi lida na Sociedade em 26 de junho e publicada no fim daquele ano. Seis semanas depois do aviso, dois ingleses, William Nicholson e Anthony Carlisle, ligaram uma pilha a um recipiente com água e viram o líquido se separar em hidrogênio e oxigênio. Uma pilha de discos molhados em água salgada passava a ser uma ferramenta de laboratório.

O nome de Volta ficou na unidade que mede o que a pilha entrega, o **volt**. Já chegamos lá. Antes, precisamos saber o que corre no fio.

## Carga elétrica

A matéria tem uma propriedade que as [leis de Newton](/articles/por-que-o-martelo-e-a-pena-caem-juntos-as-leis-de-newton) não mencionam: a **carga elétrica**. Ela vem em dois tipos, que por convenção chamamos de positiva e negativa. Cargas do mesmo tipo se repelem, e cargas de tipos opostos se atraem. A unidade de carga no SI é o **coulomb**, de símbolo $\text{C}$, em homenagem ao físico francês Charles-Augustin de Coulomb.

Quem carrega a carga, na matéria comum, são partículas minúsculas. O próton tem a menor carga positiva possível de uma partícula livre, e o elétron tem exatamente a mesma carga com o sinal trocado. O valor, chamado de **carga elementar** e escrito $e$, foi fixado pelo SI como exato (é uma das sete constantes da redefinição de 2019, do artigo de notação científica e SI):

$$e = 1{,}602\,176\,634 \times 10^{-19}\ \text{C}$$

Um coulomb, portanto, é uma carga enorme em termos de partículas: cerca de $6 \times 10^{18}$ cargas elementares. Esse tipo de número é o motivo de a [notação científica](/articles/quantos-graos-de-areia-cabem-no-universo-notacao-cientifica-e-o-si) existir.

Os átomos normalmente têm tantos prótons quanto elétrons, e por isso a matéria ao nosso redor é neutra. Quando um objeto fica "carregado", ele só ganhou ou perdeu alguns elétrons. E aqui entra uma regra que vai sustentar o resto do artigo: a **conservação da carga**. Em um sistema fechado, a soma de todas as cargas é constante. A carga pode passar de um corpo para outro, mas ninguém a cria nem a destrói.

Guarde essa frase, porque ela vai desfazer um mal-entendido daqui a pouco.

E a força? Dois corpos carregados exercem força um no outro, sem se tocar. O valor depende das cargas e da distância: a força é proporcional ao produto das duas cargas e inversamente proporcional ao quadrado da distância entre elas. Dobrar a distância divide a força por quatro, e dobrar uma das cargas dobra a força. Essa é a lei de Coulomb, que aqui fica só nessa proporcionalidade, porque o resto da história pede campos elétricos, e eles ficam para outra hora.

## Corrente elétrica

Se as cargas se movem, temos uma **corrente elétrica**. Ela mede quanta carga atravessa uma seção do fio (um "corte" transversal, como a fatia de um salame) em cada segundo:

$$I = \frac{\Delta Q}{\Delta t}$$

Se você leu o artigo de [cinemática](/articles/qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao), a ideia é a mesma da velocidade: variação de uma coisa dividida pelo tempo. Aqui a coisa que varia é a carga que passou. A unidade é o **ampere**, símbolo $\text{A}$, em homenagem ao físico francês André-Marie Ampère, e sua definição segue direto da fórmula:

$$1\ \text{A} = 1\ \frac{\text{C}}{\text{s}}$$

Um ampere é um coulomb por segundo. É em amperes que se especificam os disjuntores da sua casa e os fusíveis do seu carro.

Uma curiosidade de sinal. Nos metais, quem anda são os elétrons, que têm carga negativa. Mas a convenção é que a **corrente convencional** aponta no sentido do campo elétrico, o mesmo em que andariam cargas positivas. Cargas negativas indo para um lado equivalem a cargas positivas indo para o outro, e é esse segundo desenho que se usa nos esquemas. A conta dá o mesmo.

Quantos elétrons passam por segundo numa corrente de $20\ \text{A}$? Cada um carrega $e$, então basta dividir:

$$\frac{20\ \text{C/s}}{1{,}602 \times 10^{-19}\ \text{C}} \approx 1{,}25 \times 10^{20}\ \text{elétrons por segundo}$$

São mais de cem bilhões de bilhões de elétrons por segundo atravessando cada ponto do fio. Com tanta gente passando, não precisa que cada um ande depressa.

### Quem anda devagar e quem anda depressa

Agora dá para entender o enigma da abertura. Imagine um fio de cobre com $n$ elétrons livres por metro cúbico, de área de seção $A$. Se os elétrons andam em média com uma **velocidade de deriva** $v_d$, então em um intervalo $\Delta t$ passam pela seção todos os que estavam, no começo do intervalo, a uma distância de até $v_d \cdot \Delta t$ dela, antes da seção. Esses elétrons ocupam um volume $A \cdot v_d \cdot \Delta t$, e são $n \cdot A \cdot v_d \cdot \Delta t$ deles. Cada um com carga $q$, a carga total que passou é $\Delta Q = n \cdot q \cdot A \cdot v_d \cdot \Delta t$. Dividindo por $\Delta t$:

$$I = n \cdot q \cdot A \cdot v_d$$

Vamos aos números do exemplo clássico dos livros de física: um fio de cobre de $2{,}053\ \text{mm}$ de diâmetro, do tipo que se usa em instalações residenciais, com $20\ \text{A}$, a corrente máxima que o livro de física universitária da OpenStax diz que um fio desses costuma aguentar. Supondo um elétron livre por átomo de cobre, a densidade do cobre de $8{,}80 \times 10^3\ \text{kg/m}^3$, a massa atômica de $63{,}54\ \text{g/mol}$ e a constante de Avogadro de $6{,}02 \times 10^{23}$ átomos por mol:

```python
>>> import math
>>> I = 20.0                              # corrente, em A
>>> q = 1.60e-19                          # carga do elétron, em C (arredondada)
>>> n = 8.80e3 / 63.54e-3 * 6.02e23       # elétrons livres por m³
>>> A = math.pi * (2.053e-3 / 2) ** 2     # área da seção, em m²
>>> vd = I / (n * q * A)                  # velocidade de deriva, em m/s
>>> round(vd, 6)
0.000453
>>> round(1 / vd / 60)                    # minutos para andar 1 metro
37
```

A velocidade de deriva é de cerca de $0{,}45\ \text{mm/s}$. Isso bate com o que os livros dizem: as cargas costumam derivar a algo da ordem de $10^{-4}\ \text{m/s}$.

Então por que a lâmpada acende na hora? Porque o fio já está cheio de elétrons livres, de ponta a ponta, antes de você apertar o interruptor. Quando a chave fecha, o que se propaga pelo fio é uma mudança no campo elétrico, que passa de ponto em ponto quase na velocidade da luz e põe os elétrons em movimento pelo fio inteiro. Um entra de um lado, outro sai quase de imediato do outro. Os sinais elétricos viajam a algo da ordem de $10^8\ \text{m/s}$, uma fração considerável da velocidade da luz. É como abrir uma torneira de mangueira que já está cheia: a água sai na hora, embora a água que você acabou de pôr no começo leve um tempão para chegar ao fim.

Agora o mal-entendido prometido. Quando se diz que o chuveiro "gasta eletricidade", não é a carga que se gasta: pelo princípio da conservação, tudo o que entra no chuveiro sai dele. A corrente que volta é igual à que foi. O que o chuveiro consome é **energia**, e quem carrega essa energia é o tema da próxima seção.

## Tensão elétrica

No artigo de [trabalho e energia](/articles/por-que-dobrar-a-velocidade-quadruplica-a-freada-trabalho-e-energia), um corpo a uma altura $h$ tinha energia potencial $E_p$ por estar no campo gravitacional da Terra. Uma carga elétrica num campo elétrico também. Ela tem **energia potencial elétrica**, com a mesma lógica: a força do campo realiza trabalho sobre ela quando ela se move, e esse trabalho vira, por exemplo, energia cinética.

Para comparar situações, é útil falar em energia **por carga**, e esse número tem nome. A **tensão elétrica** $V$ (ou diferença de potencial) entre dois pontos é a variação da energia potencial de uma carga que vai de um ponto ao outro, dividida pela carga:

$$V = \frac{\Delta E_p}{q}$$

A unidade, energia por carga, é joule por coulomb, e esse nome composto é o **volt**:

$$1\ \text{V} = 1\ \frac{\text{J}}{\text{C}}$$

Uma pilha de $1{,}5\ \text{V}$ entrega $1{,}5\ \text{J}$ para cada coulomb de carga que passa por ela. Pense na tensão como a altura de uma queda d'água: a água, aqui, é a carga, e a altura é quanta energia cada pedacinho dela perde ao descer.

Tensão não é energia, e é um erro comum confundir as duas. Duas baterias podem ter a mesma tensão e guardar quantidades de energia muito diferentes, porque a energia total é $\Delta E_p = q \cdot V$: uma bateria grande tem mais carga para mover.

**Exemplo: a bateria do celular.** Uma bateria de celular de $4000\ \text{mAh}$ e $3{,}7\ \text{V}$ guarda quanta energia? Os "mAh" são uma unidade de carga: $4000\ \text{mA} \cdot \text{h}$ é uma corrente de $4\ \text{A}$ durante uma hora, e uma hora tem $3600\ \text{s}$:

$$Q = 4\ \text{A} \cdot 3600\ \text{s} = 14\,400\ \text{C}$$

A energia é a carga vezes a tensão:

$$\Delta E_p = 14\,400\ \text{C} \cdot 3{,}7\ \text{V} = 53\,280\ \text{J}$$

São cerca de $53\ \text{kJ}$, o suficiente para erguer uma pessoa de $80\ \text{kg}$ por uns $68\ \text{m}$, pela conta do $mgh$ do artigo de trabalho e energia (com $g = 9{,}8\ \text{m/s}^2$).

## Resistência e a lei de Ohm

Se você liga uma pilha a um fio, a corrente que passa depende da pilha e do fio. O jeito de medir esse "quanto o fio atrapalha" tem um nome: **resistência**. Quanto maior a resistência, menor a corrente para a mesma tensão.

Quem estudou isso a fundo foi Georg Simon Ohm, professor alemão. Em 1826, ele descreveu a condução da eletricidade em circuitos de um jeito matemático, modelado no estudo de Fourier sobre a condução do calor. Em 1827 ele reuniu tudo no livro *Die galvanische Kette, mathematisch bearbeitet* ("A cadeia galvânica, tratada matematicamente"), onde aparece o que hoje chamamos de **lei de Ohm**. O livro foi recebido com pouco entusiasmo, e Ohm, magoado, largou em março de 1828 o cargo que tinha em Colônia. Hoje o nome dele está na unidade de resistência, o **ohm**, escrito com a letra grega ômega maiúscula, $\Omega$.

Ohm mediu a tensão e a corrente em circuitos com fios de comprimentos diferentes e mostrou que, em um fio de metal, a corrente é proporcional à tensão aplicada. Dobre a tensão, e a corrente dobra. Na forma que se usa hoje:

$$V = R \cdot I$$

A constante de proporcionalidade $R$ é a resistência. Isolando, $R = \frac{V}{I}$, e a unidade sai direto: $1\ \Omega = 1\ \text{V/A}$. Um resistor de $1\ \Omega$ deixa passar $1\ \text{A}$ quando a tensão sobre ele é de $1\ \text{V}$.

Se você leu o artigo de [funções](/articles/o-que-o-taximetro-calcula-funcoes-e-graficos), a figura abaixo é velha conhecida. Pondo a corrente no eixo horizontal e a tensão no vertical, $V = R \cdot I$ é uma função afim com valor inicial zero, uma reta que passa pela origem, e a resistência é a **inclinação**.

![Tensão em função da corrente para dois resistores: retas pela origem, com inclinações 4 e 2 ohms](imagens/grafico_ohm.svg)

Na reta de $R = 4\ \Omega$, o ponto de $2\ \text{A}$ está em $8\ \text{V}$, e a inclinação é $\frac{8\ \text{V}}{2\ \text{A}} = 4\ \Omega$. Para a mesma tensão, o resistor de $4\ \Omega$ deixa passar menos corrente.

Um aviso. A lei de Ohm não é uma lei da natureza, como as de Newton: é uma regra **empírica**, observada em muitos materiais e não em todos. Os que a obedecem, com a corrente proporcional à tensão, são chamados de **ôhmicos**. Um fio de metal e um resistor comum são. Um diodo, componente que só deixa a corrente passar num sentido, não: o gráfico dele é uma curva, não uma reta. A fórmula $V = R \cdot I$ vale como definição de $R$ em qualquer caso, mas só nos ôhmicos o $R$ é uma constante.

## Potência e o efeito Joule

Quando uma carga atravessa um resistor, ela perde energia potencial: a tensão é justamente essa energia por carga. Para onde vai a energia? Os elétrons vão trombando nos átomos do material, e a energia vira energia térmica, o material esquenta. É o mesmo destino da energia do carro que freia: o atrito do chão a transforma em calor, e aqui é o "atrito" dos elétrons com a rede de átomos. Esse aquecimento é o **efeito Joule**: foi James Joule quem formulou, em 1840, a lei do calor gerado num fio, proporcional ao quadrado da corrente vezes a resistência, e a lei levou o nome dele.

Quanto de energia por segundo? No artigo de trabalho e energia, a **potência** é a energia transferida por unidade de tempo. Uma carga $\Delta Q$ que cai por uma tensão $V$ perde $\Delta Q \cdot V$ de energia, e a energia por segundo é:

$$P_{\text{ot}} = \frac{\Delta Q \cdot V}{\Delta t} = V \cdot I$$

Volts vezes amperes dá o watt: $1\ \text{V} \cdot 1\ \text{A} = 1\ \frac{\text{J}}{\text{C}} \cdot \frac{\text{C}}{\text{s}} = 1\ \frac{\text{J}}{\text{s}} = 1\ \text{W}$. Se o componente for um resistor, a lei de Ohm permite reescrever isso de dois outros jeitos:

$$P_{\text{ot}} = V \cdot I = R \cdot I^2 = \frac{V^2}{R}$$

A segunda forma mostra uma coisa importante: dobrar a corrente em um resistor **quadruplica** a potência, e portanto o aquecimento.

**Exemplo: o chuveiro.** Um chuveiro de $5500\ \text{W}$ ligado a $220\ \text{V}$. Qual é a corrente? De $P_{\text{ot}} = V \cdot I$:

$$I = \frac{5500\ \text{W}}{220\ \text{V}} = 25\ \text{A}$$

E a resistência elétrica dele (a peça que esquenta a água, aliás, também se chama resistência)?

$$R = \frac{V}{I} = \frac{220\ \text{V}}{25\ \text{A}} = 8{,}8\ \Omega$$

Num banho de 15 minutos, a energia usada é a potência vezes o tempo, $5500\ \text{W} \cdot 900\ \text{s} = 4{,}95 \times 10^6\ \text{J}$. A conta de luz não usa joules, e sim o quilowatt-hora, que vale $1\ \text{kW} \cdot \text{h} = 3{,}6 \times 10^6\ \text{J}$. O banho gasta, então, $\frac{4{,}95 \times 10^6}{3{,}6 \times 10^6} = 1{,}375\ \text{kW} \cdot \text{h}$.

**Exemplo: o fusível.** O mesmo efeito, agora de propósito. Um **fusível** é um pedaço curto de fio, com baixo ponto de fusão, projetado para esquentar e romper quando a corrente passa do valor nominal. Ele se sacrifica para proteger o resto do circuito. Se o chuveiro de $25\ \text{A}$ do exemplo anterior fosse ligado a um circuito protegido por um fusível de $15\ \text{A}$, o fio do fusível esquentaria além da conta e romperia, e o banho acabaria antes de começar. O fio da parede é protegido pelo mesmo motivo: a potência perdida nele cresce com $R \cdot I^2$, e corrente demais esquenta o fio mais do que ele aguenta.

## Resistores em série e em paralelo

Um circuito de verdade raramente tem um resistor só. Há duas formas básicas de ligar dois deles.

![Dois resistores em série e dois em paralelo, ligados à mesma pilha](imagens/circuitos.svg)

**Em série**, a corrente passa por um e depois pelo outro, sem escolha de caminho. Como a carga se conserva e não se acumula em lugar nenhum, a corrente $I$ é a mesma nos dois. Já a tensão se divide: cada carga perde energia primeiro no $R_1$ e depois no $R_2$, e a perda total por carga é a soma, $V = V_1 + V_2$. Aplicando a lei de Ohm em cada um:

$$V = R_1 \cdot I + R_2 \cdot I = (R_1 + R_2) \cdot I$$

Ou seja, os dois juntos agem como um resistor só, de resistência $R = R_1 + R_2$. Em série, as resistências **somam**.

**Em paralelo**, a corrente tem dois caminhos, e os dois resistores estão ligados nos mesmos dois pontos, os **nós** do circuito. A tensão entre dois pontos não depende do caminho, então $V$ é a mesma nos dois. Quem se divide é a corrente: a carga que chega a um nó se conserva, e a corrente total é a soma das correntes dos ramos, $I = I_1 + I_2$. Aplicando a lei de Ohm em cada ramo, $I_1 = \frac{V}{R_1}$ e $I_2 = \frac{V}{R_2}$:

$$I = \frac{V}{R_1} + \frac{V}{R_2} = V \cdot \left( \frac{1}{R_1} + \frac{1}{R_2} \right)$$

O resistor equivalente $R$ deixa passar a mesma corrente com a mesma tensão, então $I = \frac{V}{R}$, e daí:

$$\frac{1}{R} = \frac{1}{R_1} + \frac{1}{R_2}$$

Em paralelo, são os **inversos** que somam. Experimente com $R_1 = 6\ \Omega$ e $R_2 = 3\ \Omega$: $\frac{1}{R} = \frac{1}{6} + \frac{1}{3} = \frac{1}{2}$, então $R = 2\ \Omega$. A resistência equivalente é menor que a menor das duas, e isso faz sentido: abrir um segundo caminho só facilita a passagem. É por isso que ligar muitos aparelhos na mesma tomada faz a corrente total subir, e o fusível se aproxima do limite.

Para três ou mais resistores o raciocínio é o mesmo, e uma função de Python resolve:

```python
>>> def paralelo(*resistencias):
...     return 1 / sum(1 / r for r in resistencias)
>>> paralelo(6, 3)
2.0
>>> paralelo(10, 10, 10, 10)
2.5
```

Quatro resistores iguais de $10\ \Omega$ em paralelo dão $\frac{10}{4} = 2{,}5\ \Omega$.

## Resumo

| Grandeza | Símbolo | Unidade | Relação |
|---|---|---|---|
| Carga | $Q$ ou $q$ | coulomb ($\text{C}$) | $e = 1{,}602\,176\,634 \times 10^{-19}\ \text{C}$; conserva-se |
| Corrente | $I$ | ampere ($\text{A}$) | $I = \frac{\Delta Q}{\Delta t}$; $1\ \text{A} = 1\ \text{C/s}$ |
| Tensão | $V$ | volt ($\text{V}$) | $V = \frac{\Delta E_p}{q}$; $1\ \text{V} = 1\ \text{J/C}$ |
| Resistência | $R$ | ohm ($\Omega$) | $V = R \cdot I$; $1\ \Omega = 1\ \text{V/A}$ |
| Potência | $P_{\text{ot}}$ | watt ($\text{W}$) | $P_{\text{ot}} = V \cdot I = R \cdot I^2 = \frac{V^2}{R}$ |
| Em série | | | $I$ igual, tensões somam, $R = R_1 + R_2$ |
| Em paralelo | | | $V$ igual, correntes somam, $\frac{1}{R} = \frac{1}{R_1} + \frac{1}{R_2}$ |

## Exercícios

1. Uma corrente de $2\ \text{A}$ passa por um fio durante $30\ \text{s}$. Qual é a carga que atravessou uma seção do fio? Quantos elétrons são, aproximadamente?

   ::: resposta
   De $I = \frac{\Delta Q}{\Delta t}$, $\Delta Q = I \cdot \Delta t = 2\ \text{A} \cdot 30\ \text{s} = 60\ \text{C}$. O número de elétrons é $\frac{60}{1{,}602 \times 10^{-19}} \approx 3{,}7 \times 10^{20}$.
   :::

2. Um resistor tem $12\ \text{V}$ sobre ele e é atravessado por $0{,}5\ \text{A}$. Qual é a resistência? Qual seria a corrente com $30\ \text{V}$, supondo que ele seja ôhmico?

   ::: resposta
   $R = \frac{V}{I} = \frac{12}{0{,}5} = 24\ \Omega$. Com $30\ \text{V}$: $I = \frac{30}{24} = 1{,}25\ \text{A}$.
   :::

3. Um chuveiro de $4400\ \text{W}$ é ligado a $220\ \text{V}$. Qual é a corrente? E a resistência? Um fusível de $15\ \text{A}$ aguentaria?

   ::: resposta
   $I = \frac{4400}{220} = 20\ \text{A}$ e $R = \frac{220}{20} = 11\ \Omega$. Como $20\ \text{A}$ passa de $15\ \text{A}$, o fusível rompe.
   :::

4. Dois resistores, de $100\ \Omega$ e de $150\ \Omega$, são ligados em série a uma bateria de $12\ \text{V}$. Qual é a corrente e qual é a tensão sobre cada um?

   ::: resposta
   $R = 100 + 150 = 250\ \Omega$ e $I = \frac{12}{250} = 0{,}048\ \text{A}$. As tensões são $V_1 = 100 \cdot 0{,}048 = 4{,}8\ \text{V}$ e $V_2 = 150 \cdot 0{,}048 = 7{,}2\ \text{V}$, que somam os $12\ \text{V}$.
   :::

5. Dois resistores, de $30\ \Omega$ e de $60\ \Omega$, são ligados em paralelo à mesma bateria de $12\ \text{V}$. Qual é a resistência equivalente, a corrente total e a corrente em cada ramo?

   ::: resposta
   $\frac{1}{R} = \frac{1}{30} + \frac{1}{60} = \frac{3}{60} = \frac{1}{20}$, então $R = 20\ \Omega$. A corrente total é $\frac{12}{20} = 0{,}6\ \text{A}$. Em cada ramo, $I_1 = \frac{12}{30} = 0{,}4\ \text{A}$ e $I_2 = \frac{12}{60} = 0{,}2\ \text{A}$, que somam $0{,}6\ \text{A}$.
   :::

6. No fio de cobre do artigo, a velocidade de deriva com $20\ \text{A}$ é de $0{,}45\ \text{mm/s}$. Qual seria com $10\ \text{A}$ no mesmo fio?

   ::: resposta
   De $I = n \cdot q \cdot A \cdot v_d$, com $n$, $q$ e $A$ fixos, $v_d$ é proporcional a $I$. Com metade da corrente, a deriva cai para a metade: cerca de $0{,}23\ \text{mm/s}$.
   :::

## Concluindo

Começamos com uma lâmpada que acende sem esperar, e o motivo agora é claro: o fio já está cheio de elétrons, e o que corre nele, na velocidade de uma fração da luz, é o empurrão, e não os elétrons em si. Eles andam menos de um milímetro por segundo, e a corrente é a conta de quantos passam por segundo, $I = \frac{\Delta Q}{\Delta t}$.

No caminho, juntamos três grandezas numa regra só. A tensão é a energia por carga, a corrente é a carga por segundo, e a resistência é o fator entre as duas, na lei que Ohm publicou em 1827 e que o mundo demorou a ler: $V = R \cdot I$. Dali saíram a potência, o chuveiro, o fusível, e as duas maneiras de ligar resistores.

Uma coisa ficou para depois. O ampere, que definimos como um coulomb por segundo, já foi definido de outro jeito, pela força entre dois fios com corrente, e hoje é definido fixando o valor da carga elementar $e$, aquele número exato do começo. A mudança veio junto com a do quilograma, que deixou de ser a massa de um objeto guardado num cofre e passou a depender de uma balança que compara potência mecânica com potência elétrica, a balança de Kibble. Essa história merece um artigo só dela.

Até a próxima!

## Fontes

- [OpenStax, *University Physics*, vol. 2, seção 5.1: Electric Charge](https://openstax.org/books/university-physics-volume-2/pages/5-1-electric-charge) e [seção 5.3: Coulomb's Law](https://openstax.org/books/university-physics-volume-2/pages/5-3-coulombs-law): os dois tipos de carga, o coulomb, a carga do próton e do elétron, a conservação da carga e a força entre cargas.
- [OpenStax, *University Physics*, vol. 2, seção 9.1: Electrical Current](https://openstax.org/books/university-physics-volume-2/pages/9-1-electrical-current) e [seção 9.2: Model of Conduction in Metals](https://openstax.org/books/university-physics-volume-2/pages/9-2-model-of-conduction-in-metals): corrente como taxa de passagem de carga, o ampere, o sentido convencional, a velocidade de deriva, a velocidade do sinal e o exemplo do fio de cobre.
- [OpenStax, *University Physics*, vol. 2, seção 7.2: Electric Potential and Potential Difference](https://openstax.org/books/university-physics-volume-2/pages/7-2-electric-potential-and-potential-difference): a tensão como energia por carga e o volt.
- [OpenStax, *University Physics*, vol. 2, seção 9.4: Ohm's Law](https://openstax.org/books/university-physics-volume-2/pages/9-4-ohms-law): a lei de Ohm, materiais ôhmicos e a resistência como inclinação da reta.
- [OpenStax, *University Physics*, vol. 2, seção 9.5: Electrical Energy and Power](https://openstax.org/books/university-physics-volume-2/pages/9-5-electrical-energy-and-power): a potência elétrica, o aquecimento, o quilowatt-hora e o fusível.
- [BIPM, *The International System of Units* (brochura do SI, 9ª edição)](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf): o valor exato da carga elementar, as unidades derivadas coulomb, volt, ohm e watt, e as definições antiga e atual do ampere e do quilograma.
- [Linda Hall Library, Alessandro Volta](https://lindahall.org/alessandro-volta) e [IEEE Spectrum, *The First Battery Was Inspired By a Dead Frog*](https://spectrum.ieee.org/voltaic-pile-first-battery): a pilha de discos, a carta de 1800 a Joseph Banks e a eletrólise de Nicholson e Carlisle.
- [MacTutor, Georg Simon Ohm](https://mathshistory.st-andrews.ac.uk/Biographies/Ohm/): o modelo inspirado em Fourier, o livro de 1827 e a recepção fria e a saída de Colônia.
- [National High Magnetic Field Laboratory, James Joule](https://nationalmaglab.org/magnet-academy/history-of-electricity-magnetism/pioneers/james-joule/): a lei de Joule, de 1840, para o calor gerado num fio.
