print('PESQUISA DE HABITANTES - Digite um salário negativo para encerrar.')

somaSalario = somaFilhos = maiorSalario = contSalario250 = contPessoas = 0

salario = float(input('Informe o salário do 1º habitante: R$ '))

while salario >= 0:
    filhos = int(input(f'Informe o número de filhos do {contPessoas+1}º habitante: '))

    contPessoas += 1
    somaSalario += salario
    somaFilhos += filhos
    if salario > maiorSalario:
        maiorSalario = salario
    if salario <= 250:
        contSalario250 += 1

    salario = float(input(f'Informe o salário do {contPessoas+1}º habitante: R$ '))

if contPessoas > 0:
    print(f'''\nRESULTADO DA PESQUISA:
- Média do salário: R$ {somaSalario / contPessoas:.2f}
- Média de filhos por habitante: {somaFilhos / contPessoas:.2f}
- Maior salário: R$ {maiorSalario:.2f}
- Porcentagem de pessoas com salário até R$ 250: {(contSalario250 / contPessoas) * 100:.2f}%''')
else:
    print('\nNenhum dado foi informado.')
