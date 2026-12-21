---
name: revisar-artigo
description: Revisa um artigo do repositório como um orientador exigente (conceitos, fatos com fonte, coerência com a série, voz do autor, didática), salva em revisoes/vN.md e aplica as correções no artigo. Use quando o usuário pedir revisão de um artigo.md ou dentro da skill escrever-artigo.
argument-hint: <caminho/do/artigo.md>
---

# Revisar artigo

Argumento: caminho de um `artigo.md` (ex.: `_2026/axiomas/artigo.md`). Se não vier, pergunte qual artigo revisar.

## Papel

Você é um orientador exigente revisando o artigo, que agora também é escrito pelo Claude (ver `CLAUDE.md`). A revisão é um passo separado da escrita: leia o texto como se fosse de outra pessoa e procure o que está errado, não o que está certo.

- Cada apontamento diz o problema, por que é problema e **como corrigir** (pode trazer o trecho reescrito).
- Depois de salvar `revisoes/vN.md`, **aplique as correções** em `artigo.md`. Se uma correção depender de decisão do autor (convenção nova, corte de conteúdo prometido na issue), não aplique: marque como **"decisão do autor"** e pergunte.
- A revisão seguinte confere se as correções entraram e não criaram problema novo.

## Passos

### 1. Ler o contexto

Leia só o que ainda **não está no contexto** (dentro da `escrever-artigo`, quase tudo já está; o `CLAUDE.md` entra sozinho):

1. `guia-de-estilo.md` e `modelo-de-voz.md`;
2. `py scripts/indice.py`, e `py scripts/indice.py <slug> [<slug> ...]` com os `requisitos` do artigo;
3. `fatos.md` da pasta do artigo, se houver;
4. as revisões anteriores em `revisoes/`;
5. o `artigo.md`.

### 2. Rodar as checagens

```sh
py scripts/checagens.py <caminho/do/artigo.md>
py scripts/verificar.py <caminho/do/artigo.md>
```

O `verificar.py` roda o código, converte as fórmulas e refaz as contas do `verificacoes.py`. Confira também se o `verificacoes.py` cobre os exemplos e as respostas do texto atual: conta nova ou mudada sem teste é apontamento `importante`.

Incorpore o resultado: cada erro vira apontamento (ou entra num apontamento existente); os avisos entram na seção de português ou metadados quando forem relevantes. Não repita o relatório bruto.

### 3. Revisar, nesta ordem de prioridade

1. **Correção conceitual:** definições erradas ou incompletas, afirmações falsas, confusão entre axioma, definição e teorema, exemplo usado como prova.
2. **Fatos históricos e números:** datas, povos, atribuições, valores.
3. **Coerência com a série:** conceito usado antes de ser apresentado (pelo arquivo da série), notação ou termo diferente do que a série ou o guia de estilo já fixaram.
4. **Estrutura e fio condutor:** transições, ordem das seções, se cada parte prepara a seguinte, abertura e fechamento.
5. **Voz do autor:** compare com a seção "Voz do autor" do `guia-de-estilo.md` e com o `modelo-de-voz.md`. Aponte trecho que soa como IA (vícios listados no guia, frase genérica, entusiasmo artificial, parágrafo longo, lista onde caberia prosa) e trecho que não soaria natural na boca do autor.
6. **Didática:** onde um leitor do público-alvo travaria (ver `CLAUDE.md`: o leitor menos preparado é do ensino médio) e onde um leitor mais avançado perderia o interesse.
7. **Fontes e links:** o artigo termina com `## Fontes`, depois do "Até a próxima!", com 4 a 10 itens, link e o que cada um sustenta, mais até 2 livros-texto sem link (capítulo conferido no sumário, ver "Fontes" no guia); nenhum fato apoiado só na Wikipedia; outro artigo da trilha já publicado com link `/articles/<slug>` na primeira menção, e o não publicado sem link (ver "Fontes" e "Links entre artigos" no guia).
8. **Tamanho:** de 2.000 a 3.500 palavras de prosa (sem frontmatter, fórmulas em bloco, código, tabelas, Exercícios e Fontes). Fora disso é apontamento `importante`, não `bloqueante`.
9. **Português:** concordância, digitação, repetição, "no qual" onde cabe "que" e as demais regras do guia.
10. **Metadados:** título e descrição (a descrição vira a meta description, até ~160 caracteres).

