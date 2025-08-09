# Conversor de temperatura

def ler_float(mensagem):
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print("Digite um número válido.")

temperatura = ler_float("Digite a temperatura: ")
origem = input("Digite a unidade de origem (C, F ou K): ").strip().upper()
destino = input("Digite a unidade de destino (C, F ou K): ").strip().upper()

unidades_validas = ['C', 'F', 'K']

if origem not in unidades_validas or destino not in unidades_validas:
    print("As unidades devem ser 'C', 'F' ou 'K'")
else:
    def converter(temp, de, para):
        if de == para:
            return temp

        # Converte para Celsius
        if de == "F":
            temp = (temp - 32) * 5 / 9
        elif de == "K":
            temp = temp - 273.15

        # Converte de Celsius para destino
        if para == "F":
            return temp * 9 / 5 + 32
        elif para == "K":
            return temp + 273.15
        elif para == "C":
            return temp

    resultado = converter(temperatura, origem, destino)
    print(f"{temperatura}°{origem} é igual a {resultado:.2f}°{destino}")

