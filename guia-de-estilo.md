# Guia de estilo

Convenções de escrita e notação dos artigos. Cresce a cada revisão: quando uma decisão nova é tomada, ela entra aqui com a revisão de origem.

## Voz do autor

Tirada dos artigos antigos do site (cinemática, medição de unidades, leis de Newton, Kardashev) e do artigo de axiomas, que é a referência em português. O objetivo é que o leitor não perceba que o texto foi escrito por uma IA.

**Marcas da voz**

- **Abertura com gancho concreto:** um objeto ou situação do dia a dia (o relógio e o 60 dos sumérios) que leva à pergunta do artigo. Uma epígrafe curta, com autor, é opcional.
- **Conversa com o leitor:** "você", perguntas retóricas curtas ("E o que isso quer dizer?"), convites ("Então pegue papel e caneta, e vamos lá.").
- **História antes da teoria:** quem teve a ideia, quando e por quê. Datas incertas são aproximadas (ver Rigor).
- **Parágrafos curtos,** de 1 a 4 frases. Frases diretas, na ordem direta.
- **Humor leve e raro,** de preferência entre parênteses ("pelo menos não viva").
- **Termo novo em negrito** na primeira vez, já com a explicação.
- **Ganchos internos e fechamento que retoma a abertura** ("Guarde isso, porque vamos provar essa regra mais adiante.").
- **Quadros "Para programadores":** citação em bloco com título em negrito, para o que interessa ao leitor programador e o resto do público pode pular. *(Origem: notacao_cientifica_si, v4)*
- **Estrutura fixa no fim:** Resumo (tabela, quando couber), Exercícios com a resposta de cada um num bloco `::: resposta` (ver [Exercícios](#exercícios)), Concluindo, "Até a próxima!" e a seção `## Fontes` (ver [Fontes](#fontes)).
- **Tamanho:** de 2.000 a 3.500 palavras de **prosa**, contadas sem o frontmatter, as fórmulas em bloco, o código, as tabelas e as seções Exercícios e Fontes. Passar disso é aviso, não erro. O artigo de axiomas (cerca de 5.800 palavras) é a exceção. *(Origem: issue #18)*

**Vícios de IA a evitar**

- Travessão (—) como pausa dramática. Use vírgula, dois-pontos, parênteses ou um ponto final.
- Fórmulas de efeito: "não é apenas X, é Y", "e é aí que a mágica acontece", "spoiler:".
- Palavras de enchimento: "vale ressaltar", "é importante destacar", "mergulhar", "jornada", "fascinante", "crucial", "em suma", "no fim das contas".
- Trincas de adjetivos e listas de três só pelo ritmo.
- Subtítulo em forma de pergunta em todas as seções. Use pergunta só quando a seção de fato responde a ela.
- Listas com marcador onde caberia um parágrafo.
- Conclusão que só repete o texto. O "Concluindo" fecha o raciocínio e aponta o próximo passo.

## Exercícios

Cada exercício traz a resposta logo abaixo, num bloco `::: resposta` recuado com três espaços, para ficar dentro do item da lista. No site, ela fica escondida atrás de um botão "Ver resposta". *(Origem: issue #33)*

```markdown
1. Escreva $(101101)_2$ em decimal.

   ::: resposta
   $32 + 8 + 4 + 1 = 45$.
   :::
```

- A resposta mostra o caminho, não só o resultado, quando o caminho é o que o exercício treina.
- O formato antigo, um parágrafo `**Respostas.** 1: … 2: …` no fim da seção, ainda funciona no site, mas não se usa em artigo novo. Os artigos publicados mudam na correção da #20.

## Fontes

Todo artigo termina com a seção `## Fontes`, depois do "Até a próxima!". *(Origem: issue #18)*

- Lista curta, de 4 a 10 itens, um por linha: `- [Nome da fonte](link): o que ela sustenta no texto.`
- Entram as fontes que sustentam os fatos, datas, números e definições do artigo, de preferência as oficiais (ver `CLAUDE.md`).
- A Wikipedia não entra como fonte única de um fato: pode ajudar a achar a fonte, mas o fato precisa de outra que o confirme.
- A lista completa do que foi consultado fica na revisão v1; a seção do artigo traz só o que o leitor precisa para conferir.
- **Livros-texto** entram na mesma lista, depois das fontes com link, até 2 por artigo (fora do limite de 10). Formato, sem link porque o livro não abre: `- Autor, *Título*, volume, editora, capítulo (nome do capítulo): o que o capítulo trata.` Os livros de referência do autor: Nussenzveig, *Curso de Física Básica* (Blucher); Iezzi e outros, *Fundamentos de Matemática Elementar* (Atual); Stewart, *Cálculo* (Cengage).
- O capítulo sai do sumário publicado da editora ou de biblioteca, nunca de memória. A descrição diz o que o capítulo trata, não que ele sustenta um fato do texto: o Claude não lê o livro, e fato só vai para o artigo com fonte que ele abriu. Para um livro sustentar um fato, o autor manda a foto da página.
- Artigo sem livro que cubra o assunto (computação, divisibilidade) fica só com as fontes com link.

## Links entre artigos

*(Origem: issue #18)*

- Citar outro artigo da trilha já publicado é pôr o link `/articles/<slug>` na **primeira** menção; as seguintes ficam sem link.
- O artigo que ainda não foi publicado é citado sem link, só pelo assunto.
- "No próximo artigo" vem com o nome do assunto ("no próximo artigo, sobre as leis de Newton"), nunca só "no próximo".

## Capa

Padrão visual dos artigos do site: fundo preto puro (`#000`), traços brancos finos (cerca de 4 px numa largura de 1920), fonte serifada (Cambria Math nas fórmulas), muito espaço vazio e nenhum título escrito. O PNG tem 1920x1080 e é gerado a partir de um SVG; os dois ficam em `imagens/capa.svg` e `imagens/capa.png`. Uma única ideia do artigo, desenhada de forma mínima (no de axiomas: os conjuntos aninhados e $2 + 3 = 3 + 2$). O card da lista do site corta a capa nas laterais e mostra só a faixa central, de cerca de 4:3 (da coluna 252 à 1668 de 1920). Tudo o que importa fica entre as colunas 300 e 1620, e texto e rótulos têm fonte grande (a legenda de uma função, por exemplo, a 100 px). Gráfico leva os eixos $x$ e $y$ rotulados. *(Origem: axiomas e funções, capas)*

## Figuras

No celular a figura fica com cerca de 360 px de largura, e nenhuma letra pode passar de pequena demais para ler. *(Origem: issue #21)*

- Menor `font-size` × 360 ÷ largura do `viewBox` é pelo menos 11. Vale para índices e expoentes também. O `checagens.py` recusa o SVG que passa disso; a capa fica de fora.
- Na prática: `viewBox` de até 480 de largura e `font-size` a partir de 15.
- O que não cabe na largura vai para baixo: régua em pé, desenhos empilhados, sequência longa quebrada em linhas.
- Aumentar a letra não basta. Antes do commit, olhar a figura renderizada a 360 px e a 900 px, sem texto sobre texto nem linha cortando rótulo.

## Termos

- **Oposto** para o aditivo ($-a$) e **inverso** para o multiplicativo ($\frac{1}{a}$ ou $a^{-1}$). Nunca misturar. *(Origem: axiomas, v1 #17)*
- Em $a^n$, **base** e **expoente** são os dois números e **potência** é o resultado. Na raiz $\sqrt[n]{a}$, **índice** e **radicando**. *(Origem: potencias_raizes, v4)*
- Em notação científica, $a$ é o **coeficiente**, e não "mantissa", que fica para o ponto flutuante. *(Origem: notacao_cientifica_si, v4)*
- Ponto flutuante: **mantissa** (não "significando"), **expoente**, **double** ou **precisão dupla**, e **épsilon da máquina** como a distância de $1$ ao próximo double ($\varepsilon = 2^{-52}$), avisando que alguns autores chamam de épsilon a metade disso. *(Origem: ponto_flutuante, v1)*
- Lógica: **implicação** para $p \to q$, com **hipótese** e **conclusão**; **recíproca** ($q \to p$) e **contrapositiva** ($\neg q \to \neg p$); **bicondicional** para $p \leftrightarrow q$; **contradição** para a proposição falsa em todas as linhas. *(Origem: logica, v1)*
- **Rapidez** é o módulo da velocidade, e **rapidez média** é a distância percorrida sobre o tempo. "Velocidade escalar média" não se usa, porque os livros dão a ela os dois sentidos. Ganhar ou perder rapidez se diz assim, e não "acelerar" ou "frear", quando o sinal da aceleração está em jogo. *(Origem: cinematica, v1 #7 e v2 #2)*

## Notação

- Multiplicação com `\cdot` ($a \cdot b$) ou `\times` ($a \times b$), nunca com a letra x. *(Origem: axiomas, v1 #21)*
- Justaposição ($3x$, $ab$) só entre número e letra ou entre letras, avisada na primeira vez que aparece. Entre dois números, sempre `\cdot`. *(Origem: axiomas, v2 #6)*
- **ℕ inclui o zero:** $\mathbb{N} = \{0, 1, 2, \dots\}$. Sem o zero, $\mathbb{N}^*$; o asterisco tira o zero de qualquer conjunto. *(Origem: axiomas, v1 #7)*
- Irracionais: $\mathbb{I}$. *(Origem: axiomas, v2 #3)*
- Fórmulas sempre em LaTeX: `$...$` inline e `$$...$$` em bloco, inclusive em exemplos numéricos simples.
- Divisibilidade: $a \mid b$ ("$a$ divide $b$") e $a \nmid b$ ("não divide"), com o aviso de que $a \mid b$ é uma afirmação e $\frac{a}{b}$ é um número. *(Origem: divisibilidade_primos, v2)*
- $\text{mdc}(a, b)$ e $\text{mmc}(a, b)$ sempre em minúsculas, também em títulos e na descrição. *(Origem: divisibilidade_primos, v1 #12)*
- Valor absoluto: $|b|$. Dentro de tabela Markdown, $\lvert b \rvert$, porque a barra reta quebra a tabela. *(Origem: divisibilidade_primos, v2)*
- $\sqrt{a}$ é sempre o valor **não negativo**. As duas soluções de $x^2 = 9$ se escrevem $x = \sqrt{9}$ ou $x = -\sqrt{9}$, nunca $\sqrt{9} = \pm 3$. O índice $2$ não se escreve. *(Origem: potencias_raizes, v4)*
- $-a^n$ quer dizer $-(a^n)$. Base negativa sempre entre parênteses: $(-2)^2$. *(Origem: potencias_raizes, v4)*
- Índices ($p_1, p_2, \dots, p_k$) avisados na primeira vez que aparecem. *(Origem: divisibilidade_primos, v1 #5)*
- Notação científica: $a \times 10^n$, com `\times` e $1 \leq |a| < 10$. *(Origem: notacao_cientifica_si, v4)*
- Base indicada por índice entre parênteses, também em frações: $(1101)_2$, $(D6)_{16}$, $(0{,}011)_2$. Na base 10, sem índice. *(Origem: bases_binario e ponto_flutuante, v1)*
- Cinemática: posição $x$ (e $y$ na vertical, com o eixo para cima e $a = -g$), não $s$; médias com índice, $v_m$ e $a_m$; instantâneas sem índice, $v$ e $a$; valores em $t = 0$ com índice zero, $x_0$ e $v_0$. *(Origem: cinematica, v3)*
- Dinâmica: peso $P$, normal $N$, tração $T$, atrito $f$ e resultante $\sum F$; segunda lei $\sum F = m \cdot a$ e peso $P = mg$. **Massa** em quilogramas e **peso** em newtons, sempre separados. *(Origem: leis_newton, v3)*
- Lógica: proposições com letras minúsculas $p$, $q$, $r$; conectivos $\neg p$, $p \land q$, $p \lor q$ ("ou" sempre inclusivo), $p \oplus q$ (ou exclusivo), $p \to q$ e $p \leftrightarrow q$; equivalência com $\equiv$. Nas tabelas-verdade, V e F (não 1 e 0, que ficam para os circuitos), na ordem VV, VF, FV, FF. *(Origem: logica, v1)*
- Porcentagem dentro do LaTeX com `\%` ($10\%$). Valores em dinheiro por extenso, "$200$ reais", sem o cifrão, que o site lê como delimitador de fórmula. Fração com o sinal sempre no numerador ($-\frac{3}{4}$, nunca $\frac{3}{-4}$, salvo para mostrar a regra). *(Origem: fracoes_porcentagem, v1)*
- Intervalos: $[a, b]$ fechado, $(a, b)$ aberto, $[a, b)$ e $(a, b]$ semiabertos, $(a, +\infty)$ e $(-\infty, b]$ sem fim, com parêntese sempre no $\pm\infty$; avisar que também se escreve $]a, b[$. Na reta, bolinha vazia para a ponta que não entra e cheia para a que entra. Resolver uma equação passo a passo é escrito em prosa ou com $\Rightarrow$ numa linha só, porque o site não renderiza `aligned`. *(Origem: equacoes_1grau, v1 #1)*
- Circuitos: $1$ e $0$ no lugar de V e F, linhas contando para cima ($00$, $01$, $10$, $11$); conectivos com os mesmos símbolos da lógica ($\neg$, $\land$, $\lor$, $\oplus$), e não $\overline{a}$, $ab$, $a + b$; portas pelo nome em inglês e maiúsculas (NOT, AND, OR, XOR, NAND, NOR); no somador, $s$ para a soma, $c$ para o vai um e $c_{\text{entra}}$, $c_{\text{sai}}$ no somador completo. *(Origem: portas_logicas, v4)*

- Binário com sinal: **complemento de dois**, **sinal e magnitude**, leitura **sem sinal** e **com sinal**, **largura** (quantidade fixa de bits) e **estouro** (*overflow*). A inversão de todos os bits de $x$ é $\neg x$. *(Origem: complemento_de_dois, v1)*
- Funções: $f: A \to B$ e $f(x)$ (avisando que não é produto), domínio $D(f)$, imagem $\text{Im}(f)$, contradomínio por extenso; **função afim** $f(x) = ax + b$, com **inclinação** $a$ e **valor inicial** $b$; **raiz** ou zero. *(Origem: funcoes, v1)*
- Equação do 2º grau: **discriminante** $\Delta = b^2 - 4ac$ (avisando que ali o $\Delta$ não é variação), raízes $x_1$ e $x_2$, **vértice** $(x_v, y_v)$. *(Origem: equacao_2_grau, v1)*
- Energia: trabalho $W$, energia cinética $E_c$, potencial $E_p$, mecânica $E_m = E_c + E_p$, altura $h$; potência $P_{\text{ot}}$, porque $P$ já é o peso; na freada, $f$ é o atrito e $d$ a distância. **Trabalho**, **rendimento** e **energia térmica**. *(Origem: trabalho_energia, v1)*
- Logaritmos: $\log_b x$, com **base** e **logaritmando**; $\log x$ sem base é a base 10; $\log_2$ sempre com a base escrita; $\ln x$ fica para depois do número $e$. *(Origem: exponencial_logaritmo, v1)*
- Algoritmos: **pior caso**, **busca linear** e **busca binária**, **passo** (olhar o item do meio e decidir), **piso** $\lfloor x \rfloor$; a notação $O$ é o teto do crescimento, sem a base dentro do $\log$. *(Origem: busca_binaria, v1)*
- Trigonometria: $\text{sen}\,\theta$, $\cos\theta$, $\text{tg}\,\theta$ no texto (o código e a calculadora usam `sin` e `tan`); ângulos com letras gregas e em graus ($35°$); **cateto oposto**, **cateto adjacente**, **hipotenusa**. *(Origem: pitagoras_trigonometria, v1)*
- Vetores: $\vec{v}$, com o módulo na mesma letra sem a seta; componentes $v_x$ e $v_y$; **módulo**, **direção** e **sentido**; no lançamento, $T$ (tempo de voo), $H$ (altura máxima) e $R$ (alcance). *(Origem: vetores_lancamento, v1)*
- Cálculo: $\lim_{h \to 0}$ (lê-se "quando $h$ tende a zero"), $h$ para o intervalo, derivada $f'(x)$; **secante**, **tangente**, **quociente de diferenças**, **derivada**. *(Origem: limite_derivada, v1)*
- Circuitos sequenciais: **latch** (SR e D) e **flip-flop** (D) sem tradução; entradas $S$, $R$, $D$, $E$ e $\text{CLK}$; saídas $Q$ e $\neg Q$; nas tabelas, $Q$ é o valor antes e $Q'$ o valor depois; **borda de subida**, **mestre** e **escravo**, **registrador**, **contador**. *(Origem: latch_flipflop, v1)*
- Combinatória: fatorial $n!$, arranjo $A(n, k)$ e combinação $\binom{n}{k}$ ("$n$ escolhe $k$"), nunca $C(n, k)$ no texto; **princípio multiplicativo** e **princípio aditivo**; **permutação** para ordenar todos os itens. *(Origem: combinatoria, v1)*
- CPU: **instrução**, **operando**, **flag** (a $Z$), **contador de programa** (PC) e **ULA**; registradores $R0$ a $R15$ em itálico; instruções ARM em `código` (`ADD R0, R0, R1`), com $Rd$, $Rn$, $Rm$ no texto e $R_d$, $R_n$ nos campos da instrução; hexadecimal de máquina `0x...` em código e `\text{0x..}` dentro de fórmulas. *(Origem: cpu, v1)*
- Probabilidade: espaço amostral $S$, $n(E)$ para o número de elementos de um evento, $P(E)$, complemento $\overline{E}$, condicional $P(A \mid B)$ (a barra lê-se "dado que", avisando que não é a de divisibilidade), $E \cap F$ e $E \cup F$ para "e" e "ou"; **eventos mutuamente exclusivos** e **independentes** nunca confundidos. *(Origem: probabilidade, v1)*

## Números e unidades

Regras do SI na versão brasileira oficial, o Quadro Geral de Unidades de Medida (Portaria Inmetro n.º 615/2023). *(Origem: notacao_cientifica_si, v4)*

- **Separador decimal:** vírgula, escrita `{,}` dentro do LaTeX ($1{,}52$).
- **Agrupamento de algarismos:** grupos de três com espaço fino, `\,`, a partir de cinco algarismos ($10\,000$, $299\,792\,458$, $0{,}000\,52$). Números de quatro algarismos ficam juntos ($1000$, $3600$). Anos e datas nunca se agrupam.
- **Número e unidade:** espaço entre os dois, escrito `\ ` em LaTeX, e o símbolo em fonte reta com `\text{}`: `$5\ \text{kg}$`, `$3 \times 10^8\ \text{m/s}$`. Símbolo sem plural e sem ponto.
- **Grafia dos múltiplos e submúltiplos:** as formas consagradas no Brasil, quilômetro, hectômetro, decâmetro, decímetro, centímetro e milímetro, além de quilograma e do prefixo "quilo". As demais seguem a regra do SI, sem acento: megametro, micrometro, nanometro, femtometro, yottametro.
- **Nome de unidade em minúscula e sem acento,** mesmo quando vem de nome de pessoa: ampere, newton, kelvin. O símbolo, nesse caso, é maiúsculo ($\text{A}$, $\text{N}$, $\text{K}$).

## Apresentação de axiomas e propriedades

Cada axioma segue o padrão: *(Origem: axiomas, v1 #14, #21)*

1. enunciado formal (com quantificadores e o conjunto em que vale);
2. tradução em palavras;
3. exemplo numérico;
4. contraexemplo, quando houver (uma operação ou situação em que a propriedade falha).

## Código

- Exemplos em Python no formato do prompt interativo (`>>>`), conferidos rodando os blocos como doctest antes da revisão final. *(Origem: ponto_flutuante, v1)*
- Decimais com vírgula no texto, em LaTeX ($0{,}1$), e com ponto no código, em bloco ou `inline` (`0.1`), como a linguagem exige. *(Origem: ponto_flutuante, v1)*

## Rigor

- **Exemplos ilustram, não provam.** Nunca escrever "provando o axioma" depois de um exemplo. *(Origem: axiomas, v1 #14, #21)*
- **Axiomas não se provam**: são aceitos como ponto de partida. O que se prova são teoremas/propriedades. *(Origem: axiomas, v1 #12, #21)*
- Os axiomas de corpo e de ordem são enunciados em $\mathbb{R}$. Os conjuntos menores aparecem nos contraexemplos. *(Origem: axiomas, v1 #13)*
- A relação $<$ é primitiva, governada pelos axiomas de ordem; a reta numérica é só a imagem. *(Origem: axiomas, v2 #5)*
- Datas históricas incertas: usar uma aproximação que valha para todas as fontes ("há uns 3600 anos") em vez de uma data precisa. *(Origem: axiomas, v2 #8)*
- A série não fixa um valor para $0^0$. Quando ele aparecer, o artigo diz qual convenção está usando. *(Origem: potencias_raizes, v4)*
- Expoente fracionário $a^{\frac{m}{n}}$ só com base $a > 0$. *(Origem: potencias_raizes, v4)*
- **Ordem de grandeza:** a regra é a do $\sqrt{10} \approx 3{,}16$. Com $a \times 10^n$ em notação científica, a ordem é $10^n$ se $a < 3{,}16$ e $10^{n+1}$ se $a \geq 3{,}16$. *(Origem: notacao_cientifica_si, v4)*

## Português

- Evitar "no qual" onde cabe "que". *(Origem: axiomas, v1 #12)*

## A decidir

- [x] **ℕ inclui o zero?** Sim (ver Notação). Conferir se o livro do VSH Lins adota a mesma convenção. *(v1 #7)*
- [x] **Em qual conjunto os axiomas são enunciados?** Em $\mathbb{R}$ (ver Rigor). *(v1 #13)*
- [ ] **"Milisegundo" ou "milissegundo"?** A Portaria Inmetro 615/2023 manda não dobrar o s (milisegundo, nanosegundo), contra o Acordo Ortográfico. O artigo de notação científica evitou essas palavras. *(notacao_cientifica_si, v4 #5)*
