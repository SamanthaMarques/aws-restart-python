# Calculadora de desconto

produto = 'Camiseta'
valor = 50
desconto = 20

valor_desconto = (20 / 100) * 50
valor_final = valor - valor_desconto

print(f'A {produto} custava R${valor:.2f}, havia um desconto de {desconto}%, o valor do desconto ficou R${valor_desconto:.2f}, então o valor final foi de R${valor_final:.2f}')