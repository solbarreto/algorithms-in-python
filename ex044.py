idade = int(input('Informe a idade do nadador(a): '))

if idade < 5:
  print('Idade inválida. Tente novamente.')
else:
  if idade >= 5 and idade <= 7:
    categoria = 'Infantil A'
  elif idade >= 8 and idade <= 10:
    categoria = 'Infantil B'
  elif idade >= 11 and idade <= 13:
    categoria = 'Juvenil A'
  elif idade >= 14 and idade <= 17:
    categoria = 'Juvenil B'
  else:
    categoria = 'Adulto'

print(f'O nadador de idade {idade} está inserido na categoria {categoria}')
