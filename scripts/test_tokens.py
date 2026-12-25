import json

import tokens


def linha(id_, saida, lado=False, **uso):
    base = {"input_tokens": 0, "output_tokens": saida}
    base.update(uso)
    return json.dumps({"isSidechain": lado, "message": {"id": id_, "usage": base}})


def test_conta_cada_resposta_uma_vez_e_separa_subagentes():
    linhas = [
        linha("a", 10, cache_read_input_tokens=1000),
        linha("a", 20, cache_read_input_tokens=1000),  # repetida, vale a de maior saída
        linha("b", 1, lado=True, input_tokens=100),
        "não é json",
    ]
    r = tokens.medir(linhas)
    assert r["principal"] == (1, round(100 + 5 * 20))
    assert r["subagentes"] == (1, 105)


def test_cache_de_uma_hora_vale_o_dobro():
    uso = {"cache_creation": {"ephemeral_1h_input_tokens": 10, "ephemeral_5m_input_tokens": 8}}
    assert tokens.equivalentes(uso) == 20 + 10
    assert tokens.equivalentes({"cache_creation_input_tokens": 8}) == 10
