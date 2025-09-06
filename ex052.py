h = 0
n = int(input('Informe o valor de N: '))

for i in range(1, n+1):
  h += 1/i

print(f'{h:.4f}')
