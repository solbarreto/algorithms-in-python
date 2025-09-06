exp = sinal = 1
arctan = 0
x = float(input('Insire o valor de x: '))

for i in range(50):
  arctan += sinal * ((x ** exp) / exp)
  exp += 2
  sinal *= -1

print(arctan)
