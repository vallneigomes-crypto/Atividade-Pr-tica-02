print("***Conversor de moeda***")
valor_reais = float(input("Digite o valor em reais (R$): "))
taxa_dolar = float(input("Digite a taxa do dólar (R$): "))
taxa_euro = float(input("Digite a taxa do euro (R$): "))

valor_dolar = valor_reais / taxa_dolar
valor_euro = valor_reais / taxa_euro

print("Valor em dólares: $", round(valor_dolar, 2))
print("Valor em euros: €", round(valor_euro, 2))
