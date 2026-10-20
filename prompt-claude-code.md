Quero que você monte a estrutura inicial deste repositório (`articles`). Leia todo o contexto antes de criar qualquer arquivo e, no fim, me mostre a árvore criada.

## Contexto

Eu escrevo artigos de matemática, física e programação para o meu site pessoal ([joaovitorwitt.com](https://websitefront-git-main-joaovitorwitts-projects.vercel.app/)). Os artigos antigos estão em inglês; estou recomeçando do zero, agora em português do Brasil. Os antigos não fazem parte deste repositório.

A primeira série é **Matemática Básica**, dividida em artigos curtos por tópico para não ficarem extensos. A base principal é o livro de Matemática Básica do VSH Lins. O primeiro artigo é sobre **axiomas** e cobre: história da aritmética e contexto geral dos números, conjuntos numéricos, axiomas da soma e da subtração, axiomas da multiplicação e da divisão, e igualdades e desigualdades.

## Objetivo do repositório

1. Guardar os rascunhos em Markdown, com fórmulas em LaTeX (`$...$` inline e `$$...$$` em bloco; o site já renderiza fórmulas assim).
2. Rodar revisões dos artigos como um professor revisando o TCC de um aluno.

**Regra principal, que vale para toda revisão, sem exceção:** o revisor NÃO escreve por mim. Ele aponta problemas, faz perguntas, dá pistas e indica fontes para eu estudar. Nunca propõe parágrafo, frase reescrita ou definição pronta, e nunca edita o arquivo do artigo. Eu quero aprender o conteúdo para que a escrita seja original.

## Estrutura

Inspirada no repositório de vídeos do 3Blue1Brown (github.com/3b1b/videos): pastas por ano com prefixo `_` (`_2026`) e, dentro, uma pasta por artigo com nome curto em snake_case (ex.: `_2023/optics_puzzles`).

```
articles/
├── README.md                          visão geral, como criar e revisar um artigo
├── CLAUDE.md                          contexto do projeto e regras do revisor
├── guia-de-estilo.md                  minhas convenções (cresce a cada revisão)
├── series/
│   └── matematica-basica.md           ordem dos artigos e o que cada um já apresentou
├── _templates/
│   └── artigo.md                      modelo com o frontmatter
├── _2026/
│   └── axiomas/
│       ├── artigo.md
│       ├── imagens/
│       └── revisoes/
│           └── v1.md
├── scripts/
│   └── checagens.py
└── .claude/
    └── skills/
        ├── revisar-artigo/SKILL.md
        └── novo-artigo/SKILL.md
```

Vou te passar dois arquivos prontos: o artigo de axiomas já convertido (`_2026/axiomas/artigo.md`) e a primeira revisão, feita no Google Docs (`_2026/axiomas/revisoes/v1.md`). Coloque-os nesses caminhos sem alterar o conteúdo.

## O que cada arquivo deve ter

**Frontmatter do artigo** (no template e no artigo de axiomas): `titulo`, `descricao` (vira a meta description do site, até ~160 caracteres), `serie`, `ordem`, `tags`, `data`, `status` (`rascunho`, `em-revisao` ou `pronto`).

**CLAUDE.md:** o contexto acima, a regra principal em destaque, a estrutura de pastas, o fluxo de trabalho e o idioma (pt-BR). O público-alvo ainda não está definido: me pergunte qual é antes de escrever essa parte.

**guia-de-estilo.md:** comece com o que já foi decidido ou apontado na revisão v1:
- termos: "oposto" para o aditivo (−a) e "inverso" para o multiplicativo (1/a), sem misturar;
- multiplicação com `\cdot` ou `\times`, nunca a letra x;
- padrão para apresentar cada axioma: enunciado formal, tradução em palavras, exemplo numérico e, quando houver, um contraexemplo;
- exemplos ilustram, não provam; axiomas não se provam;
- evitar "no qual" onde cabe "que";
- deixe como "a decidir" se ℕ inclui o zero e em qual conjunto os axiomas serão enunciados.

**series/matematica-basica.md:** a lista dos artigos planejados e, para cada artigo publicado, os conceitos, a notação e os termos que ele apresentou. O revisor usa isso para apontar conceito usado antes de ser apresentado e notação que mudou entre artigos.

**Skill `revisar-artigo`:** recebe o caminho de um artigo e:
1. lê CLAUDE.md, guia-de-estilo.md, o arquivo da série e todas as revisões anteriores daquele artigo;
2. roda `scripts/checagens.py` e incorpora o resultado;
3. revisa nesta ordem de prioridade: correção conceitual, fatos históricos e números, coerência com a série, estrutura e fio condutor, didática (onde um leitor do público-alvo travaria), português e metadados (título e descrição);
4. checa fatos históricos e numéricos com busca na web e cita a fonte com link; o que não conseguir verificar fica marcado como "não verificado";
5. salva o resultado em `revisoes/vN.md` (próximo número) e não toca no artigo.

Formato de `revisoes/vN.md`:
- data e versão do artigo revisada;
- **Pendências da revisão anterior**: cada item da revisão anterior marcado como resolvido, parcialmente resolvido ou pendente;
- **Apontamentos**, numerados, cada um com: trecho citado entre aspas (para eu achar no texto), seção, gravidade (`bloqueante`, `importante` ou `sugestão`), o problema, uma pergunta ou pista (nunca a resposta pronta) e a fonte quando houver;
- **Perguntas de estudo**: 3 a 5 perguntas para eu responder antes de reescrever;
- **Sugestões de tópicos**, se algo extra acrescentar ao artigo;
- **Checklist de publicação**: o artigo só fica `pronto` sem nenhum apontamento `bloqueante` aberto.

No fim da revisão, se eu tiver tomado uma decisão nova (de notação, de termo etc.), a skill pergunta se deve registrá-la no guia de estilo.

**Skill `novo-artigo`:** recebe título e série, cria `_<ano atual>/<nome_curto>/` com `artigo.md` a partir do template, `imagens/` e `revisoes/`, e adiciona o artigo ao arquivo da série.

**scripts/checagens.py** (Python, sem dependências externas): recebe o caminho de um `artigo.md` e verifica, sem IA:
- frontmatter com todos os campos e descrição com até 160 caracteres;
- lembretes esquecidos: `(exemplo)`, `(adicionar exemplo aqui)`, `(incluir ilustração)`, `(colocar introdução aqui)`, `TODO`;
- delimitadores `$` e `$$` balanceados;
- imagens referenciadas que não existem em `imagens/`;
- quantas vezes aparece "no qual".

Imprime um relatório curto e sai com código 1 se houver erro.

**README.md:** o que é o repositório e o fluxo: criar o artigo (skill `novo-artigo`), escrever, pedir revisão (skill `revisar-artigo`), corrigir, pedir nova revisão e marcar como `pronto`.

## Fora do escopo por enquanto

GitHub Actions e qualquer automação em PR ficam para depois de 2 ou 3 artigos, quando a skill e o guia já tiverem sido ajustados com uso real. Também não acople nada ao site ainda.

## Ao terminar

Rode `scripts/checagens.py` no artigo de axiomas para testar, mostre a árvore final e liste as decisões que ficaram em aberto para eu responder.
