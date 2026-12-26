# Série: Física Básica

Física para o mesmo público da matemática básica, sempre a partir do que a trilha já apresentou. Os artigos se intercalam com `matematica-basica` e `computacao` numa trilha linear (ver `series/matematica-basica.md`).

O revisor usa este arquivo para apontar conceito usado antes de ser apresentado e notação ou termo que mudou entre artigos. Atualize a seção do artigo quando ele for para `pronto`. O status de cada artigo fica só no frontmatter dele.

## Artigos planejados

| Ordem | Artigo | Pasta |
|-------|--------|-------|
| 1 | Quantos grãos de areia cabem no universo? Notação científica e o SI ([#4](https://github.com/joaovitorwitt/articles/issues/4)) | `_2026/notacao_cientifica_si` |
| 2 | Qual cai primeiro, o martelo ou a pena? Cinemática em uma dimensão ([#7](https://github.com/joaovitorwitt/articles/issues/7)) | `_2026/cinematica` |
| 3 | Por que o martelo e a pena caem juntos? As leis de Newton ([#26](https://github.com/joaovitorwitt/articles/issues/26)) | `_2026/leis_newton` |
| 4 | Por que dobrar a velocidade quadruplica a freada? Trabalho e energia ([#45](https://github.com/joaovitorwitt/articles/issues/45)) | `_2026/trabalho_energia` |
| 5 | Com que ângulo chutar para a bola ir mais longe? Vetores e lançamento oblíquo ([#63](https://github.com/joaovitorwitt/articles/issues/63)) | `_2026/vetores_lancamento` |
| 6 | Dois carros de frente ou um carro no muro: qual batida é pior? Quantidade de movimento e colisões ([#88](https://github.com/joaovitorwitt/articles/issues/88)) | `_2026/quantidade_movimento` |
| 7 | Por que a lâmpada acende na hora se os elétrons quase não andam? Carga, corrente, tensão e a lei de Ohm ([#91](https://github.com/joaovitorwitt/articles/issues/91)) | `_2026/eletricidade` |
| 8 | A Lua está caindo? Movimento circular e gravitação universal ([#95](https://github.com/joaovitorwitt/articles/issues/95)) | `_2026/gravitacao` |
| 9 | Qual é a nota da humanidade na escala de Kardashev? A conta da energia até as estrelas ([#82](https://github.com/joaovitorwitt/articles/issues/82), avulso) | `_2026/kardashev` |
| 10 | Como se define um quilograma? Do cilindro de Paris à balança de Kibble ([#83](https://github.com/joaovitorwitt/articles/issues/83), avulso) | `_2026/quilograma` |

## O que cada artigo apresentou

### 1. Quantos grãos de areia cabem no universo? Notação científica e o SI (`_2026/notacao_cientifica_si`)

- **Conceitos:** notação científica ($a \times 10^n$ com $1 \leq |a| < 10$), coeficiente e expoente; multiplicar e dividir em notação científica, e somar só com expoentes iguais; ordem de grandeza pela regra do $\sqrt{10} \approx 3{,}16$; estimativas de Fermi; algarismos significativos (os certos mais o primeiro duvidoso; o resultado de um produto acompanha o fator menos preciso); grandeza como produto de número por unidade; Sistema Internacional de Unidades: as 7 unidades de base, as 7 constantes definidoras de valor exato (redefinição de 2019) e unidades derivadas; os 24 prefixos do SI, de quecto a quetta; regras de escrita de unidades; $\text{km}^2 = (\text{km})^2$; conversão de unidades como multiplicação por frações que valem $1$; ano-luz e unidade astronômica (só como exemplos).
- **Notação:** $a \times 10^n$; `e` das calculadoras e do Python (`6.02e23`); símbolos das unidades de base ($\text{s}$, $\text{m}$, $\text{kg}$, $\text{A}$, $\text{K}$, $\text{mol}$, $\text{cd}$) e dos prefixos; $\text{m/s}$, $\text{km/h}$; prefixos binários kibi, mebi, gibi (quadro para programadores).
- **Termos:** notação científica, coeficiente, ordem de grandeza, estimativa de Fermi, algarismo significativo, unidade de base, unidade derivada, constante definidora, prefixo, unidade astronômica, ano-luz.
- **Valores que o artigo fixou:** $c = 299\,792\,458\ \text{m/s}$ (exato), $1\ \text{ua} = 149\,597\,870\,700\ \text{m}$, $1\ \text{h} = 3600\ \text{s}$, $1\ \text{d} = 86\,400\ \text{s}$; a tabela das 7 constantes definidoras.
- **Só citado, sem explicar:** hertz, joule, coulomb, lúmen e watt (aparecem na tabela das constantes, com aviso de que vêm nos próximos artigos).
- **Gancho deixado para depois:** o ponto flutuante (#5) é notação científica em base 2, e $0{,}1 + 0{,}2$ pode não dar $0{,}3$; a teoria de erros e a análise dimensional ficaram para artigos próprios.

### 2. Qual cai primeiro, o martelo ou a pena? Cinemática em uma dimensão (`_2026/cinematica`)

- **Conceitos:** cinemática; referencial (origem e sentido positivo numa reta); posição; deslocamento ($\Delta$ como final menos inicial) e distância percorrida; velocidade média e rapidez média; velocidade instantânea (intervalo cada vez menor, sem limite formal); plano cartesiano com o par $(t, x)$; gráfico posição × tempo; movimento uniforme, $x = x_0 + vt$; inclinação de uma reta e reta tangente (só a ideia); aceleração média e instantânea, em $\text{m/s}^2$; sinal da aceleração (mesmo sinal de $v$, ganha rapidez; oposto, perde); movimento uniformemente variado; área sob o gráfico velocidade × tempo como deslocamento; queda livre com $a = -g$ e eixo $y$ para cima.
- **Resultados deduzidos:** $v = v_0 + at$; $\Delta x = \frac{v_0 + v}{2} \cdot t$ (teorema de Merton, pela compensação dos triângulos); $x = x_0 + v_0 t + \frac{1}{2}at^2$; $v^2 = v_0^2 + 2a\,\Delta x$ (equação de Torricelli), com $(v + v_0)(v - v_0) = v^2 - v_0^2$ pela distributividade; a partir do repouso, distâncias em tempos iguais como os ímpares $1, 3, 5, 7$; dobrar a velocidade quadruplica a distância de frenagem.
- **História:** Aristóteles (o mais pesado cai mais rápido); Galileu e os *Discorsi* (1638): as pedras amarradas, a queda igual no vácuo, o plano inclinado com a água pesada, os números ímpares; Oresme (século XIV) e os gráficos; o Merton College; a bomba de vácuo de Guericke (por volta de 1650), depois da morte de Galileu (1642); o martelo e a pena da Apollo 15 (2 ago. 1971); o recorde de Bolt (9,58 s, 2009).
- **Notação:** $x$ (não $s$, com aviso), $y$ na vertical; $\Delta x$, $\Delta t$, $\Delta v$; $v_m$ e $a_m$ para médias, $v$ e $a$ para instantâneas; $x_0$ e $v_0$ em $t = 0$; justaposição $vt$ avisada; $\Rightarrow$ como "então".
- **Termos:** referencial, posição, deslocamento, distância percorrida, velocidade média, rapidez, rapidez média, velocidade instantânea, inclinação, reta tangente, movimento uniforme, aceleração média e instantânea, movimento uniformemente variado, teorema de Merton, equação de Torricelli, queda livre, aceleração da gravidade.
- **Valores que o artigo fixou:** $g \approx 9{,}8\ \text{m/s}^2$ (padrão convencional $9{,}806\,65\ \text{m/s}^2$; vestibulares usam $10$); $g_{\text{Lua}} \approx 1{,}62\ \text{m/s}^2$.
- **Python:** simulação da queda em passos `dt` (método de Euler, sem o nome), comparada com a fórmula.
- **Fora do escopo, deixado para depois:** limite e derivada, vetores e movimento em duas dimensões, resistência do ar, a causa da aceleração (gancho para as leis de Newton).

### 3. Por que o martelo e a pena caem juntos? As leis de Newton (`_2026/leis_newton`)

- **Conceitos:** dinâmica; força como empurrão ou puxão, com sentido dado pelo sinal numa reta; força resultante $\sum F$; primeira lei (inércia); referencial inercial (o chão serve, com a ressalva de que a Terra gira); segunda lei $\sum F = m \cdot a$; massa como quantidade de matéria e medida da inércia; newton; peso $P = mg$, diferente de massa; a balança mede força; terceira lei, com o par em corpos diferentes; força normal (perpendicular à superfície), tração, atrito (só como força contra o deslizamento, sem coeficiente); força interna não acelera o corpo inteiro; diagrama de corpo livre e um roteiro de 5 passos.
- **Resultados deduzidos:** a primeira lei como caso $\sum F = 0$ da segunda (pelo produto nulo); $a = \frac{mg}{m} = g$ para qualquer massa, sem ar; peso e normal não são par de ação e reação, e só são iguais quando a segunda lei manda; balança no elevador, $N = P + m \cdot a$ (e zero em queda livre); a frenagem do carro da cinemática feita pelo atrito do chão.
- **História:** Aristóteles (movimento natural e forçado, todo movimento com um motor); Galileu nos *Discorsi* (1638): a bola que sobe até a mesma altura e o movimento perpétuo no plano horizontal; Newton (1643–1727), as primeiras versões das leis em 1666, Halley e os *Principia* (1687, em latim), na tradução de Andrew Motte; exemplos de Newton (projéteis, dedo e pedra, cavalo e pedra).
- **Notação:** $\sum F$ sem limites; $P$, $N$, $T$, $f$; $P_{\text{martelo}}$; $1\ \text{N} = 1\ \text{kg} \cdot \text{m/s}^2$; $g_{\text{Lua}}$.
- **Termos:** dinâmica, força, força resultante, inércia, referencial inercial, massa, peso, newton, ação e reação, força normal, tração, atrito, força interna, diagrama de corpo livre.
- **Valores que o artigo fixou:** martelo $1{,}32\ \text{kg}$ e pena $0{,}03\ \text{kg}$ (valor do relatório da NASA, que ela mesma acha alto demais).
- **Fora do escopo, deixado para depois:** forças em duas dimensões e vetores, plano inclinado, coeficiente de atrito, corpos ligados, gravitação universal, quantidade de movimento; trabalho e energia anunciados como o próximo passo da física.

### 4. Por que dobrar a velocidade quadruplica a freada? Trabalho e energia (`_2026/trabalho_energia`)

- **Conceitos:** quantidade de movimento (só a ideia de Descartes, $mv$) e *vis viva*; trabalho de uma força constante na direção do movimento, com sinal; trabalho da resultante; força perpendicular não trabalha; energia cinética; energia potencial gravitacional perto do chão, com o zero da altura escolhido; energia mecânica e sua conservação; atrito como energia mecânica que vira energia térmica; conservação da energia (contando a térmica); potência; rendimento.
- **Resultados deduzidos:** $W_{\text{resultante}} = \Delta E_c$ (de Torricelli e da segunda lei); $W_{\text{peso}} = -\Delta E_p$; $E_m$ constante na queda sem ar; $v = \sqrt{2gh}$; distância de frenagem $d = \frac{mv_0^2}{2f}$.
- **Aceito sem prova:** em rampas sem atrito, o trabalho do peso só depende do desnível.
- **História:** Descartes e a quantidade de movimento; Leibniz (1686) e o argumento dos dois tijolos; du Châtelet (1740) e Mairan; Coriolis (1829), a palavra "trabalho" e o $\frac{1}{2}$; Joule (1850), a roda de pás e as 772 libras descendo um pé.
- **Notação:** $W$, $E_c$, $E_p$, $E_m$, $h$, $P_{\text{ot}}$; $\text{J}$ e $\text{W}$.
- **Termos:** trabalho, joule, energia cinética, energia potencial gravitacional, energia mecânica, energia térmica, potência, watt, rendimento, teorema do trabalho e energia cinética.
- **Python:** a energia por quilograma como teste da simulação da queda (cresce com o erro do método, na proporção de `dt`).
- **Fora do escopo, deixado para depois:** força em ângulo, força variável, energia potencial elástica, quantidade de movimento, gravitação, termodinâmica.

### 5. Com que ângulo chutar para a bola ir mais longe? Vetores e lançamento oblíquo (`_2026/vetores_lancamento`)

- **Conceitos:** grandeza escalar e vetorial; módulo, direção e sentido; soma de vetores (ponta com cauda e por componentes); multiplicação por número; componentes e decomposição; segunda lei em forma vetorial, válida em cada eixo; independência dos movimentos; composição de velocidades (barco no rio); lançamento horizontal e oblíquo; a trajetória como parábola; tempo de voo, altura máxima e alcance.
- **Resultados provados:** $y = (\text{tg}\,\theta)x - \frac{g}{2v_0^2\cos^2\theta}x^2$; $T$, $H$ e $R$; $2sc = 1 - (s - c)^2$, logo o alcance máximo em $45°$; ângulos complementares têm o mesmo alcance.
- **Aceito sem prova:** forças se somam como vetores (fato experimental).
- **História:** a pergunta do artilheiro a Tartaglia (Verona, 1532) e a *Nova Scientia* (1537); o triângulo de forças de Stevin (1586); a parábola de Galileu e os *Discorsi* (1638), com o "sexto ponto do quadrante".
- **Notação:** $\vec{v}$ e o módulo $v$; $v_x$, $v_y$; $\sum \vec{F}$; $T$ tempo de voo, $H$ altura máxima, $R$ alcance, $R_{\text{máx}}$; $s$ e $c$ como abreviação local de seno e cosseno.
- **Termos:** escalar, vetor, módulo, direção, sentido, componentes, lançamento oblíquo, tempo de voo, altura máxima, alcance, triângulo de forças.
- **Python:** simulação do lançamento em passos `dt`.
- **Fora do escopo, deixado para depois:** resistência do ar, produto escalar e vetorial, três dimensões, arco duplo; plano inclinado, batidas e órbitas; limite e derivada (o próximo da trilha).

### 6. Dois carros de frente ou um carro no muro: qual batida é pior? Quantidade de movimento e colisões (`_2026/quantidade_movimento`)

- **Conceitos:** quantidade de movimento $\vec{p} = m\vec{v}$ (vetor, com sinal numa reta); segunda lei na forma $\sum F = \frac{\Delta p}{\Delta t}$ (vale com massa variável; força média); impulso $J = F \cdot \Delta t = \Delta p$; airbag e joelho dobrado (mesmo $\Delta p$, mais $\Delta t$); conservação num sistema fechado; colisão elástica, inelástica e perfeitamente inelástica; colisão em uma dimensão; recuo (canhão) e foguete como sistema que começa parado; duas dimensões, conservando em cada componente.
- **Resultados provados:** $\Delta p_1 = -\Delta p_2$ pela terceira lei, logo $p_1 + p_2$ constante; $v = \frac{m_1 v_1 + m_2 v_2}{m_1 + m_2}$ quando grudam; na elástica, a rapidez de afastamento é igual à de aproximação, e com o alvo parado $u_1 = \frac{m_1 - m_2}{m_1 + m_2} v_1$ e $u_2 = \frac{2 m_1}{m_1 + m_2} v_1$; dois carros iguais de frente equivalem, para cada um, a bater num muro.
- **História:** Descartes (sem o sinal, já citado em `trabalho_energia`); a pergunta da Royal Society sobre o choque; Huygens (memória de 1668, erros nas regras de Descartes), Wallis e Wren; a Definição II, a segunda lei original e o Corolário III de Newton.
- **Notação:** $\vec{p}$, $p$ com sinal numa reta; $J$; $u_1$ e $u_2$ para as velocidades depois da colisão; $\Delta p$.
- **Termos:** quantidade de movimento (momento linear, só citado), impulso, sistema fechado, conservação, colisão elástica, inelástica, perfeitamente inelástica, recuo.
- **Python:** a função `elastica` conferida pela conservação de $p$ e da energia.
- **Fora do escopo, deixado para depois:** centro de massa, momento angular, colisões em 3D, a equação do foguete.

### 7. Por que a lâmpada acende na hora se os elétrons quase não andam? Carga, corrente, tensão e a lei de Ohm (`_2026/eletricidade`)

- **Conceitos:** carga elétrica (dois tipos, atração e repulsão), coulomb, carga elementar $e$, conservação da carga; força entre cargas só como proporcionalidade (produto das cargas, inverso do quadrado da distância); corrente $I = \frac{\Delta Q}{\Delta t}$ e ampere; corrente convencional; velocidade de deriva contra velocidade do sinal, $I = n q A v_d$; tensão como energia potencial por carga, volt; resistência, lei de Ohm $V = R \cdot I$ (empírica), ohm, materiais ôhmicos e não ôhmicos, o resistor como reta no gráfico $V \times I$; potência elétrica e efeito Joule; fusível; quilowatt-hora; resistores em série e em paralelo, resistência equivalente.
- **Resultados deduzidos:** $I = n q A v_d$ (contando as cargas num cilindro de fio); $P_{\text{ot}} = V \cdot I = R \cdot I^2 = \frac{V^2}{R}$; em série $I$ igual, tensões somam, $R = R_1 + R_2$; em paralelo $V$ igual, correntes somam, $\frac{1}{R} = \frac{1}{R_1} + \frac{1}{R_2}$.
- **Exemplos:** fio de cobre de 2,053 mm com 20 A (deriva de cerca de $0{,}45\ \text{mm/s}$, 37 minutos por metro); bateria de celular de 4000 mAh e 3,7 V ($14\,400\ \text{C}$, $53\,280\ \text{J}$); chuveiro de 5500 W em 220 V ($25\ \text{A}$, $8{,}8\ \Omega$, $1{,}375\ \text{kW} \cdot \text{h}$ em 15 min); fusível.
- **História:** Galvani e a "eletricidade animal"; Volta, a pilha de discos e a carta de 20/03/1800 a Joseph Banks; Nicholson e Carlisle (eletrólise); Ohm, Fourier e o livro de 1827; Joule e a lei de 1840.
- **Notação:** $Q$ e $q$ para carga, $e$ para a carga elementar, $I$, $V$, $R$, $\Omega$, $n$ e $v_d$; $\Delta E_p$ para a energia potencial elétrica; $P_{\text{ot}}$ para a potência; $\text{C}$, $\text{A}$, $\text{V}$, $\Omega$.
- **Termos:** carga elétrica, coulomb, carga elementar, conservação da carga, corrente elétrica, ampere, corrente convencional, velocidade de deriva, tensão elétrica, volt, resistência, ohm, lei de Ohm, ôhmico, efeito Joule, fusível, quilowatt-hora, em série, em paralelo, nó, resistência equivalente.
- **Python:** deriva dos elétrons num fio e a função `paralelo`.
- **Fora do escopo, deixado para depois:** campo elétrico e magnético, indução, corrente alternada, capacitores e indutores, a definição do ampere pela carga elementar e a balança de Kibble (artigo do quilograma).

### 8. A Lua está caindo? Movimento circular e gravitação universal (`_2026/gravitacao`)

- **Conceitos:** movimento circular uniforme; período, frequência (e hertz) e velocidade angular $\omega = \frac{2\pi}{T}$ em rad/s; $v = \omega r$; aceleração centrípeta $a_c = \frac{v^2}{r} = \omega^2 r$, deduzida com vetores (triângulo isósceles das velocidades); força centrípeta como nome da resultante (atrito, tração, gravidade), não uma força nova; a Lua como corpo em movimento circular; a lei da gravitação universal $F = G\frac{m_1 m_2}{r^2}$, com forças de ação e reação; a constante $G$ e a medida de Cavendish; $g = \frac{GM}{R^2}$ e a massa da Terra; satélite em órbita circular, $v = \sqrt{\frac{GM}{r}}$ e $T = 2\pi\sqrt{\frac{r^3}{GM}}$; satélite como corpo em queda livre (o canhão de Newton) e a ausência de peso na estação; as três leis de Kepler, só enunciadas.
- **Resultados deduzidos:** $a_c = \frac{v^2}{r}$ (e a direção para o centro); o teste da Lua ($\frac{g}{a_{\text{Lua}}} \approx 60^2$, logo força com o inverso do quadrado); $g = \frac{GM}{R^2}$ independe da massa do corpo; $M = \frac{gR^2}{G}$; velocidade e período da órbita circular; a terceira lei de Kepler para o círculo, $T^2 = \frac{4\pi^2}{GM} r^3$; o inverso do quadrado a partir da terceira lei de Kepler.
- **Aceito sem prova:** a proporcionalidade com as duas massas (argumento de simetria); que a lei vale para corpos esféricos com $r$ entre os centros; as duas primeiras leis de Kepler (só enunciadas).
- **História:** a maçã de Newton (relatos de Conduitt e Stukeley, 1665/1666; sem maçã na cabeça); a ideia de 1666 e os *Principia* (1687); o corpo lançado do alto da montanha, do *System of the World*; Cavendish (1798); Kepler (1609 e 1619).
- **Notação:** $T$ (período) e $f$ (frequência), com aviso de que repetem letras da tração, do atrito e do tempo de voo; $\omega$; $a_c$; $F$ e $G$; $M$ e $R$ para massa e raio de um astro; $GM_T$.
- **Termos:** movimento circular uniforme, período, frequência, hertz, velocidade angular, aceleração centrípeta, força centrípeta, lei da gravitação universal, constante gravitacional, órbita, satélite, geoestacionário (exercício), leis de Kepler.
- **Valores que o artigo fixou:** $G = 6{,}674\,30 \times 10^{-11}\ \text{N} \cdot \text{m}^2/\text{kg}^2$ (CODATA 2022); $GM_T = 3{,}986 \times 10^{14}\ \text{m}^3/\text{s}^2$; raio médio da Terra $6371\ \text{km}$; Lua a $384\,400\ \text{km}$ com período de $27{,}3217$ dias; Estação Espacial a $400\ \text{km}$ (faixa de $370$ a $460\ \text{km}$ da NASA), $7{,}67\ \text{km/s}$ e $92{,}4$ minutos.
- **Python:** a função `orbita(r)`, com a Estação Espacial e a Lua.
- **Fora do escopo, deixado para depois:** órbitas elípticas, energia orbital e velocidade de escape, a energia potencial gravitacional a grandes distâncias, relatividade geral, três corpos.

### 9. Qual é a nota da humanidade na escala de Kardashev? A conta da energia até as estrelas (`_2026/kardashev`)

- **Conceitos:** a escala de Kardashev (1964) e seus três tipos; potência como energia por segundo, aplicada ao consumo mundial; a interpolação logarítmica de Sagan $K = \frac{\log P_{\text{ot}} - 6}{10}$ e a nota da humanidade ($0{,}73$ em 2025); escala logarítmica (de $0{,}73$ a $1$ são $\approx 525$ vezes a potência); luz do Sol interceptada pela Terra; crescimento exponencial com taxa fixa e o tempo até $K = 1$ (extrapolação, não previsão); tipos II e III, esferas (enxames) de Dyson; energia cinética para ir às estrelas, a Estação Espacial a $15\%$ da velocidade da luz e a sonda de um grama do Breakthrough Starshot; correção relativística só citada.
- **Resultados deduzidos:** $P_{\text{ot}} \approx 1{,}9 \times 10^{13}\ \text{W}$ a partir de $600{,}3$ EJ; $1361 \cdot \pi R^2 \approx 1{,}74 \times 10^{17}\ \text{W}$; $t = \frac{\log 525}{\log(1 + r)}$; $E_c \approx 4{,}2 \times 10^{20}\ \text{J}$ para a estação (cerca de $70\%$ do consumo mundial de um ano, $11{,}6$ horas de potência $K = 1$).
- **História:** Kardashev (1964); Dyson (1960) e a busca no infravermelho; Sagan; a Voyager 1 e o dia-luz (18/11/2026).
- **Notação:** $K$ para a nota; $P_{\text{ot}}$ para a potência; $\log$ na base $10$ (primeira aparição na trilha de física, avisado no texto).
- **Termos:** escala de Kardashev, tipo I, II e III, nota $K$, logaritmo (só como expoente da potência de dez), dia-luz, energia primária, esfera de Dyson, limite de luminosidade.
- **Valores que o artigo fixou:** $600{,}3$ EJ em 2025 (Energy Institute, via IEEJ); $1361\ \text{W/m}^2$, $3{,}828 \times 10^{26}\ \text{W}$ e $6{,}3781 \times 10^6\ \text{m}$ (IAU 2015); $17{,}0\ \text{km/s}$ da Voyager 1; Proxima Centauri a $1{,}3008\ \text{pc}$ ($\approx 4{,}24$ anos-luz); massa da ISS $419\,725\ \text{kg}$.
- **Python:** a função `kardashev(potencia)`.
- **Fora do escopo, deixado para depois:** exponencial e logaritmo em geral, relatividade, propulsão de foguetes, a equação de Drake e o paradoxo de Fermi.

### 10. Como se define um quilograma? Do cilindro de Paris à balança de Kibble (`_2026/quilograma`)

- **Conceitos:** por que um padrão feito de objeto falha (o protótipo é exato por definição; as cópias divergiram, mediana de cerca de $25\ \mu\text{g}$ nas verificações até 1989-1991; a incerteza cresce de $1\ \text{kg}$ para $1\ \text{mg}$); metro e segundo, do meridiano e do dia solar até a luz e o césio; $E = h\nu$ e $E = mc^2$ ligando massa a $h$; a unidade de $h$ ($\text{J s} = \text{kg m}^2/\text{s}$) como o jeito de definir o quilograma com $c$ e $\Delta\nu_{\text{Cs}}$ já fixados; $1\ \text{kg} \approx 1{,}4755214 \times 10^{40}\ h\,\Delta\nu_{\text{Cs}}/c^2$; a balança de Kibble (modo força $BLI = mg$, modo velocidade $V = BLv$, $IV = mgv$); onde entra $h$ (efeito Josephson e Hall quântico, modelo de brinquedo $mgv = \frac{f_1 f_2}{4}h$, e $mgv = Ch$ na balança real); por que a redefinição de 2019 não mudou o valor do quilograma.
- **História:** meridiano (1791), padrões de platina (1799), protótipo de 1889, deriva medida em 1946 e 1989-1991, Kibble (1975), proposta de Mohr e Taylor (1999), votação de 2018 e vigência em 20 de maio de 2019.
- **Notação:** $\nu$ e $f$ para frequência (com aviso de que $f$ era atrito); $B$, $L$, $I$, $V$; $K_{\text{J}}$ e $R_{\text{K}}$; $V_1$, $V_2$, $f_1$, $f_2$ no modelo de brinquedo; $P_{\text{ot}} = I \cdot V$.
- **Termos:** quilograma, protótipo internacional (Le Grand K), CGPM, BIPM, constante de Planck, balança de Kibble (balança de watt), modo força, modo velocidade, bobina, campo magnético, efeito Josephson, efeito Hall quântico, realização de uma unidade, esfera de silício (só citada), gravímetro absoluto.
- **Valores que o artigo fixou:** $h = 6{,}626\,070\,15 \times 10^{-34}\ \text{J s}$ (exato); $\Delta\nu_{\text{Cs}} = 9\,192\,631\,770\ \text{Hz}$; $c = 299\,792\,458\ \text{m/s}$; incerteza relativa de $1 \times 10^{-8}$ na escolha de $h$.
- **Ficou para o artigo de eletricidade:** carga, corrente, tensão e potência elétrica a fundo; aqui só o mínimo, sem requisito.
