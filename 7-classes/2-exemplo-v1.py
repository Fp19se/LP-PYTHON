from dataclasses import dataclass
import os
os.system('cls')

# CRIE UMA CLASSE PARA OS DADOS DE UM CLIENTE.
# DADOS: NOME, TELEFONE E E-MAIL.

@dataclass
class Cliente:
    nome: str
    telefone: str
    email: str

    # Função dentro da classe.
    def mostrar_dados(self):
        print(f'\nNome: {self.nome}')
        print(f'Telefone: {self.telefone}')
        print(f'E-mail: {self.email}')
        print('='*30)

lista_cliente = []

print('SOLICITANDO DADOS')
for i in range(2):
    dados_dos_clientes = Cliente(
        nome= input('Digite seu nome: '),
        telefone= input('Digite número de telefone: '),
        email= input('Digite seu e-mail: ')
    )
    lista_cliente.append(dados_dos_clientes)
os.system('cls')
print('EXIBINDO DADOS')
for cliente in lista_cliente:
    cliente.mostrar_dados()