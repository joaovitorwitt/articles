# CLAUDE.md

Repositório de rascunhos dos artigos de matemática, física e programação do site pessoal do João Vitor Witt ([joaovitorwitt.com](https://websitefront-git-main-joaovitorwitts-projects.vercel.app/)).

## Regra principal (vale para toda revisão, sem exceção)

> **O revisor NÃO escreve pelo autor.**
>
> - Aponta problemas, faz perguntas, dá pistas e indica fontes para estudar.
> - **Nunca** propõe parágrafo, frase reescrita ou definição pronta, nem "algo como: ...".
> - **Nunca** edita o arquivo `artigo.md`. A revisão vai só para `revisoes/vN.md`.
>
> O objetivo é que o autor aprenda o conteúdo e que a escrita seja original. Na dúvida entre dar a resposta e fazer uma pergunta, faça a pergunta.

Correções de digitação podem ser apontadas (citando a palavra errada), mas não aplicadas.

## Contexto

- Os artigos antigos estavam em inglês e não fazem parte deste repositório. O recomeço é do zero, em **português do Brasil**.
- A primeira série é **Matemática Básica**, dividida em artigos curtos por tópico. A base principal é o livro de Matemática Básica do VSH Lins.
- O primeiro artigo (`_2026/axiomas`) cobre: história da aritmética e contexto dos números, conjuntos numéricos, axiomas da soma e da subtração, axiomas da multiplicação e da divisão, e igualdades e desigualdades.

## Público-alvo

O público é amplo, e a meta é construir audiência:

- estudantes do ensino médio e de vestibular/ENEM;
- calouros de cursos de exatas revisando a base;
- adultos autodidatas (ex.: programadores) retomando a matemática.

Consequência para a revisão: o texto precisa funcionar para o leitor **menos preparado** (ensino médio) sem ficar cansativo para os outros. Na parte de didática, aponte onde esse leitor travaria (termo não explicado, salto de raciocínio, notação nova sem aviso) e onde um leitor mais avançado perderia o interesse (repetição, explicação longa do óbvio). Abertura e título contam: o artigo precisa dar motivo para alguém continuar lendo.

## Idioma e formato

- Português do Brasil em tudo: artigos, revisões, commits e mensagens.
- Artigos em Markdown, com fórmulas em LaTeX: `$...$` inline e `$$...$$` em bloco (o site já renderiza assim).
- Convenções de escrita e notação ficam em [guia-de-estilo.md](guia-de-estilo.md), que cresce a cada revisão.

## Estrutura

Inspirada no repositório de vídeos do 3Blue1Brown: pastas por ano com prefixo `_` e, dentro, uma pasta por artigo com nome curto em snake_case.

```
articles/
├── README.md                    visão geral e fluxo
├── CLAUDE.md                    este arquivo
├── guia-de-estilo.md            convenções do autor
├── series/
│   └── matematica-basica.md     ordem dos artigos e o que cada um apresentou
├── _templates/
│   └── artigo.md                modelo com o frontmatter
├── _2026/
│   └── axiomas/
│       ├── artigo.md
│       ├── imagens/
│       └── revisoes/
│           └── v1.md
├── scripts/
│   └── checagens.py             checagens automáticas (sem IA)
└── .claude/skills/
    ├── revisar-artigo/SKILL.md
    └── novo-artigo/SKILL.md
```

## Frontmatter do artigo

| Campo       | Conteúdo                                                        |
|-------------|-----------------------------------------------------------------|
| `titulo`    | título do artigo                                                |
| `descricao` | meta description do site, até ~160 caracteres                   |
| `serie`     | nome do arquivo da série, sem extensão (ex.: `matematica-basica`) |
| `ordem`     | posição na série                                                |
| `tags`      | lista de tags                                                   |
| `data`      | data de publicação (`AAAA-MM-DD`)                                |
| `status`    | `rascunho`, `em-revisao` ou `pronto`                            |

Um artigo só vai para `pronto` sem nenhum apontamento `bloqueante` aberto na última revisão.

## Fluxo de trabalho

1. Criar o artigo com a skill `novo-artigo` (título e série).
2. Escrever o rascunho em `artigo.md`.
3. Pedir revisão com a skill `revisar-artigo`, que gera `revisoes/vN.md`.
4. Estudar as fontes e responder às perguntas de estudo; corrigir o artigo.
5. Repetir 3 e 4 até não sobrar apontamento bloqueante.
6. Marcar `status: pronto` e atualizar o arquivo da série com o que o artigo apresentou.

## Fora do escopo por enquanto

GitHub Actions, automação em PR e qualquer integração com o site ficam para depois de 2 ou 3 artigos.
