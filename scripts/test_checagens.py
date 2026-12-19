"""Testes do checagens.py: um caso que passa e um que falha para cada checagem."""

import tempfile
import unittest
from pathlib import Path

import checagens

ARTIGO = """---
titulo: "Título"
slug: {slug}
descricao: "Descrição."
serie: {serie}
ordem: {ordem}
tags: [matemática]
requisitos: {requisitos}
data: "{data}"
status: {status}
---

{corpo}

## Fontes

- [Fonte](https://exemplo.org/a): o que sustenta.
"""

SERIE = """# Série

| Ordem | Artigo | Pasta |
|-------|--------|-------|
| 1 | Um | `_2026/um` |
| 2 | Dois | `_2026/dois` |
"""


class Base(unittest.TestCase):
    def setUp(self):
        temporaria = tempfile.TemporaryDirectory()
        self.addCleanup(temporaria.cleanup)
        self.raiz = Path(temporaria.name).resolve()
        (self.raiz / "series").mkdir()
        self.serie(SERIE)
        self.criar("um", ordem=1, slug="um")

    def serie(self, texto):
        (self.raiz / "series" / "matematica-basica.md").write_text(texto, encoding="utf-8")

    def criar(self, nome, texto=None, **campos):
        valores = dict(slug=nome, serie="matematica-basica", ordem=2, data="2026-12-19", status="pronto", corpo="Texto.", requisitos="[]")
        valores.update(campos)
        pasta = self.raiz / "_2026" / nome
        (pasta / "imagens").mkdir(parents=True, exist_ok=True)
        (pasta / "imagens" / "figura.svg").write_bytes(b"<svg/>")
        (pasta / "artigo.md").write_text(texto or ARTIGO.format(**valores), encoding="utf-8")
        return pasta / "artigo.md"

    def checar(self, corpo="Texto.", **campos):
        return checagens.checar(self.criar("dois", corpo=corpo, **campos))

    def passa(self, corpo="Texto.", **campos):
        with self.subTest(corpo=corpo, **campos):
            self.assertEqual(self.checar(corpo, **campos)[0], [])

    def falha(self, trecho, corpo="Texto.", **campos):
        with self.subTest(corpo=corpo, **campos):
            erros = self.checar(corpo, **campos)[0]
            self.assertTrue(any(trecho in e for e in erros), erros)


class TesteRequisitos(Base):
    def test_requisito_publicado_antes(self):
        self.criar("um", ordem=1, slug="um", data="2026-12-01")
        self.passa(requisitos="[um]")

    def test_formato(self):
        self.falha("formato de lista", requisitos="um")

    def test_slug_inexistente(self):
        self.falha("não existe", requisitos="[nada]")

    def test_proprio_artigo(self):
        self.falha("próprios requisitos", requisitos="[dois]")

    def test_data_posterior(self):
        self.criar("um", ordem=1, slug="um", data="2026-12-20")
        self.falha("depois deste artigo", requisitos="[um]")

    def test_mesmo_dia_e_so_aviso(self):
        erros, avisos, _ = self.checar(requisitos="[um]")
        self.assertEqual(erros, [])
        self.assertTrue(any("mesmo dia" in a for a in avisos), avisos)


class TesteImagens(Base):
    def test_texto_alternativo(self):
        self.passa("![Figura](imagens/figura.svg)")
        self.passa('<img alt="Figura" src="imagens/figura.svg">')
        self.falha("texto alternativo", "![](imagens/figura.svg)")
        self.falha("texto alternativo", '<img src="imagens/figura.svg">')
        self.falha("texto alternativo", '<img alt="" src="imagens/figura.svg">')


class TesteLinks(Base):
    def test_formato(self):
        self.passa("[a](https://exemplo.org/x_(y)) e [b](#resumo) e [c](imagens/figura.svg)")
        self.passa("> Ver [a](/articles/um) e [o $x$](/articles/dois#fim).")
        self.passa("[Euclides](http://aleph0.clarku.edu/~djoyce/x.html)")
        self.passa("`[a]()` e $[0, 1](x)$")
        self.falha("link vazio", "[a]()")
        self.falha("link sem https", "> [a](http://exemplo.org)")
        self.falha("link sem https", "<http://exemplo.org>")
        self.falha("link quebrado", "[a](../nada/artigo.md)")
        self.falha("link quebrado", "[a](exemplo.org)")
        self.falha("link quebrado", "[a](/sobre)")

    def test_artigo_que_nao_existe(self):
        self.falha("não existe no repositório", "[a](/articles/tres)")


