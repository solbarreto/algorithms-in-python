# Escrever um algoritmo para determinar o consumo médio de um automovel sendo fornecida a distância total percorrida pelo automóvel e o total de combustivel gasto

distancia = float(input('Informe o valor da distância percorrida em Km: '))
combustivel = float(input('Infome o valor de combustivel gasto em L: '))

consumo = distancia / combustivel

print(f'O valor do consumo médio do automovel é igual a {consumo:.2f}')
