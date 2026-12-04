print("1 - Fahrenheit para Celsius")
print("2 - Celsius para Fahrenheit")

opcao = int(input("Digite 1 ou 2: "))
valor = float(input("Digite a temperatura: "))

resultados = [((valor - 32) * 5) / 9, (valor * 9) / 5 + 32]
unidades = ["°C", "°F"]

print(f"Resultado: {resultados[opcao - 1]:.2f} {unidades[opcao - 1]}")