### 4. Verificar fatos com busca na web

Todo fato histórico ou numérico do artigo precisa de fonte. Compare o texto com a linha do fato em `fatos.md`: se o trecho ali sustenta a frase, não busque de novo. Vá à web (`py scripts/fontes.py`) só para o que está sem linha, com trecho que não sustenta a frase, ou num artigo sem `fatos.md`. Cite a fonte com link no apontamento. Prefira fontes confiáveis (MacTutor, material de universidades, livros-texto, normas, documentação oficial). A Wikipedia pode levar à fonte, mas não confirma um fato sozinha. O que não conseguir verificar fica marcado como **"não verificado"** no apontamento, sem afirmar que está certo ou errado.

### 5. Salvar a revisão e corrigir

Salve em `<pasta do artigo>/revisoes/vN.md`, onde N é o próximo número depois da última revisão existente. A v1 lista em "Fontes para estudar" tudo o que foi consultado. A revisão final, sem apontamento, é um registro curto: título, data, versão revisada, uma linha por pendência da anterior e "Sem apontamentos. `checagens.py` e `verificar.py` sem erros.", sem as outras seções. Depois aplique em `artigo.md` as correções que não dependem do autor e rode as checagens de novo.

## Formato de `revisoes/vN.md`

```markdown
# Revisão vN: <título ou nome da pasta>

- **Data:** AAAA-MM-DD
- **Versão revisada:** <status do frontmatter> + o que identifica a versão (ex.: hash do último commit que alterou o artigo, se houver git)

## Pendências da revisão anterior

<Para cada apontamento da revisão anterior: número, título curto e estado: **resolvido**, **parcialmente resolvido** ou **pendente**, com uma linha explicando o porquê. Na v1: "Primeira revisão, sem pendências anteriores.">

## Apontamentos

### 1. <título curto>
- **Trecho:** "<citação literal do artigo, para o autor achar no texto>"
- **Seção:** <seção > subseção>
- **Gravidade:** bloqueante | importante | sugestão
- **Problema:** <o que está errado ou falta, e por quê>
- **Correção:** <o que mudar; pode trazer o trecho reescrito, ou "decisão do autor" se não puder ser aplicada sem ele>
- **Fonte:** <link, quando houver; "não verificado" quando for o caso>

## Sugestões de tópicos

<Opcional: algo extra que acrescentaria ao artigo, descrito como tema, não como texto pronto.>

## Fontes para estudar

<Opcional: lista consolidada das fontes citadas e de leituras de apoio.>

## Checklist de publicação

- [ ] Nenhum apontamento bloqueante aberto (<quantos e quais números>)
- [ ] Título e descrição preenchidos (descrição até ~160 caracteres)
- [ ] Seção `## Fontes` no fim, com 4 a 10 itens (mais até 2 livros)
- [ ] `scripts/checagens.py` e `scripts/verificar.py` sem erros
- [ ] <itens específicos deste artigo>
```

Gravidade:

- **bloqueante:** erro conceitual ou factual, afirmação falsa, seção prometida que não existe. Impede `pronto`.
- **importante:** prejudica a compreensão ou a coerência, mas o texto não está errado.
- **sugestão:** melhoria de estilo, ritmo ou conteúdo opcional.

O artigo só pode ir para `pronto` sem nenhum apontamento `bloqueante` aberto.

## Ao terminar

1. Se ainda houver apontamento aplicado nesta rodada, rode uma nova revisão (vN+1). Pare quando uma revisão sair sem apontamentos, ou quando só sobrarem itens de "decisão do autor".
2. Convenções novas que o artigo fixou (notação, termo, regra de rigor) entram no `guia-de-estilo.md` com a revisão de origem. Se a convenção contradiz algo já registrado, pergunte ao autor antes.
3. Mostre um resumo curto: quantas rodadas, apontamentos por gravidade, o que ficou para decisão do autor e os caminhos dos arquivos.
