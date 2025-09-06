nomeVendedor = input('Informe o nome do vendedor: ')
salarioFixo = float(input('Informe o salário fixo do vendedor: R$'))
totalVendas = float(input('informe o total de vendas efetuadas por ele no mês: R$'))

salarioFinal = salarioFixo + (totalVendas * 0.15)

print(f'Vendedor {nomeVendedor} -> Salário fixo: R${salarioFixo} -> Salário final: R${salarioFinal:.2f}.')
