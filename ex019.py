arquivo = float(input('Informe o tamanho do arquivo: '))
velocidade = float(input('Informe a velocidade: '))

tempo = ((arquivo / velocidade) / 60)

print(f'O tempo aproximado do download do arquivo é igual a {tempo}min')
