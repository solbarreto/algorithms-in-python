# Escreva um programa que leia três numeros inteiros e positivos (A, B e C) e calcule a seguinte expressão D = (R + S) / 2, onde R = (A + B)² e S = (B + C)²

a = int(input('Informe o primeiro inteiro: '))
b = int(input('Informe o segundo inteiro: '))
c = int(input('Informe o terceiro inteiro: '))

r = (a + b) ** 2
s = (b + c) ** 2
d = (r + s) / 2

print(f'D = {d}')
print(f'R = {r}')
print(f'S = {s}')
