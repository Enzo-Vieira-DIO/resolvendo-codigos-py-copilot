"""Algoritmo 4: Cálculo de Fatorial (Extra)
Calcula o fatorial de um número inteiro não-negativo.
Algoritmo próprio - não faz parte do curso original.
"""


def fatorial_iterativo(n: int) -> int:
    """Calcula fatorial de forma iterativa."""
    if n < 0:
        raise ValueError("Fatorial não definido para números negativos")
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado


def fatorial_recursivo(n: int) -> int:
    """Calcula fatorial de forma recursiva."""
    if n < 0:
        raise ValueError("Fatorial não definido para números negativos")
    if n <= 1:
        return 1
    return n * fatorial_recursivo(n - 1)


def main():
    print("=== Calculadora de Fatorial ===")
    print("1. Iterativo")
    print("2. Recursivo")
    print("3. Comparar ambos")
    print("4. Sair")

    while True:
        opcao = input("\nEscolha uma opção (1-4): ")

        if opcao == "4":
            print("Encerrando...")
            break

        if opcao not in ("1", "2", "3"):
            print("Opção inválida. Tente novamente.")
            continue

        try:
            n = int(input("Digite um número inteiro não-negativo: "))
            if n < 0:
                print("Número deve ser não-negativo.")
                continue
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")
            continue

        if opcao == "1":
            print(f"{n}! = {fatorial_iterativo(n)} (iterativo)")
        elif opcao == "2":
            print(f"{n}! = {fatorial_recursivo(n)} (recursivo)")
        elif opcao == "3":
            import time

            inicio = time.perf_counter()
            res_iter = fatorial_iterativo(n)
            t_iter = time.perf_counter() - inicio

            inicio = time.perf_counter()
            res_rec = fatorial_recursivo(n)
            t_rec = time.perf_counter() - inicio

            print(f"Iterativo: {res_iter} ({t_iter:.6f}s)")
            print(f"Recursivo: {res_rec} ({t_rec:.6f}s)")


if __name__ == "__main__":
    main()