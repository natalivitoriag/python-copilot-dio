# Decisões com GitHub Copilot

- **Objetivo do prompt:** Revisar a contagem de frequência de palavras, procurando bugs, casos de borda e complexidade desnecessária.
- **Sugestão inicial do Copilot:** Trocar a substituição da pontuação seguida de `split()` por `re.finditer(r"\w+", texto.casefold())` para contar diretamente as sequências de caracteres de palavra.
- **Ajuste/correção:** A implementação foi simplificada para remover a string intermediária, mantendo a validação de tipo, a normalização com `casefold()` e a mesma regra de separação.
- **Motivo da decisão:** Evitar trabalho e alocação intermediários sem alterar o comportamento. Ficou registrado que `\w` inclui dígitos e `_`, enquanto hífens e apóstrofos separam palavras; normalização Unicode adicional foi deixada de fora por mudar a regra atual.
