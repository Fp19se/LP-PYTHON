from dataclasses import dataclass
import os
os.system('cls')

@dataclass
class Fornecedores:
    nome: str
    email: str
    telefone: int
    endereco: str

lista_fornecedores = []

arquivo = 'dados_fornecedores.csv'
with open(arquivo, 'r') as arquivo_fornecedores:
    for linha in arquivo_fornecedores:
        nome, email, telefone, endereco = linha.strip().split(',')
        lista_fornecedores.append(Fornecedores(
            nome=nome,
            email=email,
            telefone=telefone,
            endereco=endereco
        ))

print('Exibindo dados dos clientes: ')
for fornecedor in lista_fornecedores:
    print(f'Nome: {fornecedor.nome}')
    print(f'Telefone: {fornecedor.email}')
    print(f'E-mail: {fornecedor.telefone}')
    print(f'Endereço: {fornecedor.endereco}')
    print('===========================')