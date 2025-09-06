ganhoHora = float(input('Quanto você ganha por hora? R$'))
horasTrabalhadasMes = float(input('Quantas horas você trabalha por mês? '))

salarioBruto = ganhoHora * horasTrabalhadasMes
ir = salarioBruto * 0.11
inss = salarioBruto * 0.08
sindicato = salarioBruto * 0.05
salarioLiquido = salarioBruto - (ir + inss + sindicato)

print(f'''
Salário Bruto: R${salarioBruto}
IR (11%): R${ir}
INSS (8%): R${inss}
Sindicato (5%): R${sindicato}
Salário Liquido: R${salarioLiquido}
''')
