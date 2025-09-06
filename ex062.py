termo1 = int(input('Insira o valor do 1º termo: '))
termo2 = int(input('Insira o valor do 2º termo: '))
qntElementos = int(input('Insira a quantidade de elementos da sequencia: '))

print(termo1, termo2, end=' ')

for i in range(3, qntElementos+1):
    if i % 2 == 1: # ímpar -> soma
      termoN = termo2 + termo1
    else:
      termoN = termo2 - termo1

    print(termoN, end=' ')
    termo1 = termo2
    termo2 = termoN
