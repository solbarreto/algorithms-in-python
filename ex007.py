# Faça um Programa que pergunte quanto você ganha por hora e o número de horas trabalhadas no mês. Calcule e mostre o total do seu salário no referido mês.

ganhoHora = float(input('Quanto você ganha por hora? R$'))
horasTrabalhadasMes = float(input('Quantas horas você trabalha por mês? '))

ganhoTotal = ganhoHora * horasTrabalhadasMes

print(f'O seu salário total desse mês é de R${ganhoTotal}')
