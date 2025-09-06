print("Digite o número do empregado e os meses de trabalho.")
print("Digite '0 0' para encerrar.")

numEmp, meses = map(int, input("Número do empregado e meses: ").split())

if numEmp == 0 and meses == 0:
    print("Nenhum funcionário informado.")
else:
    empMaisAntigo = empMaisRecente = numEmp
    mesesMaisAntigo = mesesMaisRecente = meses

    # loop com condição baseada no par de valores
    while numEmp != 0 or meses != 0:
        numEmp, meses = map(int, input("Número do empregado e meses: ").split())

        if numEmp != 0 or meses != 0:  # só processa se não for o finalizador
            if meses > mesesMaisAntigo:
                mesesMaisAntigo = meses
                empMaisAntigo = numEmp
            if meses < mesesMaisRecente:
                mesesMaisRecente = meses
                empMaisRecente = numEmp

    print(f"\nEmpregado mais antigo: {empMaisAntigo} com {mesesMaisAntigo} meses de trabalho.")
    print(f"Empregado mais recente: {empMaisRecente} com {mesesMaisRecente} meses de trabalho.")
