fatorial = 1
n = int(input('Insira o número: '))
for i in range(n):
  fatorial *= (i+1)
print(f'{n}! = {fatorial}')
