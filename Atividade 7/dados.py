# Escreve dados em CSV

import csv

def escrita_csv(value):

    with open(value, "w", newline= "", encoding="utf-8") as arquivo:
        escrita_csv = csv.writer(arquivo)
        escrita_csv.writerow(["nome", "idade", "cidade"])
        
        for dado in dados:
            escrita_csv.writerow(dado)

    return value

dados = [
    ["Beatriz", 28, "São Paulo"],
    ["Aline", 32, "Tocantins"],
    ["Natalia", 18, "Recife"],
    ["Samantha", 25, "Rio de Janeiro"]
]

nome_arquivo = input("Digite o nome final do arquivo: ").strip().replace(" ", "_")

result = escrita_csv(nome_arquivo)
print(result)