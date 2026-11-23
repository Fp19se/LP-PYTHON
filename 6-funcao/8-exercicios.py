import os
os.system('cls')


def verificar_par_impar(numero):
    if numero % 2 == 0:
        resultado = 'par'
    else:
        resultado = 'impar'
    return(resultado)


print('= SOLICITANDO DADOS =')
numero = int(input('Digite o número: '))

resultado = verificar_par_impar(numero)


print('\n= EXIBINDO DADOS =')
print(f'O número {numero} é {resultado}')