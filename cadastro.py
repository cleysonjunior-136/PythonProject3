from time import sleep
print("Bem-vindo ao site do bacana!")
print('\n\033[0;35mbbbbbbbbbbb               bbbbbbbbbb\033[m')
print('\033[0;35mbbbbbbbbbbbbbb           bbbbbbbbbbbb\033[m')
print('\033[0;35mbbbb    \mbbbbb         bbbbb     bbbb\033[m')
print('\033[0;35mbbbb     bbbb           bbbb       bbbb\033[m')
print('\033[0;35mbbbbbbbbbbbb           bbbbb       bbbbb\033[m')
print('\033[0;35mbbbbbbbbbbbbb         bbbbbbbbbbbbbbbbbbb\033[m')
print('\033[0;35mbbbb     \mbbbb      bbbbbbbbbbbbbbbbbbbbb\033[m')
print('\033[0;35mbbbb     /bbbbbb     bbbb            bbbbbb\033[m')
print('\033[0;35mbbbb___,/ bbbbb     bbbb              bbbbbb\033[m')
print('\033[0;35mbbbbbbbbbbbbP      bbbbb                bbbbb\033[m')

# Exibir o cadastro uma vez.
print(''' <<Cadastrar>>
[ 1 ] .CADASTRAR UMA NOVA PESSOA      [ 2 ] .VER TODAS AS PESSOAS CADAST...   [ 3 ] .TOTAL DE PESSOAS CADASTRADAS

[ 4 ] .LIMPAR TODO O CADASTRO         [ 5 ] .SAIR DO PROGRAMA''')

# Inicializar uma lista vazia para armazenar as pessoas.
lista = []

while True:
    # Obter a escolha do usuário
    print('\033[0;34m==\033[m' * 22)
    escolha = input('Escolha sua opção>> ')
    print('\033[0;34m==\033[m' * 22)

    if escolha == '1':

        # Adicionar uma nova pessoa.
        quantidade = str(input('Digite um nome>>  '))
        lista.append(quantidade)
        print('\nCarregando...')
        sleep(1)
        print('==' * 22)
        print("Cadastrodo com sucesso!")
        sleep(1)

    elif escolha == "2":
        # Visualizar todas as despesa.
        if len(lista) == 0:
            print('Carregando...')
            sleep(1)
            print('Nenhuma pessoa registrada!')
        else:
            print('\033[0;35mPessoas registradas!\033[m')
            for c in range(len(lista)):
                print(f'{c + 1}. {lista[c]}')
    elif escolha == "3":
        # Calcular o total e a média das despesa.
        if len(lista) == 0:
            print('Nenhuma pessoa registrada!')
        else:
            total = 0
            for pessoa in lista:
                total += pessoa
            media = total / len(lista)
            print(f'O total de pessoa: {total}')
            print(f'A média da pessoa: {media}')
    elif escolha == "4":
        # limpar todas as lista.
        print('Limpando o cadastro...')
        sleep(2)
        lista = []
        print('\nLista vazia!.')
        sleep(2)
    elif escolha == "5":
        # Sair do programa.
        print('Saindo do programa....')
        sleep(2)
        print("Volte sempre!")
        break

    else:
         print('\033[0;31mEscolha invalida, por favor tente novamente!\033[m')
