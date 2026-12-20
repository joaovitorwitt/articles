# articles

Rascunhos dos artigos de matemática, física e programação do meu site pessoal ([joaovitorwitt.com](https://portfolio-fawn-nine-u0ag9g09fr.vercel.app/)), escritos em português do Brasil.

Cada artigo é um Markdown com fórmulas em LaTeX (`$...$` inline, `$$...$$` em bloco). Desde o segundo artigo, o Claude escreve na minha voz, com fontes oficiais, e revisa o texto em rodadas até não sobrar apontamento. O artigo vai ao ar sem esperar a minha leitura; eu leio depois e peço correções numa issue ou num PR. As regras completas estão no [CLAUDE.md](CLAUDE.md).

Os próximos artigos são as [issues com o rótulo `artigo`](https://github.com/joaovitorwitt/articles/issues?q=label%3Aartigo), numa trilha linear que mistura matemática, física e computação.

## Organização

- `_<ano>/<nome_curto>/`: um artigo por pasta, com `artigo.md`, `imagens/` e `revisoes/`.
- `series/`: a ordem dos artigos de cada série e o que cada um já apresentou.
- `guia-de-estilo.md`: convenções de termos, notação e escrita.
- `modelo-de-voz.md`: trechos do artigo de referência, para pegar a voz sem ler um artigo inteiro.
- `_templates/artigo.md`: modelo com o frontmatter.
- `scripts/checagens.py`: checagens automáticas.
- `scripts/verificar.py`: roda o código, converte as fórmulas e refaz as contas.
- `scripts/links.py`: confere se os links das fontes abrem.
- `scripts/indice.py`: índice de termos e notação, tirado dos arquivos de `series/`; com slugs, mostra as entradas completas.
- `scripts/fontes.py`: mostra só os trechos pedidos de páginas e PDFs (`-t "termo"`).
- `scripts/figuras.py`: gera o `capa.png` e uma folha com as figuras a 360 e 900 px (precisa do Chrome).
- `scripts/entregar.py`: push, PR, espera do CI, merge e conferência da publicação (precisa do `gh`).
- `scripts/publicar.py`: publicação no site, rodada pelo GitHub Actions.
- `.claude/skills/`: as skills `novo-artigo`, `escrever-artigo` e `revisar-artigo` do Claude Code.

## Fluxo

1. **Escolher:** a próxima issue aberta com o rótulo `artigo`.
2. **Escrever:** `/escrever-artigo <issue>` cria o branch e a pasta (via `novo-artigo`), pesquisa as fontes e escreve o artigo.
3. **Revisar:** `/revisar-artigo _2026/<nome_curto>/artigo.md` gera `revisoes/vN.md` e aplica as correções, repetindo até zerar os apontamentos.
4. **Entregar:** capa, `status: pronto`, `data`, a seção do artigo no arquivo da série, commit e push do branch.
5. **Publicar:** o Claude roda o `scripts/entregar.py`, que abre um PR com `Closes #<issue>`, espera o CI ([Checagens](.github/workflows/checagens.yml)) passar e faz o merge, que fecha a issue e publica no site. Eu leio quando quiser e peço correções numa issue.

O status de cada artigo fica só no frontmatter (`status`); os arquivos de `series/` não repetem.

## Checagens

```sh
py scripts/checagens.py _2026/axiomas/artigo.md
```

O relatório traz o total de erros, avisos, "no qual" e palavras de prosa. Erro dá saída com código 1; aviso não. Nada usa a rede.

| Checagem | Nível |
|---|---|
| Frontmatter: campos, `status`, tag única da lista, descrição até 160 caracteres | erro (campo vazio só é erro em artigo `pronto`) |
| `slug` fora do formato ou repetido | erro |
| `data` fora do formato `AAAA-MM-DD`, com hora opcional | erro |
| `serie` sem arquivo em `series/`, `ordem` ou pasta diferentes da tabela da série, `ordem` repetida | erro |
| Artigo `pronto` sem a seção `## Fontes`, ou com ela vazia | erro |
| Lembrete esquecido (`TODO`, `(exemplo)` etc.) | erro |
| `$` ou `$$` sem par | erro |
| Milhar com ponto dentro de fórmula (`16.777.216`) | erro |
| Imagem que não existe ou sem texto alternativo | erro |
| Link vazio, `http://` ou relativo quebrado (exceção: `aleph0.clarku.edu`, sem certificado válido) | erro |
| `/articles/<slug>` que não existe no repositório | erro |
| "no qual" e variações, vícios de escrita de IA do guia de estilo | aviso |
| Prosa fora de 2.000 a 3.500 palavras, contadas como no guia (não vale para rascunho) | aviso |
| "próximo artigo" ou "artigo anterior" sem link na mesma frase | aviso |

Se um link externo abre, o `checagens.py` não confere: isso é do [links.py](#links-das-fontes).

## Verificação

```sh
py -m pip install -r requirements-dev.txt   # uma vez
py scripts/verificar.py _2026/ponto_flutuante/artigo.md
```

Tudo o que o script aponta é erro. Cada artigo tem 60 segundos, num processo à parte.

| Verificação | O que falha |
|---|---|
| Código: blocos com cerca `python`, `py` ou sem linguagem, também dentro de citação, na ordem do texto e com as mesmas variáveis | bloco com `>>>` que não dá a saída mostrada, ou bloco sem `>>>` que termina em erro. O que não deve rodar usa outra linguagem, como `text` |
| Fórmulas: toda `$...$` e `$$...$$`, convertida pelo `latex2mathml` na versão do portfolio | fórmula que o site não converte |
| Respostas: as funções `test_*` do `verificacoes.py` na pasta do artigo | conta errada; arquivo sem nenhum teste; artigo com resposta numérica sem o arquivo |

O `verificacoes.py` refaz as contas dos exemplos e das respostas com `fractions`, `decimal` ou `math`, e não é enviado ao site. Os artigos anteriores a ele que não têm o arquivo estão listados em `SEM_VERIFICACOES`, no script; artigo novo não entra na lista. Ao mudar uma versão em `requirements-dev.txt`, use a do portfolio.

Em todo pull request, o job `checagens` da Action [Checagens](.github/workflows/checagens.yml) roda:

1. os testes dos scripts;
2. o `checagens.py` e o `verificar.py` em todos os artigos, inclusive os rascunhos, e só falha depois de checar todos;
3. o `publicar.py --dry-run` entre a base e o commit de merge do PR, que mostra no log o que o merge publicaria, com a mesma trava de data dos artigos novos.

Nada é enviado ao site: o job não recebe o `PORTFOLIO_PUBLISH_TOKEN`.

## Links das fontes

```sh
py scripts/links.py
```

Lê os links externos dos `artigo.md` (as revisões ficam de fora), testa cada endereço uma vez, com 20 segundos de limite e uma nova tentativa, e lista o estado de todos:

- **quebrado:** 404, 410 ou domínio que não existe;
- **conferir:** 403, 429, 5xx, sem resposta ou outra falha, porque muitos sites bloqueiam robôs.

A Action [Conferir links](.github/workflows/links.yml) roda no dia 1 de cada mês e à mão (`gh workflow run links.yml`). Se houver link quebrado, abre a issue "Links de fontes quebrados", ou reescreve a que já estiver aberta. Não roda em PR.

## Publicação

Todo push na `main` que mexe no `artigo.md` ou nas `imagens/` de um artigo roda a Action [Publicar no site](.github/workflows/publicar.yml). Ela envia ao site os artigos alterados que estão com `status: pronto`; os outros são ignorados, com aviso no log. O site reconhece o artigo pelo `slug`: se já existe, atualiza; se não, cria. A `data` no futuro agenda a publicação.

Todo artigo novo vai ao ar com data futura, de preferência na próxima segunda livre; só a data, sem hora, vale como 9h de Brasília. No push, o `publicar.py` exige que a `data` seja pelo menos 3 dias depois do dia em que o artigo virou `pronto` (o dia do commit em Brasília) e, se não for, não envia nada do push. Artigo que já está no ar passa sempre, então correções mantêm a `data` original. Para publicar antes, use a publicação à mão, que não tem essa trava. Os 3 dias mudam com a variable `ANTECEDENCIA_DIAS` do repositório (`0` desliga a trava). Sem ela, o script usa 3, mas os workflows passam `0` por enquanto (exceção no `CLAUDE.md`).

Para artigo agendado, o log da Action traz também a linha `prévia:`, com um link que mostra o artigo como vai ficar, sem login. O link vale 7 dias; republicar à mão gera outro. O Claude o deixa num comentário na issue do artigo.

Um erro em qualquer artigo do push, seja das checagens ou a falta da capa, bloqueia o envio de todos.

Para republicar um artigo à mão, use **Run workflow** na aba Actions ou:

```sh
gh workflow run publicar.yml -f pasta=_2026/axiomas
```

Para ver o que seria enviado, sem enviar:

```sh
py scripts/publicar.py --dry-run _2026/axiomas
```

Testes: `py -m unittest discover -s scripts` (precisa do `requirements-dev.txt`).

Os exemplos usam `py`, o lançador do Python no Windows; em outro sistema, troque por `python` (os workflows usam `python`).

A Action usa a variable `PORTFOLIO_URL` (endereço do site), a variable opcional `ANTECEDENCIA_DIAS` e o secret `PORTFOLIO_PUBLISH_TOKEN`, em Settings → Secrets and variables → Actions. Tirar um artigo do site continua manual, no `/admin`.
