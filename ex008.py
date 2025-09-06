# Faça um Programa que peça a temperatura em graus Farenheit, transforme e mostre a temperatura em graus Celsius. C = (5 * (F-32) / 9).

tempF = float(input('Informe a temperatura em graus Farenheit: '))

tempC = (5 * (tempF - 32) / 9)

print(f'{tempF}°F é equivalente a {tempC:.2f}°C em graus Celcius.')
