# CLAUDE.md

Repositório de rascunhos dos artigos de matemática, física e programação do site pessoal do João Vitor Witt ([joaovitorwitt.com](https://portfolio-fawn-nine-u0ag9g09fr.vercel.app/)).

## Regra principal

> **Desde dezembro de 2026, o Claude escreve e revisa os artigos.** O autor decidiu isso depois do primeiro artigo (`_2026/axiomas`), e a regra antiga, de que o revisor nunca escrevia pelo autor, deixou de valer.
>
> - **Voz do autor:** o texto tem que soar como o João, não como uma IA. As marcas da voz e os vícios a evitar estão em [guia-de-estilo.md](guia-de-estilo.md#voz-do-autor). O artigo de referência é `_2026/axiomas/artigo.md`; no dia a dia, lê-se só o trecho dele em [modelo-de-voz.md](modelo-de-voz.md).
> - **Fontes oficiais:** todo fato histórico, número, definição ou constante sai de fonte confiável e verificável (normas como BIPM/SI e IEEE 754, documentação oficial, MacTutor, *Os Elementos* na edição de Clark University, livros-texto, material de universidades). O que não der para verificar não entra no texto. O artigo termina com a seção `## Fontes` (de 4 a 10 itens, com link e o que cada uma sustenta; regras no [guia](guia-de-estilo.md#fontes)), e a lista completa do que foi consultado fica na revisão v1.
> - **Revisão continua obrigatória:** depois do rascunho, roda-se a skill `revisar-artigo`, aplicam-se as correções e repete-se até não sobrar apontamento. As revisões ficam em `revisoes/vN.md`, como registro.
> - **Pronto sem esperar:** quando a última revisão sai sem apontamento, o próprio Claude marca `pronto`, atualiza a série, abre o PR com `Closes #n`, espera o CI passar e faz o merge, sem pedir confirmação. O autor lê quando quiser e pede correções numa issue ou num PR.
> - **Commits:** mensagens em português, sem linha `Co-Authored-By` nem outra atribuição ao Claude, também nas descrições de PR.

## Contexto

- Os artigos antigos estavam em inglês e não fazem parte deste repositório. O recomeço é do zero, em **português do Brasil**.
- A primeira série é **Matemática Básica**, dividida em artigos curtos por tópico. A base principal é o livro de Matemática Básica do VSH Lins.
- Física e computação entram em séries próprias (`fisica-basica`, `computacao`), intercaladas com a matemática numa trilha linear: cada artigo só usa o que os anteriores apresentaram, em qualquer série. Os artigos planejados são issues no GitHub com o rótulo `artigo`.
- O primeiro artigo (`_2026/axiomas`) cobre: história da aritmética e contexto dos números, conjuntos numéricos, axiomas da soma e da subtração, axiomas da multiplicação e da divisão, e igualdades e desigualdades.

## Público-alvo

O público é amplo, e a meta é construir audiência:

- estudantes do ensino médio e de vestibular/ENEM;
- calouros de cursos de exatas revisando a base;
- adultos autodidatas (ex.: programadores) retomando a matemática.

Consequência para a escrita e a revisão: o texto precisa funcionar para o leitor **menos preparado** (ensino médio) sem ficar cansativo para os outros. Na parte de didática, aponte onde esse leitor travaria (termo não explicado, salto de raciocínio, notação nova sem aviso) e onde um leitor mais avançado perderia o interesse (repetição, explicação longa do óbvio). Abertura e título contam: o artigo precisa dar motivo para alguém continuar lendo.

## Idioma e formato

- Português do Brasil em tudo: artigos, revisões, commits e mensagens.
- Artigos em Markdown, com fórmulas em LaTeX: `$...$` inline e `$$...$$` em bloco (o site já renderiza assim).
- Convenções de escrita e notação ficam em [guia-de-estilo.md](guia-de-estilo.md), que cresce a cada revisão.
- Comandos locais com `py` (`py scripts/checagens.py ...`, `py scripts/verificar.py ...`): no PC do autor, `python` não abre. Os workflows continuam com `python`.

## Estrutura

Inspirada no repositório de vídeos do 3Blue1Brown: pastas por ano com prefixo `_` e, dentro, uma pasta por artigo com nome curto em snake_case.

```
articles/
├── README.md                    visão geral e fluxo
├── CLAUDE.md                    este arquivo
├── guia-de-estilo.md            convenções do autor
├── modelo-de-voz.md             trechos do artigo de referência
├── series/
│   ├── matematica-basica.md     ordem dos artigos e o que cada um apresentou
│   ├── fisica-basica.md
│   └── computacao.md
├── _templates/
│   └── artigo.md                modelo com o frontmatter
├── _2026/
│   └── axiomas/
│       ├── artigo.md
│       ├── fatos.md             fato, fonte e trecho (artigos novos)
│       ├── imagens/
│       └── revisoes/
│           └── v1.md
├── scripts/
│   ├── checagens.py             checagens automáticas (sem IA)
│   ├── publicar.py              envia os artigos prontos para o site
│   ├── verificar.py             roda o código, converte as fórmulas e refaz as contas
│   ├── indice.py                termos e notação de cada artigo, tirados das séries
│   ├── fontes.py                trechos de páginas e PDFs
│   ├── figuras.py               capa.png e folha de conferência das figuras
│   ├── entregar.py              PR, CI, merge e conferência da publicação
│   ├── links.py                 confere os links das fontes
│   └── test_*.py                testes dos scripts
├── .github/workflows/
│   ├── checagens.yml            testes e checagens em todo PR
│   └── publicar.yml             roda o publicar.py no merge na main
└── .claude/skills/
    ├── escrever-artigo/SKILL.md
    ├── revisar-artigo/SKILL.md
    └── novo-artigo/SKILL.md
```

## Frontmatter do artigo

| Campo       | Conteúdo                                                        |
|-------------|-----------------------------------------------------------------|
| `titulo`    | título do artigo                                                |
| `slug`      | endereço do artigo no site (`/articles/<slug>`): minúsculas sem acento, números e hífens, sem repetir entre artigos. Não muda depois de publicado, senão o site cria outro artigo |
| `descricao` | meta description do site, até ~160 caracteres                   |
| `serie`     | nome do arquivo da série, sem extensão (ex.: `matematica-basica`) |
| `ordem`     | posição na série                                                |
| `tags`      | uma tag só, a área do artigo, em lista e com acento: `[física]`, `[matemática]` ou `[ciência da computação]`. A lista de opções fica em `scripts/checagens.py` |
| `requisitos` | slugs dos artigos a ler antes, só os diretos, em lista na mesma linha; `[]` quando não há. Requisito com `data` posterior é erro; no mesmo dia, aviso |
| `data`      | data de publicação (`AAAA-MM-DD`; sem hora, vai ao ar às 9h de Brasília). Ver "Data de publicação" |
| `status`    | `rascunho`, `em-revisao` ou `pronto`. É o único lugar do status: os arquivos de `series/` não repetem |

Um artigo só vai para `pronto` sem nenhum apontamento `bloqueante` aberto na última revisão.

### Data de publicação

Todo artigo novo vai ao ar com data futura, para o autor ter tempo de ler antes.

- A `data` é escolhida quando o artigo vira `pronto`: no mínimo 3 dias depois (dois dias inteiros para ler).
- O ritmo é um artigo por semana, às segundas: use a próxima segunda livre (sem outro artigo) que respeite o mínimo.
- Correção de artigo já publicado mantém a `data` original.

> **Exceção em vigor (desde 17/12/2026):** para limpar a fila, os artigos novos saem com a `data` do dia em que viram `pronto`, sem janela. Os workflows usam `0` quando a variable `ANTECEDENCIA_DIAS` do repositório não existe. Depois o autor acerta as datas à mão e cria a variable com `3` (ou tira o `|| '0'` dos dois workflows), e a regra acima volta a valer.

O `publicar.py` recusa, no push, artigo novo com data mais próxima que isso (ou que `ANTECEDENCIA_DIAS`). Só o autor publica antes, à mão (ver [README.md](README.md#publicação)).

## Fluxo de trabalho

1. Pegar a próxima issue com o rótulo `artigo` e criar um branch `artigo-<nome_curto>`.
2. Criar a pasta com a skill `novo-artigo` (título e série).
3. Escrever o artigo com a skill `escrever-artigo`, que pesquisa as fontes, escreve na voz do autor e roda o ciclo de revisão.
4. Revisar com a skill `revisar-artigo`, que gera `revisoes/vN.md`, e aplicar as correções. Repetir até não sobrar apontamento.
5. Fazer a capa (padrão no guia de estilo, sem parar para oferecer opções) e conferir capa e figuras com `py scripts/figuras.py <pasta>`.
6. Com a revisão zerada: `status: pronto`, `data` pela regra de [Data de publicação](#data-de-publicação) e o arquivo da série atualizado com o que o artigo apresentou. Commit e `py scripts/entregar.py`, que faz o push, abre o PR (a descrição leva `Closes #n`), espera o job `checagens` e faz o merge, que fecha a issue. Não precisa esperar a leitura do autor. O merge na `main` envia ao site, que mostra o artigo na `data`.
7. O `entregar.py` acompanha a Action "Publicar no site". Se falhou, corrigir a causa e republicar (ver [README.md](README.md#publicação)).

