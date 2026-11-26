"""Algoritmo 3: Concatenação e Repetição de Strings
Combina concatenação de dados do usuário e repetição de texto.
Curso: Aula 46 - Parte 2 (concat_dados.py + repet_txt.py)
"""


def concatenar_dados():
    """Solicita dois dados do usuário e concatena em uma string."""
    print("\n--- Concatenação de Dados ---")
    dado1 = input("Digite o primeiro dado: ")
    dado2 = input("Digite o segundo dado: ")
    resultado = f"{dado1}{dado2}"
    print(f"Resultado concatenado: {resultado}")
    return resultado


def repetir_texto():
    """Solicita um texto e número de repetições, retorna texto repetido."""
    print("\n--- Repetição de Texto ---")
    texto = input("Digite um texto: ")
    while True:
        try:
            n = int(input("Número de repetições: "))
            if n < 0:
                print("Digite um número positivo.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")

    resultado = texto * n
    print(f"Resultado: {resultado}")
    return resultado


def main():
    print("=== Concatenação e Repetição ===")
    print("1. Concatenar dois dados")
    print("2. Repetir texto N vezes")
    print("3. Fazer ambos")
    print("4. Sair")

    while True:
        opcao = input("\nEscolha uma opção (1-4): ")

        if opcao == "1":
            concatenar_dados()
        elif opcao == "2":
            repetir_texto()
        elif opcao == "3":
            concatenar_dados()
            repetir_texto()
        elif opcao == "4":
            print("Encerrando...")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()