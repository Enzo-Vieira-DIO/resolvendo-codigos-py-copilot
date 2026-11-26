"""Algoritmo 1: Verificação de Número Primo
Verifica se um número é primo usando loop até a raiz quadrada.
Curso: Aula 46 - Parte 1
"""


def eh_primo(n: int) -> bool:
    """Retorna True se n for primo, False caso contrário."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


if __name__ == "__main__":
    try:
        num = int(input("Digite um número: "))
        if eh_primo(num):
            print(f"{num} é primo")
        else:
            print(f"{num} não é primo")
    except ValueError:
        print("Entrada inválida. Digite um número inteiro.")