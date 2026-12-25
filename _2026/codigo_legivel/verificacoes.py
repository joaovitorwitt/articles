"""Refaz as contas e confere os exemplos do artigo 'Código que se explica sozinho'."""

import doctest
import types


def total_do_pedido(itens, desconto_percentual):
    total = sum(preco * quantidade for preco, quantidade in itens)
    return total * (1 - desconto_percentual / 100)


def total_ruim(l, p):
    r = 0
    for x in l:
        r += x[0] * x[1]
    return r * (1 - p / 100)


def test_renomear_nao_muda_a_conta():
    itens = [(50, 2), (20, 1)]
    for p in (0, 10, 100):
        assert total_ruim(itens, p) == total_do_pedido(itens, p)
    assert total_do_pedido(itens, 0) == 120
    assert total_do_pedido(itens, 10) == 108.0
    assert total_do_pedido([(50, 2)], 100) == 0


def test_frete():
    def frete(v):
        return 15 if v < 100 else 0
    assert frete(80) == 15 and frete(100) == 0


def test_exercicio_1_aprovados():
    def quantidade_de_aprovados(notas):
        aprovados = 0
        for nota in notas:
            if nota >= 6:
                aprovados += 1
        return aprovados
    assert quantidade_de_aprovados([5, 6, 7.5, 3, 10]) == 3


def test_exercicio_5_desconto():
    def desconto(preco, percentual):
        """Devolva o preço depois do desconto.

        >>> desconto(200, 25)
        150.0
        >>> desconto(80, 0)
        80.0
        """
        return preco * (1 - percentual / 100)
    assert 200 * (1 - 25 / 100) == 200 * 0.75 == 150
    # o doctest do texto passa de fato
    mod = types.SimpleNamespace(desconto=desconto)
    res = doctest.run_docstring_examples
    finder = doctest.DocTestFinder()
    runner = doctest.DocTestRunner()
    for t in finder.find(desconto, "desconto", globs={"desconto": desconto}):
        runner.run(t)
    assert runner.failures == 0 and runner.tries == 2


def test_docstring_da_funcao_do_texto():
    def total(itens, desconto_percentual):
        """Calcule o total do pedido, já com o desconto.

        >>> total([(50, 2), (20, 1)], 0)
        120.0
        >>> total([(50, 2), (20, 1)], 10)
        108.0
        """
        t = sum(preco * quantidade for preco, quantidade in itens)
        return t * (1 - desconto_percentual / 100)
    runner = doctest.DocTestRunner()
    for t in doctest.DocTestFinder().find(total, "total", globs={"total": total}):
        runner.run(t)
    assert runner.failures == 0 and runner.tries == 2
    assert total.__doc__.splitlines()[0] == "Calcule o total do pedido, já com o desconto."
