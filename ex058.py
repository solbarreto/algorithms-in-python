num1 = int(input('Digite o primeiro número inteiro: '))
num2 = int(input('Digite o segundo número inteiro: '))

print(f'\nOs números que estão entre {num1} e {num2} são:')

for i in range(num1+1, num2):
  print(i)