class TesteSerie(Base):
    def test_arquivo_da_serie(self):
        self.passa()
        self.falha("sem arquivo series/outra.md", serie="outra")

    def test_ordem_e_pasta_batem_com_a_tabela(self):
        self.falha("ordem 3 no frontmatter e 2 na tabela", ordem=3)
        self.serie(SERIE.replace("`_2026/dois`", "`_2026/outra`"))
        self.falha("não está na tabela")

    def test_ordem_repetida(self):
        self.falha("ordem 1 repetida em _2026/um/artigo.md", ordem=1)
        self.serie(SERIE + "| 2 | Três | `_2026/tres` |\n")
        self.falha("ordem 2 também é de _2026/tres")


class TesteFontesEData(Base):
    def test_fontes(self):
        for corpo_fontes, erro in (("", "sem a seção"), ("## Fontes\n\n## Outra\n\ntexto", "vazia")):
            texto = ARTIGO.split("## Fontes")[0] + corpo_fontes
            valores = dict(slug="dois", serie="matematica-basica", ordem=2, data="2026-12-19", corpo="Texto.", requisitos="[]")
            caminho = self.criar("dois", texto=texto.format(status="pronto", **valores))
            self.assertTrue(any(erro in e for e in checagens.checar(caminho)[0]))
            caminho = self.criar("dois", texto=texto.format(status="rascunho", **valores))
            self.assertEqual(checagens.checar(caminho)[0], [])
        self.passa()

    def test_data(self):
        for data in ("2026-12-19", "2026-12-19T09:00", "2026-12-19 09:00:00", "2026-12-19T09:00:00-03:00"):
            self.passa(data=data)
        for data in ("19/12/2026", "2026-02-30", "2026-12-19 cedo", "20261219"):
            self.falha("inválida", data=data)


class TesteMilhar(Base):
    def test_formula(self):
        self.passa("$16\\,777\\,216$ e $3{,}141$ e $0{,}000\\,52$")
        self.passa("A saída é `19.502`.\n\n```\n>>> 19.502\n```")
        self.falha("milhar com ponto em fórmula: 16.777.216", "São $16.777.216$ cores.")
        self.falha("linha 14: milhar", "$$\nx = 1.000\n$$")


class TesteAvisos(Base):
    def avisos(self, corpo, **campos):
        return self.checar(corpo, **campos)[1]

    def test_tamanho(self):
        self.assertEqual(self.avisos("palavra " * 2500), [])
        self.assertIn("palavras de prosa", self.avisos("palavra " * 100)[0])
        self.assertIn("palavras de prosa", self.avisos("palavra " * 3600)[0])
        self.assertEqual(self.avisos("palavra", status="rascunho"), [])

    def test_contagem_de_prosa(self):
        corpo = """## Um título

Uma $a + b$ frase com [um link](https://exemplo.org/x), e só.

$$
x = 1
$$

```python
codigo = 1
```

| a | b |
|---|---|

## Exercícios

1. Não conta."""
        self.assertEqual(self.checar(corpo)[2]["palavras"], 10)

    def test_artigo_vizinho_sem_link(self):
        def vizinhos(corpo):
            return [a for a in self.avisos(corpo, status="rascunho") if "sem link" in a]

        self.assertEqual(vizinhos("No [próximo artigo](/articles/um), mais."), [])
        self.assertEqual(vizinhos("No próximo artigo, sobre\n[somas](/articles/um), mais."), [])
        self.assertEqual(len(vizinhos("No próximo artigo, mais. [Um](/articles/um).")), 1)
        self.assertEqual(len(vizinhos("> Como no artigo anterior.")), 1)


class TesteLetras(Base):
    def figura(self, conteudo, viewbox="0 0 480 100", nome="figura"):
        pasta = self.criar("dois", corpo=f"![Figura](imagens/{nome}.svg)").parent
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}">{conteudo}</svg>'
        (pasta / "imagens" / f"{nome}.svg").write_text(svg, encoding="utf-8")
        return [e for e in checagens.checar(pasta / "artigo.md")[0] if "letra" in e]

    def test_tamanho_da_letra_no_celular(self):
        self.assertEqual(self.figura('<text font-size="15">a</text>'), [])
        self.assertEqual(self.figura("<rect/>", viewbox="0 0 2000 100"), [])
        self.assertEqual(self.figura("<text>a</text>"), [])  # sem font-size vale 16
        self.assertIn("10.5 px", self.figura('<text font-size="14">a</text>')[0])
        self.assertTrue(self.figura('<g font-size="14"><text>a</text></g>'))  # herdado
        self.assertTrue(self.figura('<text style="font-size: 14px">a</text>'))
        self.assertTrue(self.figura('<text font-size="20">10<tspan font-size="11">5</tspan></text>'))
        self.assertTrue(self.figura("<text>a</text>", viewbox="0 0 960 100"))
        self.assertEqual(self.figura('<text font-size="4">a</text>', nome="capa"), [])

    def test_svg_que_nao_da_para_medir(self):
        self.assertIn("não deu para medir", self.figura("<text>a</text>", viewbox="")[0])
        self.assertIn("não deu para medir", self.figura("<text>a")[0])


if __name__ == "__main__":
    unittest.main()
