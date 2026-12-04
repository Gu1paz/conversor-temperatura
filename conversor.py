print("1 - Fahrenheit para Celsius")
print("2 - Celsius para Fahrenheit")
print("3 - Celsius para Kelvin")
print("4 - Kelvin para Celsius")
print("5 - Fahrenheit para Kelvin")
print("6 - Kelvin para Fahrenheit")

opcao = int(input("Digite 1, 2, 3, 4, 5 ou 6: "))
valor = float(input("Digite a temperatura: "))

resultados = [
    ((valor - 32) * 5) / 9,
    (valor * 9) / 5 + 32,
    valor + 273.15,
    valor - 273.15,
    (valor -32) *5/9 + 32,
    (valor - 273.15) *9/5 + 32
]
unidades = ["°C", "°F", "K", "°C", "K", "°F"]

print(f"Resultado: {resultados[opcao - 1]:.2f} {unidades[opcao - 1]}")