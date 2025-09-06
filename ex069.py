continuar = 'S'
total = 0

while continuar == 'S':
    item = int(input('Informe o código do item: '))
    quantidade = int(input('Informe a quantidade desejada: '))

    if quantidade <= 0:
        print('Quantidade inválida. Nenhum produto adicionado ao carrinho.')
    elif item == 100:
        subtotal = 1.2 * quantidade
        total += subtotal
        print(f'-> R$ {subtotal:.2f} de Cachorro Quente adicionado à compra.')
    elif item == 101:
        subtotal = 1.3 * quantidade
        total += subtotal
        print(f'-> R$ {subtotal:.2f} de Bauru Simples adicionado à compra.')
    elif item == 102:
        subtotal = 1.5 * quantidade
        total += subtotal
        print(f'-> R$ {subtotal:.2f} de Bauru com ovo adicionado à compra.')
    elif item == 103:
        subtotal = 1.2 * quantidade
        total += subtotal
        print(f'-> R$ {subtotal:.2f} de Hambúrguer adicionado à compra.')
    elif item == 104:
        subtotal = 1.3 * quantidade
        total += subtotal
        print(f'-> R$ {subtotal:.2f} de Cheeseburguer adicionado à compra.')
    elif item == 105:
        subtotal = 1.0 * quantidade
        total += subtotal
        print(f'-> R$ {subtotal:.2f} de Refrigerante adicionado à compra.')
    else:
        print('Código inválido. Nenhum produto adicionado ao carrinho.')

    continuar = input('Deseja continuar a compra? [S - Sim] [N - Não] ').strip().upper()[0]

print(f'\nTOTAL DA COMPRA: R$ {total:.2f}')
