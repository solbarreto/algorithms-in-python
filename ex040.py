print('<CALCULADORA>')

num1 = float(input('Informe o 1º número: '))
num2 = float(input('Informe o 2º número: '))

print('''\nOPERAÇÕES DISPONÍVEIS:
-> Soma
-> Subtração
-> Multiplicação
-> Divisão
-> Potenciação''')

operacao = str(input('\nInforme a operação desejada: ')).strip().upper()

if operacao == 'SOMA':
  resultado = num1 + num2
elif operacao == 'SUBTRAÇÃO' or operacao == 'SUBTRAÇAO':
  resultado = num1 - num2
elif operacao == 'MULTIPLICAÇÃO' or operacao == 'MULTIPLICAÇAO':
  resultado = num1 * num2
elif operacao == 'DIVISÃO' or operacao == 'DIVISÃO':
  resultado = num1 / num2
elif operacao == 'POTENCIAÇÃO' or operacao == 'POTENCIAÇAO':
  resultado = num1 ** num2
else:
  print('Operação inválida. Tente novamente.')

print(f'Resultado da {operacao.lower()}: {resultado}')

if resultado % 2 == 0:
  print('-> É par.')
else:
  print('-> É ímpar.')

if resultado == 0:
  print('-> É neutro.')
elif resultado > 0:
  print('-> É positivo.')
else:
   ('-> É negativo.')

if num % 1 == 0:
  print('-> É inteiro.')
else:
  print('-> É decimal.')
