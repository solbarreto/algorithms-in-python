qntQuadrilhos = int(input('Informe quantas áreas de quadriláteros serão calculados: '))

for i in range(qntQuadrilhos):
  lado1 = float(input('Informe o valor do lado 1: '))
  lado2 = float(input('Informe o valor do lado 2: '))
  area = lado1 * lado2
  print(f'A área do {i+1}º quadrilátero é igual a {area:.2f}')
