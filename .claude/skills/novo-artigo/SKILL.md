---
name: novo-artigo
description: Cria a pasta de um novo artigo (_<ano>/<nome_curto>/ com artigo.md do template, imagens/ e revisoes/) e o adiciona ao arquivo da série. Use quando o usuário quiser começar um artigo novo.
argument-hint: "<título>" <série>
---

# Novo artigo

Argumentos: **título** e **série** (nome do arquivo em `series/`, sem extensão, ex.: `matematica-basica`). Se faltar algum, pergunte.

## Passos

1. **Série:** confira se `series/<serie>.md` existe. Se não existir, pergunte se deve criar uma série nova antes de seguir.
2. **Nome curto:** derive do título um nome curto em snake_case, sem acentos, sem artigos ou preposições desnecessários (ex.: "Frações e porcentagem" → `fracoes_porcentagem`). Mostre o nome ao autor e aceite outro se ele preferir.
3. **Ano:** use o ano atual (`_<AAAA>`). Crie a pasta do ano se não existir.
4. **Conflito:** se `_<AAAA>/<nome_curto>/` já existir, pare e avise.
5. **Criar:**
   - `_<AAAA>/<nome_curto>/artigo.md` a partir de `_templates/artigo.md`, preenchendo `titulo` com o título, `slug` com o título em minúsculas, sem acentos nem pontuação e com hífens no lugar dos espaços (ex.: `os-atomos-da-aritmetica-divisibilidade-e-numeros-primos`), `serie` com a série, `ordem` com o próximo número da série, `tags` com uma tag só, a área do artigo (`[física]`, `[matemática]` ou `[ciência da computação]`, com acento), e `status: rascunho`. Apague os comentários do template; `requisitos` fica `[]` até a escrita. Deixe `descricao` e `data` como no template; eles são preenchidos na escrita (skill `escrever-artigo`).
   - `_<AAAA>/<nome_curto>/imagens/.gitkeep`
   - `_<AAAA>/<nome_curto>/revisoes/.gitkeep`
6. **Série:** em `series/<serie>.md`, adicione uma linha na tabela "Artigos planejados" (ordem, título e pasta; o status fica só no frontmatter) e uma subseção vazia em "O que cada artigo apresentou" (`### <ordem>. <título> (\`_<AAAA>/<nome_curto>\`), ainda não publicado`), no fim do arquivo. Esse formato de título é o que o `scripts/indice.py` lê. Se o artigo já estava planejado na tabela, atualize a linha em vez de duplicar.
7. **Resumo:** mostre os caminhos criados e o trecho alterado da série.

Não escreva conteúdo no corpo do artigo além do que o template já traz.
