p = float(input('Peso: '))
a = float(input('Altura: '))

imc = p / a**2
print(f'Seu IMC é {imc:.2f}')

if imc < 18.5:
    print('Você está abaixo do peso')
elif imc <= 25:
    print('Peso ideal')
elif imc <= 30:
    print('Sobrepeso')
elif imc <= 40:
    print('Obesidade')
else:
    print('Obesidade mórbida')