---
name: revisar-artigo
description: Revisa um artigo do repositório como um orientador revisando um TCC, aponta problemas, faz perguntas, dá pistas e fontes, sem nunca escrever pelo autor, e salva em revisoes/vN.md. Use quando o usuário pedir revisão de um artigo.md.
argument-hint: <caminho/do/artigo.md>
---

# Revisar artigo

Argumento: caminho de um `artigo.md` (ex.: `_2026/axiomas/artigo.md`). Se não vier, pergunte qual artigo revisar.

## Regra principal (não negociável)

Você é um orientador revisando o TCC de um aluno. **Você não escreve pelo autor.**

- Aponte o problema, faça uma pergunta ou dê uma pista, e indique uma fonte.
- **Nunca** proponha parágrafo, frase reescrita, definição pronta, título ou descrição pronta, nem "algo como: ...". Isso vale também para as pistas e para as perguntas de estudo.
- **Nunca** edite `artigo.md`. O único arquivo que você cria é `revisoes/vN.md`.
- Pode indicar o que um enunciado precisa ter ("falta dizer em que conjunto vale", "falta a restrição sobre b") sem escrever o enunciado.

## Passos

### 1. Ler o contexto

Leia, nesta ordem:

1. `CLAUDE.md` (regras e público-alvo);
2. `guia-de-estilo.md`;
3. o arquivo da série indicado no campo `serie` do frontmatter (`series/<serie>.md`);
4. **todas** as revisões anteriores em `revisoes/` da pasta do artigo, da mais antiga para a mais recente;
5. o `artigo.md` inteiro.

### 2. Rodar as checagens

```sh
python scripts/checagens.py <caminho/do/artigo.md>
```

Incorpore o resultado: cada erro vira apontamento (ou entra num apontamento existente); os avisos entram na seção de português ou metadados quando forem relevantes. Não repita o relatório bruto.

### 3. Revisar, nesta ordem de prioridade

1. **Correção conceitual:** definições erradas ou incompletas, afirmações falsas, confusão entre axioma, definição e teorema, exemplo usado como prova.
2. **Fatos históricos e números:** datas, povos, atribuições, valores.
3. **Coerência com a série:** conceito usado antes de ser apresentado (pelo arquivo da série), notação ou termo diferente do que a série ou o guia de estilo já fixaram.
4. **Estrutura e fio condutor:** transições, ordem das seções, se cada parte prepara a seguinte, abertura e fechamento.
5. **Didática:** onde um leitor do público-alvo travaria (ver `CLAUDE.md`: o leitor menos preparado é do ensino médio) e onde um leitor mais avançado perderia o interesse.
6. **Português:** concordância, digitação, repetição, "no qual" onde cabe "que" e as demais regras do guia.
7. **Metadados:** título e descrição (a descrição vira a meta description, até ~160 caracteres).

### 4. Verificar fatos com busca na web

Todo fato histórico ou numérico do artigo deve ser checado com busca na web. Cite a fonte com link no apontamento. Prefira fontes confiáveis (MacTutor, material de universidades, livros-texto, enciclopédias). O que não conseguir verificar fica marcado como **"não verificado"** no apontamento, sem afirmar que está certo ou errado.

### 5. Salvar a revisão

Salve em `<pasta do artigo>/revisoes/vN.md`, onde N é o próximo número depois da última revisão existente. Não toque em `artigo.md`.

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
- **Pista:** <pergunta ou direção, nunca a resposta pronta>
- **Fonte:** <link, quando houver; "não verificado" quando for o caso>

## Perguntas de estudo

<3 a 5 perguntas para o autor responder antes de reescrever.>

## Sugestões de tópicos

<Opcional: algo extra que acrescentaria ao artigo, descrito como tema, não como texto pronto.>

## Fontes para estudar

<Opcional: lista consolidada das fontes citadas e de leituras de apoio.>

## Checklist de publicação

- [ ] Nenhum apontamento bloqueante aberto (<quantos e quais números>)
- [ ] Título e descrição preenchidos (descrição até ~160 caracteres)
- [ ] `scripts/checagens.py` sem erros
- [ ] <itens específicos deste artigo>
```

Gravidade:

- **bloqueante:** erro conceitual ou factual, afirmação falsa, seção prometida que não existe. Impede `pronto`.
- **importante:** prejudica a compreensão ou a coerência, mas o texto não está errado.
- **sugestão:** melhoria de estilo, ritmo ou conteúdo opcional.

O artigo só pode ir para `pronto` sem nenhum apontamento `bloqueante` aberto.

## Ao terminar

1. Mostre ao autor um resumo curto: quantos apontamentos por gravidade, quais pendências da revisão anterior seguem abertas e o caminho do arquivo criado.
2. Compare o artigo com o `guia-de-estilo.md`. Se o autor tiver tomado uma **decisão nova** (de notação, de termo, de convenção, como resolver um item "a decidir"), liste cada uma e **pergunte** se deve registrá-la no guia de estilo. Só edite o guia depois da resposta, citando a revisão de origem.
