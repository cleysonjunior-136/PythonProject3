from random import randint
from time import sleep
lista = list()
jogos = list()
print('-=' * 20)
print('     \033[0;32mJOGA NA MEGA SENA\033[m     ')
print('-=' * 20)
quant = int(input('Quantos jogos você quer que eu sorteie?>>> '))
tot = 1
while tot <= quant:
    cont = 0
    while True:
        num = randint(1, 60)
        if num not in lista:
            lista.append(num)
            cont += 1
        if cont >= 6:
            break
    lista.sort()
    jogos.append(lista[:])
    lista.clear()
    tot += 1
print('-=' * 4, f'SORTEADO {quant} JOGOS ', '-=' * 4)
sleep(1)
print('carregando...')
sleep(2)
for i, l in enumerate(jogos):
    print()
    sleep(1)
    print(f'JOGO {i+1}: \033[0;34m{l}\033[m')
print('-=' * 5, '< BOA SORTE! >', '-=' * 5)
