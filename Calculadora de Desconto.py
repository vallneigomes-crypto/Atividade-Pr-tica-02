print("***Calculadora de desconto***")
produto = input("Digite o nome do produto: ")
preco = float(input("Digite o preço original (R$): "))
desconto_percentual = float(input("Digite o desconto (%): "))

valor_desconto = preco * (desconto_percentual / 100)
preco_final = preco - valor_desconto

print("Produto:", produto)
print("Preço original: R$", preco)
print("Desconto:", desconto_percentual, "%")
print("Valor do desconto: R$", round(valor_desconto, 2))
print("Preço final: R$", round(preco_final, 2))
