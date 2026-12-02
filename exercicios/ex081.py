numeros = []
cont = 0


while True:
    n = int(input('Digite um número: '))
    numeros.append(n)
    cont += 1

    esc = ' '
    while esc not in 'SN':
        esc = str(input('Quer continuar? [S/N]: ').upper().strip())

    if esc == 'N':
        print('Parando processo...')
        break

print('-=' * 30)
if 5 in numeros:
    print('O número 5 está na lista')
else:
    print('O número 5 não está na lista')


numeros.sort(reverse=True)
print(f'Os valores em ordem decrescente são {numeros}')
print(f'Você digitou {len(numeros)} valores')
#print(f'{cont} digitos foram adicionados')
