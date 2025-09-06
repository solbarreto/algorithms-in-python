# Faça um Programa que peça a temperatura em graus Celsius, transforme e mostre em graus Farenheit.

tempC = float(input('Informe a temperatura em graus Celcius: '))

tempF = (tempC * 1.8) + 32

print(f'{tempC}°C equivale a {tempF:.2f}°F em graus Farenheit.')
