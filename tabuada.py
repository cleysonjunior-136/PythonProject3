#lst = input().split(",")
#if len(lst) % 2 == 0:
#    lst_mid = lst[len(lst)//2-1:len(lst)//2+1]
#    print('par')
#else:
#    lst_mid = lst[len(lst)//2-1:len(lst)//2+2]
#    print('impar')
#print(lst_mid)
import inventario

#adicionar um elemento no dicionário
#meu_dic = {}
#meu_dic['nome'] = 'cleyson'
#meu_dic['sexo'] = 'M'
#meu_dic['idade'] = 20
#print(meu_dic)

# Passo 1: Criar o Livro de Receitas
#recipe_book = {
#   "Pancakes": ["flour", "milk", "eggs", "sugar"],
#    "Salad": ["lettuce", "tomato", "cucumber", "olive oil"]
#}

# Passo 2: Acessar Ingredientes para "Pancakes"
#print(recipe_book["Pancakes"])

# Passo 3: Adicionar uma Nova Receita
#recipe_book["Smoothie"] = ["banana", "milk", "honey"]

# Passo 4: Modificar a Receita de "Smoothie"
#recipe_book["Smoothie"].append("blueberries")

# Passo 5: Imprimir Todas as Receitas
#print(recipe_book)

#meu_dic = {'nome':'cleyson', 'idade':18, 'cidade':'vigia','no':'fernanda','nom':'shayla'}
#for k, v in meu_dic.items():
#    print(f'{k}: {v}')


#d = ['casa','carro', 'porta', 'barco']
#a = [ds.upper() for ds in d]
#print(a)

#try:
 #   number = int(input("Enter a number: "))
  #  result = 10 / number
   # print(f'{result:.2f}')
#except ValueError:
 #   print("That's not a valid number!")
#except ZeroDivisionError:
#    print("Cannot divide by zero!")

inventory = {}

def adicionar_item(item, preço, estoque):
    if item in inventario:
        print(f"Erro: Item '{item}' já existe.")
        return
    try:
        inventario[item] = {"preço": float(preço), "estoque": int(estoque)}
        print(f"Item '{item}' adicionado com sucesso.")
    except ValueError:
        print("Erro: Preço e estoque deve ser numérico.")

def atualizar_estoque(item, qualidade):
    if item not in inventario:
        print(f"Erro: Item '{item}' não encontrado.")
        return
    try:
        novo_estoque = inventario[item]["estoque"] + int(qualidade)
        if novo_estoque < 0:
            print(f"Erro: Estoque insuficiênte para '{item}'.")
        else:
            inventario[item]["estoque"] = novo_estoque
            print(f"Estoque para '{item}' atualizado com sucesso.")
    except ValueError:
        print("Erro: A quantidade deve ser um número inteiro..")

def check_availability(item):
    if item not in inventario:
        return "Item não encontrado."
    return inventario[item]["estoque"]

def relatório_de_vendas(vendas):
    total_receita = 0
    for item, qualidade in vendas.items():
        if item not in inventario:
            print(f"Erro: Item '{item}' não encontrado.")
            continue
        if inventario[item]["estoque"] < qualidade:
            print(f"Error: Estoque insuficiênte para '{item}'.")
            continue
        inventario[item]["estoque"] -= qualidade
        total_receita += qualidade * inventario[item]["preço"]
    return f"Total receita: ${total_receita:.2f}"


adicionar_item("maçã", 0.5, 50)
adicionar_item("Banana", 0.2, 60)
vendas = {"maçã": 30, "Banana": 20, "laranja": 10}  # Orange deve imprimir um erro
print(relatório_de_vendas(vendas))  # Deve exibir: 19.0
print(inventario)