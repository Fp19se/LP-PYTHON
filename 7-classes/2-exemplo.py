from dataclasses import dataclass
import os
os.system('cls')

# CRIE UMA CLASSE PARA OS DADOS DE UM CLIENTE.
# DADOS: NOME, TELEFONE E E-MAIL.

@dataclass
class Cliente:
    nome: str
    telefone: int
    email: str
lista_cliente = []

print('SOLICITANDO DADOS')
for i in range(2):
    dados_dos_clientes = Cliente(
        nome= (input('\nDigite seu nome: ')),
        telefone= int(input('Digite número de telefone: ')),
        email= input('Digite seu e-mail: ')
    )
    lista_cliente.append(dados_dos_clientes)

print('EXIBINDO DADOS')
for cliente in lista_cliente:
    print(f'Nome: {cliente.nome}')
    print(f'Telefone: {cliente.telefone}')
    print(f'E-mail: {cliente.email}')
    print('='*15)