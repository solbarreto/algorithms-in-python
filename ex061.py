numPessoas = int(input('Digite o número de pessoas da turma: '))
soma = validos = 0

for i in range(1, numPessoas+1):
  idade = int(input(f'Digite a idade do {i}º aluno: '))
  if idade > 0:
    soma += idade
    validos += 1
  else:
    print('IDADE INVÁLIDA.')

if validos > 0:
  media = soma / validos
  print(f'\nA média da turma é igual a {media:.2f}.')

  if 0 < media <= 25:
    print('Categoria da turma: JOVEM.')
  elif 26 <= media <= 60:
    print('Categoria da turma: ADULTA.')
  elif media > 60:
    print('Categoria da turma: IDOSA.')
else:
  print('\nNenhuma idade válida foi informada. Não é possível calcular a média.')
