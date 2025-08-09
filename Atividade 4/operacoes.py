# Calculadora com operações matemáticas

def calculadora():

    try:

        primeiro = float(input("Digite o primeiro número: "))
        segundo = float(input("Digite o segundo número: "))
        operacao = input("Digite uma operção (+, -, /, *): ")

        if operacao == "+":
            print(primeiro + segundo)
        elif operacao == "-":
            print(primeiro - segundo)
        elif operacao == "/":
            print(primeiro / segundo)
        elif operacao == "*":
            print(primeiro * segundo)
        else:
            print("Operação inválida!")

    except ValueError:
        print("Digite apenas números")
    except ZeroDivisionError:
        print("Não é possível dividir por 0")

calculadora()