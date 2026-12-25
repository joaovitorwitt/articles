"""Refaz as contas e confere os exemplos do artigo sobre padrões de projeto."""

import doctest


def frete_if(tipo, peso_kg):
    if tipo == "comum":
        return 10 + 2 * peso_kg
    elif tipo == "expresso":
        return 25 + 3 * peso_kg
    elif tipo == "retirada":
        return 0
    raise ValueError(tipo)


def test_frete_a_partir_das_tarifas():
    # tarifa = (valor fixo, valor por quilo), do enunciado do texto
    tarifas = {"comum": (10, 2), "expresso": (25, 3), "retirada": (0, 0)}
    for tipo, (fixo, por_kg) in tarifas.items():
        for peso in (0, 1, 2, 5):
            assert frete_if(tipo, peso) == fixo + por_kg * peso
    assert frete_if("expresso", 2) == 25 + 3 * 2 == 31


def test_economico_de_4_kg():
    # 5 reais fixos mais 1 real por quilo, a partir do enunciado
    assert 5 + 1 * 4 == 9


def test_tres_estrategias_dao_o_mesmo_que_o_if():
    class Comum:
        def calcular(self, p):
            return 10 + 2 * p

    class Expresso:
        def calcular(self, p):
            return 25 + 3 * p

    class Retirada:
        def calcular(self, p):
            return 0

    for tipo, classe in (("comum", Comum), ("expresso", Expresso), ("retirada", Retirada)):
        for peso in (0, 2, 7):
            assert classe().calcular(peso) == frete_if(tipo, peso)


def test_observer_para_no_primeiro_erro():
    chamadas = []

    class Entrega:
        def __init__(self):
            self.estado = "preparando"
            self.assinantes = []

        def mudar_estado(self, novo):
            self.estado = novo
            for avisar in self.assinantes:
                avisar(novo)

    def quebra(estado):
        raise RuntimeError("fora do ar")

    e = Entrega()
    e.assinantes = [quebra, chamadas.append]
    try:
        e.mudar_estado("a caminho")
    except RuntimeError:
        pass
    assert e.estado == "a caminho"
    assert chamadas == []


def test_sorted_key_str_lower():
    assert sorted(["banana", "Abacate", "cereja"], key=str.lower) == ["Abacate", "banana", "cereja"]
    # sem key, a maiúscula vem antes (ordem dos códigos), então o key muda mesmo o critério
    assert sorted(["banana", "Abacate", "cereja"]) == ["Abacate", "banana", "cereja"]
    assert sorted(["banana", "abacate", "Cereja"]) == ["Cereja", "abacate", "banana"]
    assert sorted(["banana", "abacate", "Cereja"], key=str.lower) == ["abacate", "banana", "Cereja"]


def test_contagem_do_exercicio_2():
    contagem = []
    assinantes = [contagem.append]
    for novo in ("a caminho", "entregue", "devolvida"):
        for avisar in assinantes:
            avisar(novo)
    assert len(contagem) == 3


def test_numero_de_padroes_por_grupo():
    # lista das notas de aula da LMU
    criacao = {"Factory Method", "Abstract Factory", "Builder", "Prototype", "Singleton"}
    estruturais = {"Adapter", "Bridge", "Composite", "Decorator", "Facade", "Flyweight", "Proxy"}
    comportamento = {"Interpreter", "Template Method", "Chain of Responsibility", "Command",
                     "Iterator", "Mediator", "Memento", "Observer", "State", "Strategy", "Visitor"}
    assert (len(criacao), len(estruturais), len(comportamento)) == (5, 7, 11)
    assert len(criacao | estruturais | comportamento) == 23
    assert {"Strategy", "Observer"} <= comportamento
