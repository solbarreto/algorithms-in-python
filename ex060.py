numPrimo = int(input('Digite um número inteiro: '))

if numPrimo < 2:
    print('NÃO É PRIMO!')
else:
    contador_divisores = 0
    for i in range(2, int(numPrimo ** 0.5) + 1):
        if numPrimo % i == 0:
            contador_divisores += 1

    if contador_divisores == 0:
        print('É PRIMO!')
    else:
        print('NÃO É PRIMO!')
