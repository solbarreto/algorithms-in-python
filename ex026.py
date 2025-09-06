num1 = float(input('Digite o 1º número: '))
num2 = float(input('Digite o 2º número: '))
num3 = float(input('Digite o 3º número: '))

if num1 >= num2 and num1 >= num3:
  print(f'O maior número digitado foi {num1}')
elif num2 >= num1 and num2 >= num3:
  print(f'O maior número digitado foi {num2}')
elif num3 >= num1 and num3 >= num2:
  print(f'O maior número digitado foi {num3}')
