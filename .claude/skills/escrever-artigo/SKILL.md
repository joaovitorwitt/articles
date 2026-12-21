---
name: escrever-artigo
description: Escreve um artigo da trilha a partir de uma issue do GitHub (rótulo artigo), na voz do autor e com fontes oficiais, e roda o ciclo de revisão até zerar os apontamentos. Use quando o usuário pedir para escrever o próximo artigo ou o artigo de uma issue.
argument-hint: <número da issue>
---

# Escrever artigo

Argumento: número da issue. Se não vier, use a próxima da trilha: a issue aberta com o rótulo `artigo` de menor ordem (`gh issue list --label artigo --state open`; a ordem está na issue de acompanhamento da trilha). Não peça confirmação, para não travar uma sessão agendada.

## 1. Preparar

1. Leia a issue (`gh issue view <n>`): escopo, pré-requisitos, gancho sugerido, fontes e critérios.
2. Confira se as issues dos pré-requisitos estão fechadas. Se não estiverem, avise antes de seguir.
3. Crie o branch `artigo-<nome_curto>` a partir da `main` atualizada.
4. Crie a pasta com a skill `novo-artigo` (título provisório da issue e série).

## 2. Ler o contexto

Cada arquivo é lido **uma vez** por sessão: o que já está no contexto não se lê de novo, nem para revisar. O `CLAUDE.md` entra sozinho.

1. `guia-de-estilo.md` inteiro, com atenção à seção "Voz do autor".
2. `modelo-de-voz.md`, como modelo de voz e ritmo. Não leia um artigo inteiro para isso.
3. `py scripts/indice.py`: os termos e a notação de cada artigo anterior. Só use conceito, notação ou termo que já apareceu, ou apresente-o no próprio artigo.
4. `py scripts/indice.py <slug> [<slug> ...]`: as entradas completas dos requisitos. Não leia os arquivos de `series/` inteiros; para saber se algo já foi apresentado, procure nesses arquivos pela palavra (Grep).

## 3. Pesquisar

- Cada fato histórico, data, número, constante ou definição vem de fonte confiável: norma (BIPM/SI, IEEE 754), documentação oficial, MacTutor, *Os Elementos* (edição de D. E. Joyce, Clark University), livros-texto, material de universidade. Comece pelas fontes da issue.
- Livro-texto: se um dos livros do autor (Nussenzveig, *Fundamentos de Matemática Elementar*, Stewart) trata o assunto, ache o sumário online (Google Livros, editora, biblioteca) e acrescente o capítulo como item da seção `## Fontes`, no formato do guia. Não confirme fato com livro que não foi aberto.
- Abra a página com `py scripts/fontes.py <url> [<url> ...] -t "<termo>" -t "<termo>"`, que lê HTML e PDF e mostra só os trechos. Junte as páginas e os termos numa chamada só. A busca na web serve para achar o endereço; subagente, só quando o script falhar. Não cite de memória.
- Anote cada fato em `<pasta do artigo>/fatos.md`, uma linha por fato: `| fato | link | trecho da fonte |`, com o trecho curto e literal. Fato sem linha na tabela não entra no texto. A revisão usa essa tabela, e dela saem a lista da v1 e a seção `## Fontes`.
- Datas incertas: aproximação que valha para todas as fontes (ver "Rigor" no guia).
- A Wikipedia não é fonte única de um fato: serve para achar a fonte, que precisa confirmar o fato.

## 4. Escrever

- Siga a estrutura da voz do autor: gancho concreto, história antes da teoria, conceitos com definição e exemplo, resultados provados quando couber, Resumo, Exercícios com a resposta de cada um num bloco `::: resposta` (ver "Exercícios" no guia), Concluindo, "Até a próxima!" e `## Fontes` (de 4 a 10 itens, com link e o que cada um sustenta; ver "Fontes" no guia).
- Tamanho: de 2.000 a 3.500 palavras de prosa, sem contar frontmatter, fórmulas em bloco, código, tabelas, Exercícios e Fontes.
- Outro artigo da trilha já publicado leva o link `/articles/<slug>` na primeira menção; o que ainda não foi publicado é citado sem link, pelo assunto (ver "Links entre artigos" no guia).
- Frontmatter completo: `titulo` que dê vontade de ler, `slug` refeito se o título mudou (só antes da primeira publicação; depois ele não muda), `descricao` até 160 caracteres, `tags` com uma tag só, a área do artigo (`[física]`, `[matemática]` ou `[ciência da computação]`), `requisitos` com os slugs do que o leitor precisa ter lido (só os diretos: os pré-requisitos da issue que o texto de fato usa), `status: em-revisao`. A `data` fica vazia até o artigo virar `pronto` (passo 6).
- Ilustrações em SVG em `imagens/`, e a capa (`imagens/capa.svg`, no padrão do guia, uma só, sem parar para oferecer opções). `py scripts/figuras.py <pasta do artigo>` gera o `capa.png` e uma folha com tudo a 360 e 900 px: abra a folha e corrija o que estiver ruim.
- Código em blocos `python`, que precisam rodar (com `>>>`, dando a saída mostrada); o que não deve rodar usa `text`.
- Se há resposta numérica, escreva `verificacoes.py` na pasta do artigo, com funções `test_*` que refazem as contas dos exemplos e das respostas com `fractions`, `decimal` ou `math`, a partir dos dados do enunciado (e não repetindo o resultado do texto).
- Leia o texto em voz alta, mentalmente: frase que o autor não diria sai.
- Rode `py scripts/verificar.py <artigo.md>` até não sobrar erro, e `py scripts/checagens.py <artigo.md>` até não sobrar erro nem aviso. Dois avisos podem ficar: o de `data` vazia (esperado até o passo 6) e o de "próximo artigo" sem link quando o artigo citado ainda não foi publicado.

## 5. Revisar

Rode a skill `revisar-artigo` até uma revisão sair sem apontamentos. A v1 lista as fontes consultadas.

## 6. Entregar

Sem esperar a leitura do autor:

1. Capa feita e figuras conferidas (`scripts/figuras.py`, passo 4).
2. `status: pronto`, `data` pela regra de "Data de publicação" do `CLAUDE.md` (veja as datas dos outros artigos e se há exceção em vigor) e a seção do artigo no arquivo da série, com as linhas **Termos** e **Notação**, que formam o índice.
3. Commit no branch (mensagem em português).
4. Escreva a descrição do PR num arquivo temporário, fora do repositório, com `Closes #n` e o resumo das revisões.
5. `py scripts/entregar.py --titulo "<título>" --corpo <arquivo>`, em segundo plano se passar do limite do terminal. Ele faz o push, abre o PR, espera o CI, faz o merge (que fecha a issue e envia ao site), acompanha a Action "Publicar no site" e testa a página.
6. Se o CI falhar, corrija no branch, faça o commit e rode o script de novo.
7. Comente na issue (`gh issue comment <n>`) o dia e a hora em que o artigo sai, em horário de Brasília (`data` sem hora vale 9h), e o link:
   - artigo agendado: o link de prévia, que o `entregar.py` mostra na linha `prévia:`. Vale 7 dias; para gerar outro, republique com `gh workflow run publicar.yml -f pasta=<pasta>`;
   - artigo que já saiu (sem a linha `prévia:`): o link do artigo.
8. Avise o autor com a data, o link do PR e o do artigo ou da prévia.
