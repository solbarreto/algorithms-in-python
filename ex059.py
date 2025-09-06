numTabuada = int(input('Insira o número para ver sua tabuada: '))

for i in range(1, 11):
  produto = numTabuada * i
  print(f'{numTabuada} x {i} = {produto}')
