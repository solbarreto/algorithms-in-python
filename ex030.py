valor_hora = float(input("Digite o valor da sua hora: R$ "))
horas_mes = int(input("Digite a quantidade de horas trabalhadas no mês: "))

salario_bruto = valor_hora * horas_mes

if salario_bruto <= 900:
    ir = 0
    ir_perc = "isento"
elif salario_bruto <= 1500:
    ir = salario_bruto * 0.05
    ir_perc = "5%"
elif salario_bruto <= 2500:
    ir = salario_bruto * 0.10
    ir_perc = "10%"
else:
    ir = salario_bruto * 0.20
    ir_perc = "20%"

inss = salario_bruto * 0.10
sindicato = salario_bruto * 0.03
fgts = salario_bruto * 0.11  # não entra nos descontos
total_descontos = ir + inss + sindicato
salario_liquido = salario_bruto - total_descontos

print()
print(f"{'i.'.ljust(5)}{'Salário Bruto: (' + str(valor_hora) + ' * ' + str(horas_mes) + ')':<35} : R$ {salario_bruto:>8.2f}")
print(f"{'ii.'.ljust(5)}{'(-) IR ('+ ir_perc +')':<35} : R$ {ir:>8.2f}")
print(f"{'iii.'.ljust(5)}{'(-) INSS (10%)':<35} : R$ {inss:>8.2f}")
print(f"{'iv.'.ljust(5)}{'(-) Sindicato (3%)':<35} : R$ {sindicato:>8.2f}")
print(f"{'v.'.ljust(5)}{'FGTS (11%)':<35} : R$ {fgts:>8.2f}")
print(f"{'vi.'.ljust(5)}{'Total de descontos':<35} : R$ {total_descontos:>8.2f}")
print(f"{'vii.'.ljust(5)}{'Salário Liquido':<35} : R$ {salario_liquido:>8.2f}")
