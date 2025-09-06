for i in range(1, 31):
  nota1 = float(input(f"Digite a primeira nota do aluno {i}: "))
  nota2 = float(input(f"Digite a segunda nota do aluno {i}: "))
  media = (nota1 + nota2) / 2

  print(f'Média: {media:.2f}.')
  if media >= 7:
    print('Situação: Aprovado.')
  elif media >= 4 and media < 7:
    print('Situação: Recuperação')
  else:
    print('Situação: Reprovado')
