"""Algoritmo 5: Verificador de Palíndromo (Extra)
Verifica se uma palavra ou frase é um palíndromo.
Algoritmo próprio - não faz parte do curso original.
"""


def eh_palindromo(texto: str, ignorar_espacos: bool = True, ignorar_case: bool = True) -> bool:
    """Verifica se o texto é um palíndromo."""
    processado = texto
    if ignorar_espacos:
        processado = "".join(processado.split())
    if ignorar_case:
        processado = processado.lower()
    return processado == processado[::-1]


def main():
    print("=== Verificador de Palíndromo ===")
    print("Digite 'sair' para encerrar\n")

    while True:
        entrada = input("Digite uma palavra ou frase: ").strip()

        if entrada.lower() == "sair":
            print("Encerrando...")
            break

        if not entrada:
            print("Entrada vazia. Tente novamente.")
            continue

        if eh_palindromo(entrada):
            print(f"✓ '{entrada}' É um palíndromo!")
        else:
            print(f"✗ '{entrada}' NÃO é um palíndromo.")

        # Mostra detalhes
        processado = "".join(entrada.split()).lower()
        print(f"  Processado: '{processado}'")
        print(f"  Invertido:  '{processado[::-1]}'\n")


if __name__ == "__main__":
    main()