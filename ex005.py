# QUESTÃO 5
# Faça um Programa que peça o raio de um círculo, calcule e mostre sua área.

import math

raio = float(input('Informe o raio: '))
area = math.pi * math.pow(raio, 2) # area = pi * (raio ** 2)

print(area)
print('{:.3f}'.format(area))
