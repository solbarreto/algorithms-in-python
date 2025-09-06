num = float(input('Digite um valor: '))

if num != 0:
  if num > 0:
    print(f'O valor <{num}> é POSITIVO!')
  elif num < 0:
    print(f'O valor <{num}> é NEGATIVO!')
else:
  print(f'O valor <{num}> é NEUTRO!')
