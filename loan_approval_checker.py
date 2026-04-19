valor = float(input('qual o vvalor da casa '))
salario = float(input('qual seu salario '))
anos = int(input('em quantos anos pagar '))
p = valor / (anos * 12)
sn = salario*0.30
if sn <= p:
    print(f'acesso negado pois a prestacao seria de {p:.2f}')
else:
    print('acesso permitido')
