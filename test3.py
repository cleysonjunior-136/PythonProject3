# para adicionar mais um item na lista.
#my_list = ["apple", "banana", "cherry","abacate"]
##my_list.append("orange")
#print(my_list)

# para colocar em ordem crescente na lista.
#my_list = ["apple", "banana", "cherry","abacate","orange"]
#my_list.sort()
#print(my_list)

# para limpar a lista.
#my_list = ["apple", "banana", "cherry","abacate"]
#my_list.clear()
#print

# para limpar um item selecionado da lista.
#my_list = ["apple", "banana", "cherry","abacate"]
#my_list.pop("bacana)
#print(my_list)


#colors = ["red", "blue"]
#more = ["green", "yellow"]
#colors.append(more)
#print(colors)

#def merge(lst1, lst2):
 #   res = []
 #   for i in range(len(lst2)):
 #       res.append(lst2[i])
  #  for i in range(len(lst1)):
  #      res.append(lst1[i])
 #   res.sort()
 #  return res

#def prod(lst):
#    res = 1
#    for i in range(len(lst)):
#        res *= lst[i]
#    return res

#nomes = ['cleyson', 'fernando', 'joão', 'maria']
#nomes.append('lene')
#print(nomes)
#for c, nome in enumerate(nomes):
#    print(f'ordem {c}: {nome}')

#nome = 'bacana'
#for c in nome:
#    print(c)

#texto = input()
#contador = 0
#for c in texto:
#    if c.lower() == 'a':
#        contador += 1
#print(f' Foram encontrado {contador} letras.')

#text = input()
#delimiter = input()
#res = text.split()
#res = delimiter.join(res)
#print(res)

#lst = input().split(",")
#slice1 = lst[1::3]
#slice2 = lst[5::-1]
#middle = len(lst)//2
#slice3 = lst[middle::2]
#print(slice1)
#print(slice2)
#print(slice3)

#list1 = [1, 2, 3]
#list2 = [4, 5, 6]
#combined_list = list1 + list2

#def create_pattern(numbers, repeats):
#    doubled = numbers + numbers
#    pattern = doubled * repeats
#    return pattern

#2 in [1, 2]      # True
#3 not in [1, 2]  # True
#3 in [1, 2]      # False

# Divide cada string de entrada em uma lista, usando vírgulas como separadores
#lst1 = input().split(",")
#lst2 = input().split(",")
#esult = []
#for element in lst1:
#    if element not in lst2:
#        result.append(element)
#print(result)

#print("Welcome to the Daily Expense Tracker!")
## Exibir o menu uma vez
#print("\nMenu:")
#print("1. Add a new expense")
#print("2. View all expenses")
#print("3. Calculate total and average expense")
#print("4. Clear all expenses")
#print("5. Exit")

#n = int(input())
#for i in range(1, n+1, 3):
#    stars = "*" * i
#    print(stars)


'''def find_occurrences(text, pattern):
    count = 0
    positions = []

    # Obtém o comprimento de ambas as strings
    text_length = len(text)
    pattern_length = len(pattern)

    # Verifica cada posição inicial possível no texto
    for i in range(text_length - pattern_length + 1):
        # Verifica se o padrão corresponde na posição atual
        if text[i:i + pattern_length] == pattern:
            count += 1
            positions.append(i)

    # Retorna uma tupla com os resultados
    if count > 0:
        return (True, count, positions)
    else:
        return (False, 0, [])


# Lê a entrada
text = input()
pattern = input()

# Chama sua função e imprime o resultado
result = find_occurrences(text, pattern)
print(result)'''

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

# Exibir o menu uma vez
print("\nMenu:")
print("1. Adicionar uma nova despesa")
print("2. ver todas as despesas")
print("3. Calcule o total e a média da despesa")
print("4. Limpar todas as despesas")
print("5. Sair do programa")

# Inicializar uma lista vazia para armazenar as despesas
lista = []

while True:
    # Obter a escolha do usuário
    print('\033[0;34m==\033[m' * 22)
    escolha = input('Escolha sua opção: ')
    print('\033[0;34m==\033[m' * 22)

    if escolha == '1':

        # Adicionar uma nova despesa.
        quantidade = float(input('Digite o valor: '))
        lista.append(quantidade)
        print('\nCarregando...')
        sleep(1)
        print('==' * 22)
        print("Despesa adicionada com sucesso!")
        sleep(1)

    elif escolha == "2":
        # Visualizar todas as despesa.
        if len(lista) == 0:
            print('Carregando...')
            sleep(1)
            print('Nenhuma despesa registrada')
        else:
            print('Sua despesa!')
            for c in range(len(lista)):
                print(f'{c + 1}. {lista[c]}')
    elif escolha == "3":
        # Calcular o total e a média das despesa.
        if len(lista) == 0:
            print('Nenhuma despesa registrada')
        else:
            total = 0
            for despesa in lista:
                total += despesa
            media = total / len(lista)
            print(f'O total da despesa: {total}')
            print(f'A média da despesa: {media}')
    elif escolha == "4":
        # limpar todas as lista.
        print('limpando a despensa...')
        sleep(2)
        lista = []
        print('Todas as despesa pagas.')

    elif escolha == "5":
        # Sair do programa.
        print('Saindo do programa....')
        sleep(2)
        print("Volte sempre!")
        break

    else:
         print('\033[0;31mEscolha invalida, por favor tente novamente!\033[m')
