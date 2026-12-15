import re


def contar_frequencia(texto: str) -> dict[str, int]:
    """Conta palavras sem diferenciar caixa e usando pontuação como separador.

    Args:
        texto: String a analisar. Dígitos e sublinhados fazem parte das palavras,
            conforme a definição de ``\\w`` do Python.

    Returns:
        Frequências das palavras normalizadas, ou um dicionário vazio se não
        houver palavras.

    Raises:
        TypeError: Se ``texto`` não for uma string.

    Complexidade:
        Tempo: O(n), para n caracteres no texto.
        Espaço: O(n) no pior caso, considerando a cópia normalizada e o
            dicionário de frequências.
    """
    if not isinstance(texto, str):
        raise TypeError("texto deve ser uma string")

    frequencias: dict[str, int] = {}
    for correspondencia in re.finditer(r"\w+", texto.casefold()):
        palavra = correspondencia.group(0)
        frequencias[palavra] = frequencias.get(palavra, 0) + 1

    return frequencias
