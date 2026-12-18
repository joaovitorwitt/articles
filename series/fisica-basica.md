# Série: Física Básica

Física para o mesmo público da matemática básica, sempre a partir do que a trilha já apresentou. Os artigos se intercalam com `matematica-basica` e `computacao` numa trilha linear (ver `series/matematica-basica.md`).

O revisor usa este arquivo para apontar conceito usado antes de ser apresentado e notação ou termo que mudou entre artigos. Atualize a seção do artigo quando ele for para `pronto`. O status de cada artigo fica só no frontmatter dele.

## Artigos planejados

| Ordem | Artigo | Pasta |
|-------|--------|-------|
| 1 | Quantos grãos de areia cabem no universo? Notação científica e o SI ([#4](https://github.com/joaovitorwitt/articles/issues/4)) | `_2026/notacao_cientifica_si` |
| 2 | Qual cai primeiro, o martelo ou a pena? Cinemática em uma dimensão ([#7](https://github.com/joaovitorwitt/articles/issues/7)) | `_2026/cinematica` |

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
