import datetime
ano = int(input('qual ano voce nasceu?'))
aa = datetime.date.today().year
idade = aa - ano
if idade < 18:
    saldo = 18 - idade
    print(f'sem alistament, faltam {saldo} ate seu alistamento')
elif idade == 18:
    print('tem que se alistar hehe')
elif idade > 18:
    saldo = idade - 18
    print(f'ja se passaram {saldo} anos do seu alistamento')