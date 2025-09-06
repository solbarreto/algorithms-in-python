nTermos = int(input('Insira o número de termos: '))
razao = float(input('Insira o valor da razão: '))
termoA1 = float(input('Insira o valor do 1º termo: '))

print(f'A sequencia de termos pedidas é igual a:\n{termoA1}', end=' ')

for i in range(2, nTermos+1):
  termoAn = termoA1 + (i - 1) * razao
  print(termoAn, end=' ')

print('Fim.')
