n = (int(input('Digite um número: ')),
     int(input('Digite outro número: ')),
     int(input('Digite mais um número: ')),
     int(input('Digite outro número: ')))
print(f'Os números digitados foram {n}')

nove = n.count(9)
print(f'O número 9 foi digitado {nove} vezes')

if n == 3:
     tres = (n.index(3)+1)
     print(f'O número 3 está na {tres}° posição')
else:
     print('Nenhum três foi digitado')

print('Os números pares foram', end=' ')
for c in n:
     if c % 2 == 0:
          print(c, end=' ')
