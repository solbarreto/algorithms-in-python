soma = 0
m = 1
n = int(input('Informe o valor de n: '))

if n < 3:
  print('Não existe série.')
else:
  for i in range(1, n+1):
      termo = i / m
      print(f"{i}/{m}", end="  ")  # mostra o termo da série
      soma += termo
      m += 2

  print(f"\nSoma da série = {soma:.4f}")
