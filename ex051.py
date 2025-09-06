numA = int(input('Informe o valor da base (A): '))
numB = int(input('Informe o valor do expoente (B): '))

resultado = 1

for i in range(numB):
  resultado *= numA
print(resultado)
