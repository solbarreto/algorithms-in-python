numInt1 = int(input('Digite o primeiro número inteiro: '))
numInt2 = int(input('Digite o segundo número inteiro: '))
numReal = float(input('Digite o único número real: '))

r1 = (numInt1 * 2) * (numInt2 / 2)
r2 = (numInt1 * 3) + numReal

print(f'O produto do dobro do primeiro com metade do segundo é igual a: {r1}')
print(f'A soma do triplo do primeiro com o terceiro: {r2}')
print(f'O terceiro elevado ao cubo: {numReal ** 3:.2f}')
