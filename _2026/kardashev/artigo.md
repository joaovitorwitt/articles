---
titulo: "Qual é a nota da humanidade na escala de Kardashev? A conta da energia até as estrelas"
slug: qual-e-a-nota-da-humanidade-na-escala-de-kardashev-a-conta-da-energia-ate-as-estrelas
descricao: "Em que nota a humanidade está na escala de Kardashev (0,73), como se calcula, e o que a conta da energia diz sobre chegar às estrelas."
serie: fisica-basica
ordem: 9
tags: [física]
requisitos: [quantos-graos-de-areia-cabem-no-universo-notacao-cientifica-e-o-si, por-que-dobrar-a-velocidade-quadruplica-a-freada-trabalho-e-energia]
data: "2026-12-25"
status: pronto
---

Em 18 de novembro de 2026, a Voyager 1 chegou a $25{,}9$ bilhões de quilômetros da Terra. É a distância que a luz percorre em 24 horas, e por isso a NASA chamou o marco de **um dia-luz**. Nenhum outro objeto feito por humanos tinha ido tão longe.

A conta é a da velocidade da luz, vista no artigo sobre [notação científica e o SI](/articles/quantos-graos-de-areia-cabem-no-universo-notacao-cientifica-e-o-si):

$$299\,792\,458\ \text{m/s} \times 86\,400\ \text{s} \approx 2{,}59 \times 10^{10}\ \text{km}$$

A sonda foi lançada em 1977 e entrou no espaço interestelar em 2012. Foram mais de 49 anos de viagem para andar um dia-luz.

Agora olhe para a estrela mais próxima, Proxima Centauri. Ela fica a cerca de $4{,}24$ anos-luz, e um ano-luz tem uns 365 dias-luz. Dá cerca de $1550$ dias-luz. Com a velocidade da Voyager 1, que é de uns $17\ \text{km/s}$, a viagem levaria mais de 70 mil anos.

Talvez a humanidade nunca chegue às estrelas. Ou talvez chegue, com uma máquina muito diferente da Voyager. Este artigo não vai decidir isso, mas vai mostrar de que a resposta depende, e a conversa começa por uma palavra que já apareceu aqui: **energia**. Vamos usar uma régua que um astrofísico russo propôs em 1964, medir onde a humanidade está nela e, no fim, voltar à pergunta das estrelas com a conta na mão.

Pegue a calculadora, que ela vai ser útil.

## Uma régua feita para civilizações

Em 1964, o astrofísico soviético Nikolai Kardashev publicou o artigo "Transmissão de informação por civilizações extraterrestres". A ideia dele foi classificar as civilizações pela **potência** que usam, isto é, pela energia gasta por segundo. Quanto mais energia, mais avançada. Ele definiu três tipos, com valores de referência:

- **Tipo I:** o nível então alcançado na Terra, cerca de $4 \times 10^{12}\ \text{W}$. Hoje o tipo I costuma ser descrito como o de uma civilização que aproveita toda a luz que a sua estrela manda ao planeta, o que para a Terra dá cerca de $2 \times 10^{17}\ \text{W}$.
- **Tipo II:** uma civilização que usa a potência de uma estrela inteira, que para o Sol é de cerca de $4 \times 10^{26}\ \text{W}$.
- **Tipo III:** uma civilização que usa a potência de uma galáxia, da ordem de $4 \times 10^{37}\ \text{W}$.

O watt (W) é o joule por segundo, como vimos no artigo sobre [trabalho e energia](/articles/por-que-dobrar-a-velocidade-quadruplica-a-freada-trabalho-e-energia), e a potência é $P_{\text{ot}} = \frac{E}{\Delta t}$. O $P$ ficou com o peso, por isso a potência leva o índice "ot".

Repare no salto entre os tipos: do II para o III, a potência multiplica por cerca de cem bilhões ($4 \times 10^{37}$ dividido por $4 \times 10^{26}$ dá $10^{11}$). A escala não tem degraus pequenos.

