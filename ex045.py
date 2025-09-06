altura = float(input('Informe a altura: '))
sexo = float(input('Informe o sexo [M/F]: ')).upper()

if sexo == 'M':
  pedoIdeal = (72.2 * altura) - 58
elif sexo == 'F':
  pesoIdeal = (62.1 * altura) - 44.7
else:
  print('Sexo inválido. Tente novamente.')

print(f'O peso ideal da altura e sexo informados é igual a {pesoIdeal}Kg.')
