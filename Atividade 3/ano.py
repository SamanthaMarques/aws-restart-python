# Verificador de ano bissexto

while True:
    entrada = input("Digite um ano: ")
    if entrada.isdigit():
        ano = int(entrada)
        break
    else:
        print("Digite um número válido.")

if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
    print(f"O ano {ano} é bissexto.")
else:
    print(f"O ano {ano} não é bissexto.")