Um detalhe interessante: no começo, o tipo I de Kardashev era basicamente a humanidade de 1964. Desde então, a conversa mudou de sentido. A escala nasceu para pensar em outras civilizações, mas trabalhos recentes a aplicam também à Terra, e é isso que vamos fazer.

## De joules por ano a watts

Para colocar a humanidade na régua, precisamos da nossa potência. A conta é uma divisão: a energia que o mundo consome em um ano, dividida pelos segundos de um ano.

Segundo o Energy Institute, o consumo mundial de energia primária (a energia que entra no sistema, como combustíveis e outras fontes, antes de ser transformada) foi de $600{,}3$ exajoules em 2025, $1{,}7\%$ a mais que em 2024. O prefixo exa quer dizer $10^{18}$, então:

$$600{,}3\ \text{EJ} = 6{,}003 \times 10^{20}\ \text{J}$$

Um ano de 365 dias tem $3{,}1536 \times 10^7\ \text{s}$. A potência média da humanidade é:

$$P_{\text{ot}} = \frac{6{,}003 \times 10^{20}\ \text{J}}{3{,}1536 \times 10^7\ \text{s}} \approx 1{,}90 \times 10^{13}\ \text{W}$$

São uns 19 terawatts. Para ter uma ideia da escala: uma estação espacial inteira gera 75 a 90 quilowatts nos painéis solares, e o mundo usa 19 terawatts o tempo todo, dia e noite.

## A fórmula de Sagan

O tipo I de Kardashev, em $4 \times 10^{12}\ \text{W}$, já ficou para trás: usamos cerca de $4{,}8$ vezes isso. Então a humanidade é tipo I? Também não, pela definição moderna, que pede uns $10^{16}\ \text{W}$. Uma régua com três marcas só não diz o que fica entre elas.

Foi o astrônomo Carl Sagan quem propôs uma saída: uma interpolação, isto é, uma fórmula que dá uma nota decimal a qualquer potência. Se $P_{\text{ot}}$ é a potência em watts, a nota $K$ é:

$$K = \frac{\log P_{\text{ot}} - 6}{10}$$

O $\log$ sem base é o **logaritmo** na base $10$: $\log P_{\text{ot}}$ é o expoente que a potência de dez precisa ter para dar $P_{\text{ot}}$. Para uma potência que já é uma potência de dez, é só ler o expoente: $\log 10^{16} = 16$. Para os outros números, a calculadora faz o resto. Na prática, o logaritmo conta casas decimais, e é por isso que ele é a ferramenta certa para uma escala em que cada degrau multiplica por dez.

Teste a fórmula com $10^{16}\ \text{W}$:

$$K = \frac{16 - 6}{10} = 1$$

Então $K = 1$ é o tipo I de Sagan, com $10^{16}\ \text{W}$. Do mesmo jeito, $10^{26}\ \text{W}$ dá $K = 2$ e $10^{36}\ \text{W}$ dá $K = 3$. A cada $0{,}1$ ponto na nota, a potência multiplica por $10$. O $10$ da fórmula faz cada dez ordens de grandeza valerem um ponto cheio, e o $6$ põe o zero da escala em $10^6\ \text{W}$.

E a humanidade? Como $\log (1{,}90 \times 10^{13}) = 13 + \log 1{,}90 \approx 13{,}28$:

$$K = \frac{13{,}28 - 6}{10} \approx 0{,}73$$

A humanidade tem nota $0{,}73$. Um artigo científico que aplicou a mesma escala à Terra por volta de 2015 chegou a $0{,}72$. As duas notas são próximas, e a diferença de um centésimo cabe nas diferenças de ano e de dados. A tabela mostra onde ficam alguns pontos de referência:

| Referência | Potência | $K$ |
|---|---|---|
| Tipo I de Kardashev (a Terra de 1964) | $4 \times 10^{12}\ \text{W}$ | $0{,}66$ |
| Humanidade em 2025 | $1{,}90 \times 10^{13}\ \text{W}$ | $0{,}73$ |
| Tipo I de Sagan | $10^{16}\ \text{W}$ | $1$ |
| Luz do Sol que atinge a Terra | $1{,}74 \times 10^{17}\ \text{W}$ | $1{,}12$ |
| Luminosidade do Sol | $3{,}83 \times 10^{26}\ \text{W}$ | $2{,}06$ |
| Tipo III de Kardashev (uma galáxia) | $4 \times 10^{37}\ \text{W}$ | $3{,}16$ |

