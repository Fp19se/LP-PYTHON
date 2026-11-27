from dataclasses import dataclass
import os
os.system('cls')

@dataclass
class Fornecedores:
    nome: str
    email: str
    telefone: str
    endereco: str

lista_fornecedores = []

QUANTIDADE_DE_FORNECEDORES = 1

for i in range(QUANTIDADE_DE_FORNECEDORES):
    novo_fornecedor = Fornecedores(
        nome= input('Digite seu nome: '),
        email= input('Digite seu e-mail: '),
        telefone= input('Digite seu telefone: '),
        endereco= input('Digite seu endereço: ')
    )
    lista_fornecedores.append(novo_fornecedor)

    arquivo = 'dados_fornecedores.csv'
    with open(arquivo, 'a') as arquivo_fornecedores:
        for fornecedor in lista_fornecedores:
            arquivo_fornecedores.write(f'{fornecedor.nome}, {fornecedor.email}, {fornecedor.telefone}, {fornecedor.endereco}\n')


print('Fornecedor salvo com sucesso! \n')