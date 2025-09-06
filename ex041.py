print('< QUESTIONÁRIO SOBRE O CRIME > \nRESPONDA: \n[1] para SIM \n[0] para NÃO\n \n')
telefonou = int(input('Telefonou para a vítima? '))
esteveLocal = int(input('Esteve no local do crime? '))
moraPerto = int(input('Mora perto da vítima? '))
devia = int(input('Devia para a vítima? '))
trabalhou = int(input('Já trabalhou para a vítima? '))

soma = telefonou + esteveLocal + moraPerto + devia + trabalhou

if soma == 2:
  print('POTÊNCIAL SUSPEITO! Total de 2 questões respondidas positivamente.')
elif soma == 3 or soma == 4:
  print(f'POTÊNCIAL CÚMPLICE! Total de {soma} questões respondidas positivamente.')
elif soma == 5:
  print('POTÊNCIAL ASSASSINO! Total de 5 questões respondidas positivamente, prisão preventiva recomendada. ')
else:
  print(f'POSSIVELMENTE INOCENTE! Total de {soma} questões respondidas positivamente')