Guarde uma coisa sobre a escala: ela é logarítmica. Subir de $0{,}73$ para $1$ é multiplicar nossa potência por $10^{0{,}27} \approx 525$. Já subir de $1$ para $2$ é multiplicar por dez bilhões. Quem ouve "estamos a $0{,}27$ do tipo I" imagina uma distância pequena. Ela é pequena na nota, mas em potência são 525 vezes o que usamos hoje.

> **Para programadores.** A fórmula cabe em duas linhas de Python, e o logaritmo é `math.log10`:
>
> ```python
> >>> from math import log10
> >>> def kardashev(potencia):
> ...     return (log10(potencia) - 6) / 10
> >>> energia = 600.3e18             # joules consumidos em 2025
> >>> segundos = 365 * 24 * 3600     # 31 536 000 s
> >>> potencia = energia / segundos
> >>> round(potencia / 1e12, 1)      # em terawatts
> 19.0
> >>> round(kardashev(potencia), 2)
> 0.73
> ```

## De onde viria a energia do tipo I

De onde sairiam os 525 vezes mais? Antes de pensar em usinas, olhe para a luz do Sol.

O Sol manda à Terra, na distância em que ela fica, $1361\ \text{W}$ por metro quadrado, valor que a União Astronômica Internacional adotou como nominal em 2015. A Terra intercepta essa luz como se fosse um disco do tamanho dela, de raio $6{,}3781 \times 10^6\ \text{m}$ no equador. A potência total interceptada é a intensidade vezes a área do disco:

$$1361 \times \pi \times (6{,}3781 \times 10^6)^2 \approx 1{,}74 \times 10^{17}\ \text{W}$$

Isso é cerca de 9 mil vezes a potência que a humanidade usa. Ou, dito ao contrário, usamos pouco mais de $0{,}01\%$ da luz que chega ao planeta. E o tipo I de Sagan, com $10^{16}\ \text{W}$, aproveitaria cerca de $6\%$ dela. A ideia de que o tipo I precisa "controlar o planeta inteiro" é bonita, mas não aparece nessa definição. O que ela pede é potência.

Quanto tempo levaria? Se a potência cresce uma fração fixa $r$ por ano, depois de $t$ anos ela vale $P_0 \cdot (1 + r)^t$. Queremos o $t$ em que isso chega a $525$ vezes o valor de hoje, e é aqui que o logaritmo mostra para que serve:

$$t = \frac{\log 525}{\log (1 + r)}$$

Com $\log 525 \approx 2{,}72$, o resultado depende do ritmo:

| Crescimento por ano | Anos até $K = 1$ |
|---|---|
| $1\%$ | cerca de $630$ |
| $1{,}7\%$ (o de 2025) | cerca de $370$ |
| $2\%$ | cerca de $316$ |

Kardashev supôs, segundo um artigo que revisa a escala, um crescimento de $1\%$ ao ano. Em 2025 o consumo cresceu $1{,}7\%$. Mantido esse ritmo, o tipo I viria em torno de três a seis séculos.

Mas isto é uma extrapolação, e não uma previsão. Manter um crescimento exponencial por séculos é uma suposição enorme, e os autores do artigo citado (Haqq-Misra e colegas) lembram que não é evidente que o consumo vá seguir essa trajetória. Eles propõem ler a escala como um **limite de luminosidade**, o máximo de luz de estrela que uma civilização poderia aproveitar, e notam que a eficiência termodinâmica sempre impede que se chegue exatamente nele. A conta serve para dar escala, e é só isso.

## Tipo II: a estrela inteira

O Sol emite $3{,}828 \times 10^{26}\ \text{W}$, valor nominal fixado pela União Astronômica Internacional. A humanidade usa, desse total, uma parte em cerca de 20 trilhões. Em nota, o Sol vale $K \approx 2{,}06$.

