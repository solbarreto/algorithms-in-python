print('''CAIXA ELETRÔNICO
NOTAS DISPONÍVEIS: 1, 5, 10, 50 e 100''')

valorSaque = int(input('Informe o valor do saque: R$ '))

if valorSaque < 10 or valorSaque > 600:
  print('Valor inválido! O saque deve ser entre R$10 e R$600.')
else:
  nota100 = valorSaque //100
  valorSaque %= 100

  nota50 = valorSaque // 50
  valorSaque %= 50

  nota10 = valorSaque // 10
  valorSaque %= 10

  nota5 = valorSaque // 5
  valorSaque %= 5

  nota1 = valorSaque

  print('\nNOTAS FORNECIDAS: ')
  if nota100 > 0:
    print(f'-> {nota100} notas de R$100')
  if nota50 > 0:
    print(f'-> {nota50} notas de R$50')
  if nota10 > 0:
    print(f'-> {nota10} notas de R$10')
  if nota5 > 0:
    print(f'-> {nota5} notas de R$5')
  if nota1 > 0:
    print(f'-> {nota1} notas de R$1')
