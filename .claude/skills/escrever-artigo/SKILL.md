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

1. `CLAUDE.md` e `guia-de-estilo.md` inteiros, com atenção à seção "Voz do autor".
2. Os arquivos de **todas** as séries em `series/`: o que cada artigo anterior já apresentou. Só use conceito, notação ou termo que já apareceu, ou apresente-o no próprio artigo.
3. `_2026/axiomas/artigo.md` (ou o artigo pronto mais recente) como modelo de voz, ritmo e estrutura.

## 3. Pesquisar

- Cada fato histórico, data, número, constante ou definição vem de fonte confiável: norma (BIPM/SI, IEEE 754), documentação oficial, MacTutor, *Os Elementos* (edição de D. E. Joyce, Clark University), livros-texto, material de universidade. Comece pelas fontes da issue.
- Confirme com busca na web e abra a página. Não cite de memória.
- Datas incertas: aproximação que valha para todas as fontes (ver "Rigor" no guia).
- Anote as fontes usadas, com link, para a revisão v1 e para a seção `## Fontes` do artigo.
- A Wikipedia não é fonte única de um fato: serve para achar a fonte, que precisa confirmar o fato.

## 4. Escrever

- Siga a estrutura da voz do autor: gancho concreto, história antes da teoria, conceitos com definição e exemplo, resultados provados quando couber, Resumo, Exercícios com a resposta de cada um num bloco `::: resposta` (ver "Exercícios" no guia), Concluindo, "Até a próxima!" e `## Fontes` (de 4 a 10 itens, com link e o que cada um sustenta; ver "Fontes" no guia).
- Tamanho: de 2.000 a 3.500 palavras de prosa, sem contar frontmatter, fórmulas em bloco, código, tabelas, Exercícios e Fontes.
- Outro artigo da trilha já publicado leva o link `/articles/<slug>` na primeira menção; o que ainda não foi publicado é citado sem link, pelo assunto (ver "Links entre artigos" no guia).
- Frontmatter completo: `titulo` que dê vontade de ler, `slug` refeito se o título mudou (só antes da primeira publicação; depois ele não muda), `descricao` até 160 caracteres, `tags` com uma tag só, a área do artigo (`[física]`, `[matemática]` ou `[ciência da computação]`), `requisitos` com os slugs do que o leitor precisa ter lido (só os diretos: os pré-requisitos da issue que o texto de fato usa), `status: em-revisao`. A `data` fica vazia até o artigo virar `pronto` (passo 6).
- Ilustrações em SVG em `imagens/`, conferidas renderizadas com o Chrome headless:
  `chrome.exe --headless=new --disable-gpu --hide-scrollbars --window-size=W,H --screenshot=out.png file:///<caminho>.svg`
- Código em blocos `python`, que precisam rodar (com `>>>`, dando a saída mostrada); o que não deve rodar usa `text`.
- Se há resposta numérica, escreva `verificacoes.py` na pasta do artigo, com funções `test_*` que refazem as contas dos exemplos e das respostas com `fractions`, `decimal` ou `math`, a partir dos dados do enunciado (e não repetindo o resultado do texto).
- Leia o texto em voz alta, mentalmente: frase que o autor não diria sai.
- Rode `py scripts/verificar.py <artigo.md>` até não sobrar erro, e `py scripts/checagens.py <artigo.md>` até não sobrar erro nem aviso. Dois avisos podem ficar: o de `data` vazia (esperado até o passo 6) e o de "próximo artigo" sem link quando o artigo citado ainda não foi publicado.

## 5. Revisar

Rode a skill `revisar-artigo` até uma revisão sair sem apontamentos. A v1 lista as fontes consultadas.

## 6. Entregar

Sem esperar a leitura do autor:

1. Capa no padrão do guia (`imagens/capa.svg` e `capa.png`): uma só, sem parar para oferecer opções.
2. `status: pronto`, `data` pela regra de "Data de publicação" do `CLAUDE.md` (veja as datas dos outros artigos e se há exceção em vigor) e a seção do artigo no arquivo da série.
3. Commit no branch (mensagem em português) e push.
4. PR para a `main` com `Closes #n` na descrição e o resumo das revisões (`gh pr create`).
5. Espere o CI (`gh pr checks --watch`). Se o job `checagens` falhar, corrija no branch e espere de novo.
6. Merge (`gh pr merge --merge --delete-branch`), que fecha a issue e envia ao site, que mostra o artigo na `data`. Confira se a Action "Publicar no site" passou (`gh run list --workflow publicar.yml`).
7. Comente na issue (`gh issue comment <n>`) o dia e a hora em que o artigo sai, em horário de Brasília (`data` sem hora vale 9h), e o link:
   - artigo agendado: o link de prévia, que a Action mostra na linha `prévia:` (`gh run view <id> --log`). Vale 7 dias; para gerar outro, republique com `gh workflow run publicar.yml -f pasta=<pasta>`;
   - artigo que já saiu (sem a linha `prévia:`): o link do artigo.
8. Avise o autor com a data, o link do PR e o do artigo ou da prévia.