Como alguém usaria uma estrela? Em 1960, o físico Freeman Dyson sugeriu procurar no céu estruturas artificiais que cercassem estrelas e aproveitassem a luz delas. A imagem popular é a de uma casca sólida, a "esfera de Dyson", mas a descrição usual é a de um enxame de pequenos objetos em volta da estrela. Um enxame desses absorve a luz visível e a reemite com temperatura mais baixa, em infravermelho. Seria esse o sinal a procurar: estrelas que brilham no infravermelho mais do que deveriam.

Alguém procurou. Uma busca no céu inteiro com dados do satélite IRAS achou, nas palavras do próprio autor, no máximo alguns candidatos pouco convincentes numa região com um milhão de sóis. Não é prova de que ninguém construiu isso, e sim de que não achamos, com aquele método e aquele satélite.

## Tipo III: a galáxia

A Via Láctea tem um disco de cerca de $100\,000$ anos-luz de diâmetro e, segundo a NASA, aproximadamente 100 bilhões de estrelas. Cem bilhões de sóis dão $10^{11} \times 3{,}83 \times 10^{26} \approx 4 \times 10^{37}\ \text{W}$, que é justamente o valor de referência de Kardashev para o tipo III. A nota é $K \approx 3{,}16$.

Para ter uma ideia do tamanho: a Voyager 1, a $17\ \text{km/s}$, levaria algo como 1,8 bilhão de anos para atravessar esse disco (o exercício 3 pede a conta).

## E as estrelas?

Agora a conta que prometemos. Para ir a outra estrela, uma nave precisa de velocidade, e velocidade custa energia. Pelo teorema do trabalho e energia cinética, o trabalho mínimo para levar uma massa $m$ do repouso até a velocidade $v$ é a energia cinética:

$$E_c = \frac{1}{2} m v^2$$

Pegue um objeto grande que já pusemos em órbita, a Estação Espacial Internacional, de $419\,725\ \text{kg}$ segundo a NASA. E uma velocidade ambiciosa, a de $100$ milhões de milhas por hora, que é o teto citado pelo projeto Breakthrough Starshot. Uma milha por hora vale $0{,}44704\ \text{m/s}$, então essa velocidade é de $4{,}47 \times 10^7\ \text{m/s}$, uns $15\%$ da velocidade da luz. A energia é:

$$E_c = \frac{1}{2} \cdot 419\,725 \cdot (4{,}47 \times 10^7)^2 \approx 4{,}2 \times 10^{20}\ \text{J}$$

Isso é cerca de $70\%$ de toda a energia que o mundo consumiu em 2025, só para pôr a estação em movimento, sem contar as perdas nem a frenagem na chegada. A fórmula clássica é uma aproximação, que a relatividade corrige: a energia relativística é $(\gamma - 1)mc^2$, e nessa velocidade o resultado é cerca de $1{,}7\%$ maior.

Agora a mesma energia na régua de Kardashev. Uma civilização com $K = 1$ tem $10^{16}\ \text{W}$, e para ela a mesma conta é:

$$\frac{4{,}2 \times 10^{20}\ \text{J}}{10^{16}\ \text{W}} = 4{,}2 \times 10^{4}\ \text{s} \approx 11{,}6\ \text{horas}$$

Onze horas e meia de energia, contra a quase totalidade de um ano da nossa. Esse é o sentido prático da escala: ela não diz o que a tecnologia conseguirá, mas diz o que ficaria barato se a potência chegasse lá.

E o que dá para fazer hoje? Pensar pequeno. O Breakthrough Starshot propõe mandar sondas da escala de um grama, empurradas por um feixe de laser sobre uma vela, de um conjunto de lasers que poderia chegar ao nível de 100 gigawatts. Para uma sonda de 1 grama a $4{,}47 \times 10^7\ \text{m/s}$, a energia cinética é de uns $10^{12}\ \text{J}$, cerca de 420 milhões de vezes menor que a da estação, que tem essa razão de massa. O projeto fala em gerar e guardar alguns gigawatts-hora por lançamento. Um gigawatt-hora são $3{,}6 \times 10^{12}\ \text{J}$, então a ordem de grandeza é $10^{13}\ \text{J}$, pouco mais de meio segundo de toda a energia que o mundo usa ($1{,}9 \times 10^{13}\ \text{J}$ por segundo).

