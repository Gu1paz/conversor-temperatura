print("1 - Fahrenheit para Celsius")
print("2 - Celsius para Fahrenheit")
print("3 - Celsius para Kelvin")
print("4 - Kelvin para Celsius")
print("5 - Fahrenheit para Kelvin")
print("6 - Kelvin para Fahrenheit")
print("7 - Celsius para RØmer")
print("8 - RØmer para Celsius")
print("9 - Celsius para Newton")
print("10 - Newton para Celsius")

opcao = int(input("Digite 1, 2, 3, 4, 5, 6, 7, 8, 9 ou 10:: "))
valor = float(input("Digite a temperatura: "))

resultados = [
    ((valor - 32) * 5) / 9,
    (valor * 9) / 5 + 32,
    valor + 273.15,
    valor - 273.15,
    (valor -32) *5/9 + 32,
    (valor - 273.15) *9/5 + 32,
    (valor *21/40) + 7.5,
    (valor -7.5) *40/21,
    valor *0.33,
    valor *(100/33)
]
unidades = ["°C", "°F", "K", "°C", "K", "°F", "RØ", "°C", "N", "°C"]

print(f"Resultado: {resultados[opcao - 1]:.2f} {unidades[opcao - 1]}")