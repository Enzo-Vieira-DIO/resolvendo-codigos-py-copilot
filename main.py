#!/usr/bin/env python3
"""Ponto de entrada principal - Executa todos os algoritmos do projeto."""

import sys
import os

# Adiciona pasta algorithms ao path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "algorithms"))


def main():
    print("=" * 50)
    print("  RESOLVENDO CÓDIGOS EM PYTHON COM GITHUB COPILOT")
    print("  Desafio DIO - Formação GitHub Certification")
    print("=" * 50)

    algoritmos = [
        ("1", "Verificação de Número Primo", "01_eh_primo"),
        ("2", "Calculadora Simples", "02_calculadora"),
        ("3", "Concatenação e Repetição", "03_concat_repet"),
        ("4", "Fatorial (Extra)", "04_fatorial"),
        ("5", "Verificador de Palíndromo (Extra)", "05_palindromo"),
    ]

    while True:
        print("\n--- MENU PRINCIPAL ---")
        for num, nome, _ in algoritmos:
            print(f"{num}. {nome}")
        print("0. Sair")

        escolha = input("\nEscolha um algoritmo (0-5): ").strip()

        if escolha == "0":
            print("\nObrigado por usar! Até mais! 👋")
            break

        # Encontra o módulo correspondente
        modulo_nome = None
        for num, _, mod in algoritmos:
            if num == escolha:
                modulo_nome = mod
                break

        if not modulo_nome:
            print("Opção inválida. Tente novamente.")
            continue

        try:
            modulo = __import__(modulo_nome)
            if hasattr(modulo, "main"):
                modulo.main()
            else:
                print(f"Módulo {modulo_nome} não possui função main()")
        except ImportError as e:
            print(f"Erro ao importar {modulo_nome}: {e}")
        except Exception as e:
            print(f"Erro ao executar: {e}")


if __name__ == "__main__":
    main()