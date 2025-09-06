soma = qntTemperaturas = 0

print('Digite as temperaturas (ou 999 para parar): ')
temp = float(input('Temperatura: '))

while temp != 999:
  soma += temp
  qntTemperaturas += 1

  if qntTemperaturas == 1:
    maior = menor = temp
  else:
    if temp > maior:
      maior = temp
    elif temp < menor:
      menor = temp

  temp = float(input('Temperatura: '))

if qntTemperaturas > 0:
  media = soma / qntTemperaturas
  print(f'''
Maior temperatura digitada: {maior}
Menor temperatura digitada: {menor}
Média das temperaturas: {media:.2f}
''')
else:
  print('Nenhuma temperatura válida foi informada. ')
