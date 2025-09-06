qntPares = qntImpares = qntGeral = 0
somaPares = somaGeral = 0

num = int(input('Informe o 1º número: '))
while num != 0:
  qntGeral += 1
  somaGeral += num

  if num % 2 == 0:
    somaPares += num
    qntPares += 1
  else:
    qntImpares +=1

  num = int(input(f'Informe o {qntGeral+1}º número (0 para encerrar): '))

if qntGeral == 0:
  print('Nenhum valor informado.')
else:
  mediaGeral = somaGeral / qntGeral

  print(f'''\nForam lidos:
  -> {qntPares} números pares.
  -> {qntImpares} números ímpares.''')

  if qntPares > 0:
    mediaPares = somaPares / qntPares
    print(f'  -> Média dos valores pares: {mediaPares:.2f}')
  else:
    print(f'  -> Não houve números pares.')

  print(f'  -> Média geral dos valores lidos: {mediaGeral:.2f}')
