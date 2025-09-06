loginCorreto = 'kezia'
senhaCorreta = '123'

tentativas = 0

while tentativas < 3:
    login = input('Digite o login: ').strip().lower()
    senha = input('Digite a senha: ')

    if login == loginCorreto and senha == senhaCorreta:
        print('\nAcesso permitido! Bem-vinda, Kézia!')
        tentativas = 3  # encerra o laço
    else:
        tentativas += 1
        if tentativas == 3:
            print('\nAcesso bloqueado! Número máximo de tentativas atingido.')
        else:
            print(f'Login ou senha incorretos. Tentativa {tentativas}/3.')
