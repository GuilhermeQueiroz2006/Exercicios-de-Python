numeros = []
pares = []
impares = []

while True:
    n = int(input('Digite um número: '))
    numeros.append(n)

    if n % 2 == 0:
        pares.append(n)

    else:
        impares.append(n)

    esc = ' '
    while esc not in 'SN':
        esc = str(input('Quer continuar? [S/N]: ').upper().strip())

    if esc == 'N':
        print('Encerrando processo...')
        break

print('-=' * 30)
print(f'A lista completa é {numeros}')
print(f'A lista de números pares é {pares}')
print(f'A lista de números impares é {impares}')
