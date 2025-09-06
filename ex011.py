# Faça um algoritmo que receba um valor que foi depositado e exiba o valor com rendimento após um mês. Considere fixo o juro da poupança em 0,70% a. m.

valorDeposito = float(input('Digite o valor do déposito: R$'))

valorRendimento = valorDeposito * 1.007

print(f'O valor final do deposito de R${valorDeposito:.2f} foi de R${valorRendimento:.2f}')
