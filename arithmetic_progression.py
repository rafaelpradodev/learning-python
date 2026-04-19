p = int(input('Primeiro termo: '))
r = int(input('Razão: '))
termos = int(input('Quantos termos mostrar? '))

for c in range(p, p + termos * r, r):
    print(f'{c}', end=' → ')

print('FIM')