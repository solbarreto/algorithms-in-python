# Faça um Programa que calcule a área de um quadrado, em seguida mostre o dobro desta área para o usuário.

l = float(input('Digite o valor do lado do quadrado: '))

area = l * l
dobro = area * 2

print(f'A área do quadrado de lado {l} é igual a {area:.2f}, e o dobro é igual a {dobro:.2f}')
