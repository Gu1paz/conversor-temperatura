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
print("11 - Celsius para Newton")
print("12 - Delisle para Celsius")
print("13 - Celsius para Réaumer")
print("14 - Réaumer para Celsius")
print("15 - Celsius para Rankine")
print("16 - Rankine para Celsius")

opcao = int(input("Digite 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15 ou 16: "))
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
    valor *(100/33),
    (100 - valor)* 1.5,
    100 - (valor * 2/3),
    valor *0.8,
    valor * 1.25,
    (valor * 9/5) + 491.67,
    (valor - 491.67) * 5/9
]
unidades = ["°C", "°F", "K", "°C", "K", "°F", "RØ", "°C", "N", "°C", "N", "°C", "Ré", "°C", "°R", "°C"]

print(f"Resultado: {resultados[opcao - 1]:.2f} {unidades[opcao - 1]}")