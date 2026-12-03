while True:
    try:
        n1 = int(input('Digite um número: '))
        for n in range(1, 11):
            print(f'{n1} x {n:2} = {n1 * n}')
    except:
        print('\033[0;31mDigite um número seu burro!\033[m')
    if n1 == 00:
        break
print('\033[0;34mVolte sempre!\033[m')
