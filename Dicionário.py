def exibir_menu():
    print("Menu da Agenda de Contatos:")
    print("1. Adicionar contato")
    print("2. Ver contato")
    print("3. Editar contato")
    print("4. Excluir contato")
    print("5. Listar todos os contatos")
    print("6. Sair")

def adicionar_contato(agenda_contato):
    nome = input('Adicione um nome de contato: ')
    print('==' * 20)
    if nome in agenda_contato:
        print("O contato já existe!")
        return
    telefone = input('Número do Contato>>> ')
    email = input('Digite seu Email>>> ')
    endereço = input('Seu Endereco>>> ')
    agenda_contato[nome] = {"telefone": telefone, "email": email, "endereço": endereço}
    print("Contato adicionado com sucesso!")

def ver_contato(agenda_contato):
    nome = input('Digite o nome do contato: ')
    print('==' * 20)
    if nome in agenda_contato:
        contato = agenda_contato[nome]
        print(f"\033[0;34mnome:\033[m {nome}")
        print(f"\033[0;34mtelefone:\033[m {contato['telefone']}")
        print(f"\033[0;34mEmail:\033[m {contato['email']}")
        print(f"\033[0;34mendereço:\033[m {contato['endereço']}")
    else:
        print("\033[0;31mContato não Encontrado!\033[m")

def editar_contato(agenda_contato):
    nome = input('Nome do contato: ')
    print('==' * 20)
    if nome in agenda_contato:
        telefone = input('Número do contato ')
        email = input('Email do contato ')
        endereço = input('Endereço do contato ')

        if telefone == '':
            telefone = agenda_contato[nome]['Telefone']
        if email == '':
            email = agenda_contato[nome]['Email']
        if endereço == '':
            endereço = agenda_contato[nome]['Endereço']

        agenda_contato[nome] = {"telefone": telefone, "email": email, "endereço": endereço}
        print("Contato atualizado com sucesso!")
    else:
        print("contato não encontrado!")

def apagar_contato(agenda_contato):
    nome = input('Digite o nome do contato: ')
    print('==' * 20)
    if nome in agenda_contato:
        del agenda_contato[nome]
        print("\033[0;33mcontato excluído com sucesso!\033[m")
        print()
        print('=' * 20)
    else:
        print("\033[0;31mContato não Encontrado!\033[m")

def lista_todos_contatos(agenda_contato):
    if not agenda_contato:
        print("Nenhum contato disponível.")
    else:
        for nome, detalhes in agenda_contato.items():
            print(f"\033[0;35mNome:\033[m {nome}")
            print(f"\033[0;35mTelefone:\033[m {detalhes['telefone']}")
            print(f"\033[0;35mEmail:\033[m {detalhes['email']}")
            print(f"\033[0;35mEndereço:\033[m {detalhes['endereço']}")
            print('=' * 20)
            print()  # Linha em branco entre contatos para legibilidade
            print('=' * 20)
# Dicionário da agenda de contatos
agenda_contato = {}

# Loop principal
while True:
    exibir_menu()
    print('==' * 20)
    escolha = input('Qual a sua opção?>>> ')
    print('==' * 20)
    if escolha == "1":
        adicionar_contato(agenda_contato)
        print('==' * 20)
    elif escolha == "2":
        ver_contato(agenda_contato)
        print('==' * 20)
    elif escolha == "3":
        editar_contato(agenda_contato)
    elif escolha == "4":
        apagar_contato(agenda_contato)
    elif escolha == "5":
        lista_todos_contatos(agenda_contato)
    elif escolha == "6":
        break
    else:
        print("\033[0;31mEscolha Inválida. Por favor tente novamente.\033[m")
        print('==' * 20)