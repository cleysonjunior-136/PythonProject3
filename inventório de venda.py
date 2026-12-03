inventario = {}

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