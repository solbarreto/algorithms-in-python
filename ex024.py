sexo = str(input('Digite seu sexo [F/M]: ')).strip().upper()[0]

if sexo == 'F':
  print('O sexo digitado foi: F - feminino.')
elif sexo == 'M':
  print('O sexo digitado foi: M - masculino.')
else:
  print('Sexo inválido. Tente novamente.')
