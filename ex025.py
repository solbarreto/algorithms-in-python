nota1 = float(input('Digite a 1ª nota: '))
nota2 = float(input('Digite a 2ª nota: '))

media = (nota1 + nota2) / 2

if media == 10:
  print(f'A média obtida foi {media:.0f}. Situação: APROVADO COM DISTINÇÃO!')
elif media >= 7:
  print(f'A média obtida foi {media}. Situação: APROVADO.')
else:
  print(f'A média obtida foi {media}. Situação: REPROVADO.')
