"""Algoritmo 2: Calculadora Simples
Menu com operações básicas (+, -, *, /) e validação de divisão por zero.
Curso: Aula 47 - Parte 3
"""


def somar(a: float, b: float) -> float:
    return a + b


def subtrair(a: float, b: float) -> float:
    return a - b


def multiplicar(a: float, b: float) -> float:
    return a * b


def dividir(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Divisão por zero não é permitida")
    return a / b


def menu():
    print("\n=== Calculadora Simples ===")
    print("1. Soma (+)")
    print("2. Subtração (-)")
    print("3. Multiplicação (*)")
    print("4. Divisão (/)")
    print("5. Sair")


def obter_numeros():
    while True:
        try:
            a = float(input("Primeiro número: "))
            b = float(input("Segundo número: "))
            return a, b
        except ValueError:
            print("Entrada inválida. Digite números válidos.")


def main():
    operacoes = {
        "1": ("Soma", somar, "+"),
        "2": ("Subtração", subtrair, "-"),
        "3": ("Multiplicação", multiplicar, "*"),
        "4": ("Divisão", dividir, "/"),
    }

    while True:
        menu()
        opcao = input("Escolha uma opção (1-5): ")

        if opcao == "5":
            print("Encerrando calculadora...")
            break

        if opcao not in operacoes:
            print("Opção inválida. Tente novamente.")
            continue

        nome, func, simbolo = operacoes[opcao]
        a, b = obter_numeros()

        try:
            resultado = func(a, b)
            print(f"Resultado: {a} {simbolo} {b} = {resultado}")
        except ValueError as e:
            print(f"Erro: {e}")


if __name__ == "__main__":
    main()