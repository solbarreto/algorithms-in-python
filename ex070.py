pontos = 0

golsTime = int(input('Informe o valor de gols do time (valor negativo para encerrar): '))

while golsTime >= 0:

  golsAdversario = int(input('Informe o valor de gols do time adversário: '))

  if golsTime > golsAdversario:
    pontos += 3
    print('Vitória! +3 pontos')
  elif golsTime == golsAdversario:
    pontos += 1
    print('Empate! +1 ponto')
  else:
    print('Derrota! +0 ponto')

  golsTime = int(input('Informe o valor de gols do time (valor negativo para encerrar): '))

print(f'Total de pontos feito no campeonato: {pontos}.')
