soma = 0
num = 1000

for i in range(1, 51):
  soma += num / i
  num -= 3

print(f'A soma dos 50 primeiros termos = {soma}')