Isso é uma proposta, não uma máquina pronta. Os próprios autores listam desafios de engenharia sem solução, como focar o feixe na vela, aguentar a poeira interestelar e enviar os dados de volta. Mesmo assim, o contraste mostra o caminho: enquanto a massa for de toneladas, o preço é da ordem de um ano de energia do planeta. Quando for de gramas, vira projeto.

Há ainda um limite que não depende de dinheiro. Um corpo com massa só se aproxima da velocidade da luz, e nunca a atinge. Mesmo no melhor dos casos, a luz leva $4{,}24$ anos para chegar a Proxima Centauri, e a nossa viagem leva mais.

## Resumo

| Grandeza | Valor |
|---|---|
| Potência | $P_{\text{ot}} = \frac{E}{\Delta t}$, em watts |
| Nota de Sagan | $K = \frac{\log P_{\text{ot}} - 6}{10}$, com $P_{\text{ot}}$ em watts |
| Humanidade em 2025 | $\approx 1{,}9 \times 10^{13}\ \text{W}$, ou $K \approx 0{,}73$ |
| Tipo I, II e III de Sagan | $10^{16}$, $10^{26}$ e $10^{36}\ \text{W}$ |
| Para chegar a $K = 1$ | multiplicar a potência por $\approx 525$ |
| Energia de movimento | $E_c = \frac{1}{2} m v^2$ |

## Exercícios

1. Uma civilização usa $100$ vezes a potência que a humanidade usa hoje. Qual é a nota dela? (Dica: o que acontece com $\log$ quando se multiplica por $100$?)

   ::: resposta
   Multiplicar a potência por $100$ soma $2$ ao logaritmo, então $K$ sobe $\frac{2}{10} = 0{,}2$. De $0{,}73$ vai a $\approx 0{,}93$. Conferindo: $P_{\text{ot}} \approx 1{,}9 \times 10^{15}\ \text{W}$, $\log P_{\text{ot}} \approx 15{,}28$ e $K = \frac{15{,}28 - 6}{10} \approx 0{,}93$.
   :::

2. Se o consumo de energia dobrasse de uma vez, quanto subiria a nota $K$?

   ::: resposta
   O logaritmo sobe $\log 2 \approx 0{,}30$, e $K$ sobe $\frac{0{,}30}{10} \approx 0{,}03$: de $0{,}73$ para $\approx 0{,}76$. Dobrar a potência muda pouco a nota, porque a escala é logarítmica.
   :::

3. A Voyager 1 se move a $17\ \text{km/s}$. Em quantos anos ela atravessaria os $100\,000$ anos-luz da Via Láctea, se mantivesse essa velocidade?

   ::: resposta
   A velocidade é $\frac{17}{299\,792} \approx 5{,}7 \times 10^{-5}$ da velocidade da luz. A luz leva $100\,000$ anos, então a sonda leva $\frac{100\,000}{5{,}7 \times 10^{-5}} \approx 1{,}8 \times 10^9$ anos, ou cerca de 1,8 bilhão de anos.
   :::

4. Qual é a energia cinética de uma sonda de $1\ \text{g}$ a $4{,}47 \times 10^7\ \text{m/s}$? Que fração do consumo de energia do mundo em um ano ($6 \times 10^{20}\ \text{J}$) ela representa?

   ::: resposta
   Com $m = 0{,}001\ \text{kg}$: $E_c = \frac{1}{2} \cdot 0{,}001 \cdot (4{,}47 \times 10^7)^2 \approx 1{,}0 \times 10^{12}\ \text{J}$. A fração é $\frac{10^{12}}{6 \times 10^{20}} \approx 1{,}7 \times 10^{-9}$, menos de dois bilionésimos do consumo anual.
   :::

## Concluindo

