# Senha aleatória

import random
import string

def senha(value):
    if value <= 0:
        return "Digite um número positivo"

    caracteres = string.printable.strip()
    senha = ''.join(random.choice(caracteres) for _ in range(value))
    return senha

try:
    caracteres = int(input("Digite o tamanho da senha que deseja em números: "))
    nova_senha = senha(caracteres)
    print("Senha gerada:", nova_senha)
except ValueError:
    print("Por favor, digite um número inteiro válido.")