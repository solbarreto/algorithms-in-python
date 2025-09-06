valorDivida = float(input('Insira o valor da divida: R$'))

print(f"\n{'Valor da dívida':<18}{'Valor dos juros':<18}{'Qnt de parcelas':<18}{'Valor da parcela'}")

juros = 0
valorTotal = valorDivida + juros
valorParcela = valorTotal / 1
print(f'R$ {valorTotal:<18.2f}',
      f'{juros:<18.2f}',
      f'{1:<18}',
      f'R$ {valorParcela:.2f}')

juros = valorDivida * 0.1
valorTotal = valorDivida + juros
valorParcela = valorTotal / 3
print(f'R$ {valorTotal:<18.2f}',
      f'{juros:<18.2f}',
      f'{3:<18}',
      f'R$ {valorParcela:.2f}')

juros = valorDivida * 0.15
valorTotal = valorDivida + juros
valorParcela = valorTotal / 6
print(f'R$ {valorTotal:<18.2f}',
      f'{juros:<18.2f}',
      f'{6:<18}',
      f'R$ {valorParcela:.2f}')
