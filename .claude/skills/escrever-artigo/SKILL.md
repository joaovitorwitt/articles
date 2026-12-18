---
name: escrever-artigo
description: Escreve um artigo da trilha a partir de uma issue do GitHub (rótulo artigo), na voz do autor e com fontes oficiais, e roda o ciclo de revisão até zerar os apontamentos. Use quando o usuário pedir para escrever o próximo artigo ou o artigo de uma issue.
argument-hint: <número da issue>
---

# Escrever artigo

Argumento: número da issue. Se não vier, use a issue aberta de menor ordem na trilha (`gh issue list --label artigo --state open`) e confirme com o autor.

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
- Anote as fontes usadas, com link, para a revisão v1.

## 4. Escrever

- Siga a estrutura da voz do autor: gancho concreto, história antes da teoria, conceitos com definição e exemplo, resultados provados quando couber, Resumo, Exercícios com respostas, Concluindo e "Até a próxima!".
- Frontmatter completo: `titulo` que dê vontade de ler, `slug` refeito se o título mudou (só antes da primeira publicação; depois ele não muda), `descricao` até 160 caracteres, `tags` com uma tag só, a área do artigo (`[física]`, `[matemática]` ou `[ciência da computação]`), `status: em-revisao`. A `data` fica vazia até o artigo virar `pronto` (passo 6).
- Ilustrações em SVG em `imagens/`, conferidas renderizadas com o Chrome headless:
  `chrome.exe --headless=new --disable-gpu --hide-scrollbars --window-size=W,H --screenshot=out.png file:///<caminho>.svg`
- Leia o texto em voz alta, mentalmente: frase que o autor não diria sai.
- Rode `python scripts/checagens.py <artigo.md>` até não sobrar erro nem aviso (menos o de `data` vazia, esperado até o passo 6).

## 5. Revisar

Rode a skill `revisar-artigo` até uma revisão sair sem apontamentos. A v1 lista as fontes consultadas.

## 6. Entregar

1. Capa no padrão do guia (`imagens/capa.svg` e `capa.png`). Se o autor quiser escolher, gere opções e espere a resposta.
2. Commit no branch (mensagem em português) e push.
3. Comente na issue com o link do branch e o resumo das revisões (`gh issue comment`).
4. Sem esperar a leitura do autor: `status: pronto`, `data` pela regra de "Data de publicação" do `CLAUDE.md` (próxima segunda livre, no mínimo 3 dias à frente; veja as datas dos outros artigos e se há exceção em vigor), seção do artigo no arquivo da série, merge na `main` e fechamento da issue (`Closes #n` no commit de merge ou `gh issue close`). O merge envia ao site, que mostra o artigo na `data`: confira se a Action "Publicar no site" passou. Depois, avise o autor com a data e o link.