Começamos com uma sonda que levou 49 anos para andar um dia-luz. A estrela mais próxima está a $1550$ dias-luz. A régua de Kardashev ajuda a entender por quê: a distância pesa, mas a energia pesa mais. Nossa nota hoje é $0{,}73$, e acelerar uma estação espacial a $15\%$ da velocidade da luz custaria cerca de $70\%$ de tudo o que o mundo gasta em um ano. Para uma civilização de nota $1$, a mesma conta custaria meio dia de energia.

Então, a humanidade chega às estrelas? A conta não responde isso, e a escala também não garante que subiremos nela. O que ela mostra é de que a resposta depende: ou da nota, ou de um jeito de ir com massa pequena. O "talvez nunca" do começo continua de pé como pergunta aberta.

Até a próxima!

## Fontes

- [NASA, Where are Voyager 1 and Voyager 2 now?](https://science.nasa.gov/mission/voyager/where-are-voyager-1-and-voyager-2-now/) e [NASA, Voyager 1](https://science.nasa.gov/mission/voyager/voyager-1/): o marco de um dia-luz em 18/11/2026, a distância de $25{,}902$ bilhões de km, o lançamento em 1977, a entrada no espaço interestelar em 2012 e a velocidade de $17{,}0\ \text{km/s}$.
- [Gindilis e Gurvits, *SETI in Russia, USSR and the post-Soviet space* (arXiv:1905.03225)](https://arxiv.org/pdf/1905.03225): o artigo de Kardashev de 1964 e as três civilizações.
- [Carrigan, *Starry Messages* (arXiv:1001.5455; J. Br. Interplanet. Soc., 2010)](https://arxiv.org/pdf/1001.5455): os tipos I, II e III de Kardashev e seus valores, a interpolação de Sagan, as esferas de Dyson como enxame e a busca por elas no IRAS Com [Gray, *The Extended Kardashev Scale* (Astronomical Journal, 2020)](https://doi.org/10.3847/1538-3881/ab792b): os tipos de $10^{6}$ a $10^{46}\ \text{W}$ e a nota $0{,}72$ da Terra por volta de 2015.
- [IEEJ, análise do Energy Institute Statistical Review](https://eneken.ieej.or.jp/data/13404.pdf): consumo mundial de energia primária em 2025 ($600{,}3$ EJ, $+1{,}7\%$).
- [Haqq-Misra, Vidal e Profitiliotis, *Projections of Earth's Technosphere* (arXiv:2410.23420)](https://arxiv.org/html/2410.23420v1): o crescimento de $1\%$ ao ano suposto por Kardashev e a leitura da escala como limite de luminosidade.
- [IAU 2015, Resolução B3](https://arxiv.org/pdf/1510.07674) e [Resolução B2](https://arxiv.org/pdf/1510.06262): $1361\ \text{W/m}^2$, $3{,}828 \times 10^{26}\ \text{W}$, o raio equatorial nominal da Terra e a definição do parsec.
- [NIST, Guide for the Use of the SI, Apêndice B.8](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8): o ano-luz, a milha por hora e o ano de 365 dias.
- [Kervella, Thévenin e Lovis (arXiv:1611.03495)](https://arxiv.org/pdf/1611.03495) e [ESO, eso1629](https://www.eso.org/public/news/eso1629/): a distância de Proxima Centauri e o fato de ser a estrela mais próxima.
- [NASA, Imagine the Universe: Milky Way](https://imagine.gsfc.nasa.gov/science/objects/milkyway1.html) e [NASA, International Space Station facts and figures](https://www.nasa.gov/international-space-station/space-station-facts-and-figures/): as 100 bilhões de estrelas e o diâmetro de $100\,000$ anos-luz da Via Láctea; a massa e a geração de energia da Estação Espacial.
- [Breakthrough Starshot](https://breakthroughinitiatives.org/concept/3) e [OpenStax, University Physics Vol. 3, Relativistic Energy](https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/University_Physics_III_-_Optics_and_Modern_Physics_(OpenStax)/05:__Relativity/5.10:_Relativistic_Energy): nanossondas de gramas, laser de 100 GW e alguns GWh por lançamento; a energia cinética relativística e o limite da velocidade da luz.
