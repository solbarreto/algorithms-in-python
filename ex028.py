print('''UEPB - TURNOS DISPONÍVEIS
[M - Matutino]
[V - Vespertino]
[N - Noturno]''')

turno = str(input('Informe o turno que você estuda: ')).strip().upper()[0]

if turno == 'M':
  print('Bom dia!')
elif turno == 'V':
  print('Boa tarde!')
elif turno == 'N':
  print('Boa noite!')
else:
  print('Valor inválido!')
