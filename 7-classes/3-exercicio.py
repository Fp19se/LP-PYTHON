from dataclasses import dataclass
import os
os.system('cls')


@dataclass
class Paciente:
    nome: str
    idade: int
    telefone: str
    endereco: str

    def mostrar_dados(self):
            print(f'\nNome: {self.nome}')
            print(f'Idade: {self.idade}')
            print(f'Telefone: {self.telefone}')
            print(f'Endereço: {self.endereco}')
            print('='*30)

    def mostrar_nome_idade(self):
            print(f'Nome: {self.nome}')
            print(f'Idade: {self.idade}')
            print('='*30)

    def mostrar_nome_telefone(self):
            print(f'Nome: {self.nome}')
            print(f'Telefone: {self.telefone}')
            print('='*30)

lista_pacientes = []




print('SOLICITANDO DADOS')
for i in range(1):
    dados_dos_pacientes = Paciente(
        nome= input('Digite o nome do paciente: '),
        idade= int(input('Digite a idade do paciente: ')),
        telefone= input('Digite o telefone do paciente: '),
        endereco= input('Digite o endereço do paciente: ')
    )
    lista_pacientes.append(dados_dos_pacientes)
os.system('cls')

print('EXIBINDO DADOS')
for pacientes in lista_pacientes:
    pacientes.mostrar_dados()

print('EXIBINDO NOME E IDADE')
for pacientes in lista_pacientes:
    pacientes.mostrar_nome_idade()

print('EXIBINDO NOME E TELEFONE')
for pacientes in lista_pacientes:
    pacientes.mostrar_nome_telefone()