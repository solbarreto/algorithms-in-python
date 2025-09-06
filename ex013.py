# Faça um algoritmo que receba o preço de custo de um produto e mostre o valor de venda. Sabe-se que o preço de custo receberá um acréscimo de acordo com um percentual informado pelo usuário.

precoCusto = float(input('Digite o valor do custo: R$'))
acrescimo = float(input('Digite o valor do acrescimo: '))

precoVenda = precoCusto * (acrescimo + 1)

print(f'O preço de venda é igual a R${precoVenda:.2f}')
