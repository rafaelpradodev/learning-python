soma = 0
conta = 0
for c in range (1, 7):
    n = int(input(f'digite o {c} valor '))
    if n % 2 == 0:
        soma += n
        conta += 1
print(f'voce informou {conta} numeros PARES e a soma foi {soma}')