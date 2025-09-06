print('''DIAS DA SEMANA:
[1] - Segunda
[2] - Terça
[3] - Quarta
[4] - Quinta
[5] - Sexta
[6] - Sábado
[7] - Domingo''')

diaDaSemana = int(input('Informe o número correspondente ao dia da semana: '))

if diaDaSemana == 1:
  print('É segunda-feira!')
elif diaDaSemana == 2:
  print('É terça-feira!')
elif diaDaSemana == 3:
  print('É quarta-feira!')
elif diaDaSemana == 4:
  print('É quinta-feira!')
elif diaDaSemana == 5:
  print('É sexta-feira!')
elif diaDaSemana == 6:
  print('É sábado!')
elif diaDaSemana == 7:
  print('É domingo!')
else:
  print('Valor inválido!')
