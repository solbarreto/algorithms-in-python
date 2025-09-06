nota1 = float(input('Informe a 1ª nota: '))
nota2 = float(input('Informe a 2ª nota: '))

media = (nota1 + nota2) / 2

if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10:
  print('Nota(s) inválida(s). Tente novamente.')
else:
  if media > 9 and media <= 10:
    conceito = 'A'
  elif media <= 9 and media > 7.5:
    conceito = 'B'
  elif media <= 7.5 and media > 6:
    conceito = 'C'
  elif media <= 6 and media > 4:
    conceito = 'D'
  elif media <= 4 and media > 0:
    conceito = 'E'

  if conceito in 'ABC':
    print(f'Conceito: {conceito}. Situação: APROVADO.')
  else:
    print(f'Conceito: {conceito}. Situação: REPROVADO.')
