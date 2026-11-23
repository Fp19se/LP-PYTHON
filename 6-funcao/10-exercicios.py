import os
os.system('cls')


def inflacao(preco):
    if preco < 100:
        resultado = preco * 1.10
        print(f'O valor total do produto é: R${resultado}')
    else:
        resultado = preco * 1.20
        print(f'O valor total do produto é: R${resultado}')
    return

print('= SOLICITANDO DADOS =')
preco = float(input('Qual o valor do produto: '))

print('\n= EXIBINDO DADOS =')
inflacao(preco)
