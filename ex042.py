litros = float(input('Informe o número de litros vendidos: '))
tipoCombustivel = str(input('Informe o tipo de combustível [A - álcool] ou [G - gasolina]: ')).strip().upper()[0]
valorCliente = desconto = 0

if tipoCombustivel == 'A':
  valorCliente = litros * 1.9
  if litros <= 20:
    desconto = valorCliente * 0.03
  else:
    desconto = valorCliente * 0.05
elif tipoCombustivel == 'G':
  if litros <= 20:
    desconto = valorCliente * 0.04
  else:
    desconto = valorCliente * 0.06

valorCliente -= desconto

print(f'O preço a ser pago pelo cliente é igual a R$ {valorCliente:.2f} e sofreu um desconto de R$ {desconto:.2f}.')
