# Guia de estilo

Convenções de escrita e notação dos artigos. Cresce a cada revisão: quando uma decisão nova é tomada, ela entra aqui com a revisão de origem.

## Termos

- **Oposto** para o aditivo ($-a$) e **inverso** para o multiplicativo ($\frac{1}{a}$ ou $a^{-1}$). Nunca misturar. *(Origem: axiomas, v1 #17)*

## Notação

- Multiplicação com `\cdot` ($a \cdot b$) ou `\times` ($a \times b$), nunca com a letra x. *(Origem: axiomas, v1 #21)*
- Justaposição ($3x$, $ab$) só entre número e letra ou entre letras, avisada na primeira vez que aparece. Entre dois números, sempre `\cdot`. *(Origem: axiomas, v2 #6)*
- **ℕ inclui o zero:** $\mathbb{N} = \{0, 1, 2, \dots\}$. Sem o zero, $\mathbb{N}^*$; o asterisco tira o zero de qualquer conjunto. *(Origem: axiomas, v1 #7)*
- Irracionais: $\mathbb{I}$. *(Origem: axiomas, v2 #3)*
- Fórmulas sempre em LaTeX: `$...$` inline e `$$...$$` em bloco, inclusive em exemplos numéricos simples.

## Apresentação de axiomas e propriedades

Cada axioma segue o padrão: *(Origem: axiomas, v1 #14, #21)*

1. enunciado formal (com quantificadores e o conjunto em que vale);
2. tradução em palavras;
3. exemplo numérico;
4. contraexemplo, quando houver (uma operação ou situação em que a propriedade falha).

## Rigor

- **Exemplos ilustram, não provam.** Nunca escrever "provando o axioma" depois de um exemplo. *(Origem: axiomas, v1 #14, #21)*
- **Axiomas não se provam**: são aceitos como ponto de partida. O que se prova são teoremas/propriedades. *(Origem: axiomas, v1 #12, #21)*
- Os axiomas de corpo e de ordem são enunciados em $\mathbb{R}$. Os conjuntos menores aparecem nos contraexemplos. *(Origem: axiomas, v1 #13)*
- A relação $<$ é primitiva, governada pelos axiomas de ordem; a reta numérica é só a imagem. *(Origem: axiomas, v2 #5)*
- Datas históricas incertas: usar uma aproximação que valha para todas as fontes ("há uns 3.600 anos") em vez de uma data precisa. *(Origem: axiomas, v2 #8)*

## Português

- Evitar "no qual" onde cabe "que". *(Origem: axiomas, v1 #12)*

## A decidir

- [x] **ℕ inclui o zero?** Sim (ver Notação). Conferir se o livro do VSH Lins adota a mesma convenção. *(v1 #7)*
- [x] **Em qual conjunto os axiomas são enunciados?** Em $\mathbb{R}$ (ver Rigor). *(v1 #13)*
