# articles

Rascunhos dos artigos de matemática, física e programação do meu site pessoal ([joaovitorwitt.com](https://websitefront-git-main-joaovitorwitts-projects.vercel.app/)), escritos em português do Brasil.

Cada artigo é um Markdown com fórmulas em LaTeX (`$...$` inline, `$$...$$` em bloco) e passa por revisões no estilo de um orientador revisando um TCC: o revisor aponta problemas, faz perguntas e indica fontes, mas **nunca escreve pelo autor**. As regras completas estão no [CLAUDE.md](CLAUDE.md).

## Organização

- `_<ano>/<nome_curto>/`: um artigo por pasta, com `artigo.md`, `imagens/` e `revisoes/`.
- `series/`: a ordem dos artigos de cada série e o que cada um já apresentou.
- `guia-de-estilo.md`: convenções de termos, notação e escrita.
- `_templates/artigo.md`: modelo com o frontmatter.
- `scripts/checagens.py`: checagens automáticas.
- `.claude/skills/`: as skills `novo-artigo` e `revisar-artigo` do Claude Code.

## Fluxo

1. **Criar:** `/novo-artigo "Título" matematica-basica` cria a pasta do ano atual a partir do template e adiciona o artigo à série.
2. **Escrever** o rascunho em `artigo.md`.
3. **Pedir revisão:** `/revisar-artigo _2026/<nome_curto>/artigo.md` gera `revisoes/vN.md` com apontamentos, perguntas de estudo e checklist.
4. **Corrigir:** estudar as fontes, responder às perguntas e reescrever com as próprias palavras.
5. **Nova revisão:** repetir o passo 3. A revisão seguinte confere as pendências da anterior.
6. **Marcar como pronto:** quando não houver apontamento `bloqueante` aberto, mudar `status` para `pronto` e atualizar o arquivo da série.

## Checagens

```sh
python scripts/checagens.py _2026/axiomas/artigo.md
```

Verifica frontmatter, tamanho da descrição, lembretes esquecidos, delimitadores `$`/`$$`, imagens ausentes e ocorrências de "no qual". Sai com código 1 se encontrar erro.
