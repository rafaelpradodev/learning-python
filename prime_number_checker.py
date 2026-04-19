n = int(input('digite um numero '))
t = 0
for c in range (1, n+1):
    if n % c == 0:
        print('\033[33m', end='')
        t += 1
    else:
        print('\033[31m', end='')
    print(f'{c} ', end='')
print(f'\033[mo numero {n} foi divisivel {t} vezes')
if t == 2:
    print('por isso ele eh primo')
else:
    print('por isso eele nao eh primo')