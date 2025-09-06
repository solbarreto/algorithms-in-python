num = int(input('Informe um número para a verificação: '))

contador = 0

for i in range(1, num+1):
    produto = (i-1) * i * (i+1)

    if num == produto:
        print(f'{num} é um número triangular!')
        print(f'{num} = {i-1} x {i} x {i+1}')

        if a**2 + b**2 == c**2:
            print(f'➡️ Forma um triângulo retângulo com lados {i-1}, {i}, {i+1}.')
            print(f'Hipotenusa: {i+1}')
        else:
            print(f'➡️ Forma um triângulo, mas não é retângulo.')

        contador += 1

if contador == 0:
    print(f'{num} não é um número triangular!')
