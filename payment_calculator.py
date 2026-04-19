p = float(input('Preço: '))

print('''FORMA DE PAGAMENTO
[1] Dinheiro (10% de desconto)
[2] Cartão à vista (5% de desconto)
[3] Cartão 2x (sem desconto)
[4] Cartão 3x (20% de juros)
''')

o = int(input('Qual o método? '))

if o == 1:
    t = p - (p * 0.10)
elif o == 2:
    t = p - (p * 0.05)
elif o == 3:
    t = p
elif o == 4:
    t = p + (p * 0.20)
else:
    print('Opção inválida')
    t = p

print(f'Sua compra de R${p:.2f} vai custar R${t:.2f}')