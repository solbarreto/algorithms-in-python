print('Digite 10 números:')
numero = float(input('Número 1: '))
maior = menor = numero

for i in range(2, 11):
  numero = float(input(f'Número {i}: '))

  if numero > maior:
    maior = numero
  if numero < menor:
    menor = numero

print(f'\nResultado:\nMaior número: {maior}\nMenor número: {menor}')
