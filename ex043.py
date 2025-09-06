qntMorango = float(input('Informe a quantidade (em Kg) de morangos: '))
qntMaca = float(input('Informe a quantidade (em Kg) de maças: '))

if qntMorango <= 5:
  precoMorango = 2.5 * qntMorango
else:
  precoMorango = 2.2 * qntMorango

if qntMaca <= 5:
  precoMaca = 1.8 * qntMaca
else:
  precoMaca = 1.5 * qntMaca

precoTotal = precoMaca + precoMorango

if (qntMorango + qntMaca) >= 8 or precoTotal > 25:
  precoTotal *= 0.9

print(f'O valor a ser pago pelo cliente é igual a R$ {precoTotal:.2f}.')
