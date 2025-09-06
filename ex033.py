lado1 = float(input('Informe o 1º lado: '))
lado2 = float(input('Informe o 2º lado: '))
lado3 = float(input('Informe o 3º lado: '))

if (lado1 + lado2 > lado3) and (lado1 + lado3 > lado2) and (lado2 + lado3 > lado1):
  print('É triângulo!')


  if lado1 == lado2 == lado3:
    print('Triângulo Equilátero: Três lados iguais')
  elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
    print('Triângulo isósceles: Quaisquer dois lados iguais')
  else:
    print('Triângulo escaleno: Três lados diferentes')
else:
  print('Não é triângulo!')
