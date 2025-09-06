salario = float(input('Informe o valor do salário do colaborador a ser analisado: R$'))

if salario <= 0:
  print('Salário inválido. Tente novamente.')
elif salario <= 280:
  reajuste = salario * 1.2
  print(f'''  Salário antes do reajuste: R${salario:.2f}
  Percentual de aumento aplicado para reajuste: 20%
  Valor do aumento: R${reajuste - salario:.2f}
  Salário reajustado: R${reajuste:.2f}
  ''')
elif salario > 280 and salario <= 700:
  reajuste = salario * 1.15
  print(f'''  Salário antes do reajuste: R${salario:.2f}
  Percentual de aumento aplicado para reajuste: 15%
  Valor do aumento: R${reajuste - salario:.2f}
  Salário reajustado: R${reajuste:.2f}
  ''')
elif salario > 700 and salario <= 1500:
  reajuste = salario * 1.1
  print(f'''  Salário antes do reajuste: R${salario:.2f}
  Percentual de aumento aplicado para reajuste: 10%
  Valor do aumento: R${reajuste - salario:.2f}
  Salário reajustado: R${reajuste:.2f}
  ''')
else:
  reajuste = salario * 1.05
  print(f'''  Salário antes do reajuste: R${salario:.2f}
  Percentual de aumento aplicado para reajuste: 5%
  Valor do aumento: R${reajuste - salario:.2f}
  Salário reajustado: R${reajuste:.2f}
  ''')
