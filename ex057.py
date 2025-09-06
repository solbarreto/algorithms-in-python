somaIdade = contOtimo = contTodos = contRegular = contBom = 0

for i in range(15):
    idade = int(input(f'Idade do {i+1}º espectador: '))
    opiniao = int(input('Opinião em relação ao filme [3 - ótimo] [2 - bom] [1 - regular]: '))

    if opiniao in [1, 2, 3]:
        contTodos += 1

        if opiniao == 1:
            contRegular += 1
        elif opiniao == 2:
            contBom += 1
        elif opiniao == 3:
            somaIdade += idade
            contOtimo += 1
    else:
        print('Valor inválido. Resposta ignorada.')

if contOtimo > 0:
    mediaIdade = somaIdade / contOtimo
    print(f'\nA média da idade das {contOtimo} pessoas que responderam "ótimo" foi de {mediaIdade:.1f} anos.')
else:
    print('\nNinguém respondeu "ótimo".')

print(f'A quantidade de pessoas que responderam "regular" foi {contRegular}.')

if contTodos > 0:
    porcentagem = (contBom / contTodos) * 100
    print(f'A porcentagem dos que responderam "bom" foi de {porcentagem:.1f}%.')
else:
    print('Nenhum espectador válido foi registrado.')
