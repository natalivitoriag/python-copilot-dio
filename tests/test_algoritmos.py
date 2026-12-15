import pytest

from src.algoritmos import contar_frequencia


@pytest.mark.parametrize(
    ("texto", "esperado"),
    [
        ("Olá, mundo! Olá.", {"olá": 2, "mundo": 1}),
        ("Python PYTHON python", {"python": 3}),
        ("  um\tdois\num  ", {"um": 2, "dois": 1}),
        ("fim-meio", {"fim": 1, "meio": 1}),
        ("", {}),
        (" \t\n ", {}),
        ("...!!!", {}),
        ("item_2 item_2", {"item_2": 2}),
    ],
)
def test_contar_frequencia(texto: str, esperado: dict[str, int]) -> None:
    assert contar_frequencia(texto) == esperado


@pytest.mark.parametrize(
    "entrada",
    [None, 42, 3.14, b"texto", ["texto"], {"texto": 1}],
)
def test_contar_frequencia_rejeita_entrada_que_nao_seja_string(
    entrada: object,
) -> None:
    with pytest.raises(TypeError, match="texto deve ser uma string"):
        contar_frequencia(entrada)  # type: ignore[arg-type]
