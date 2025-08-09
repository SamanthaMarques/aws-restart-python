# Verificação de senha forte

import string

while True:
    senha = input("Digite uma senha ou 'sair' para terminar: ")

    if senha.lower() == "sair":
        break

    if len(senha) < 8:
        print("Sua senha deve ter pelo menos 8 caracteres.")
        continue

    if not any(char.islower() for char in senha):
        print("A senha deve conter pelo menos uma letra minúscula.")
        continue

    if not any(char.isupper() for char in senha):
        print("A senha deve conter pelo menos uma letra maiúscula.")
        continue

    if not any(char.isdigit() for char in senha):
        print("A senha deve conter pelo menos um número.")
        continue

    if not any(char in string.punctuation for char in senha):
        print("A senha deve conter pelo menos um caractere especial.")
        continue

    print("Senha forte!")
    break

print("Acabou")