produto1 = float(input('Informe o valor do 1º produto: R$'))
produto2 = float(input('Informe o valor do 2º produto: R$'))
produto3 = float(input('Informe o valor do 3º produto: R$'))

if produto1 <= produto2 and produto1 <= produto3:
  print(f'Compre o 1º produto no valor de R${produto1:.2f}')
elif produto2 <= produto1 and produto2 <= produto3:
  print(f'Compre o 2º produto no valor de R${produto2:.2f}')
elif produto3 <= produto1 and produto3 <= produto2:
  print(f'Compre o 3º produto no valor de R${produto3:.2f}')
