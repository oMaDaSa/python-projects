from enum import Enum

class Opcoes(Enum):
    JOGAR = 1
    PONTUACAO = 2
    SAIR = 3

class Pergunta():
    def __init__(self, pergunta, rA, rB, rC, ans):
        self.pergunta = pergunta
        self.rA = rA
        self.rB = rB
        self.rC = rC
        self.ans = ans
    
    def __str__(self):
        return f'\n{self.pergunta}\nA - {self.rA}\nB - {self.rB}\nC - {self.rC}'


class Jogador():
    def __init__(self, nome='?', pontuacao=0):
        self.nome = nome
        self.pontuacao = pontuacao
    
    def adicionar_pontos(self, pontos):
        self.pontuacao += pontos

    def __str__(self):
        return f'Jogador: {self.nome} | Pontuação: {self.pontuacao}'
    
def resposta_input():
    opcao = input("escolha sua opção: ")
    input("escolha sua opção: ")
    while(opcao not in ['A','B','C']):
        print("Opção inválida, escolha uma resposta entre [A, B e C]")
        opcao = (input("escolha sua opção: ")).upper()
    return opcao
    
def imprimir_pergunta(pergunta, rA, rB, rC, ans):
    print(pergunta)
    print(f'A - {rA}')
    print(f'B - {rB}')
    print(f'C - {rC}')
    return ans

def jogar():
    pergunta1 = Pergunta('Qual desses animais possui um esqueleto externo, chamado exoesqueleto?', 'Golfinho', 'Caranguejo', 'Lula', 'B')
    pontuacao_incremental = 0
    print(pergunta1)
    opcao_escolhida = resposta_input()

    if pergunta1.ans == opcao_escolhida: pontuacao_incremental += 1


print('Bem vindo')
print('1 - JOGAR')
print('2 - VER PONTUAÇÃO')
print('3 - SAIR')

opcao = int(input("escolha sua opção: "))
while(opcao not in [1,2,3]):
    print("Opção inválida, escolha um valor entre [1, 2 e 3]")
    opcao = int(input("escolha sua opção: "))

if Opcoes(opcao).name == 'JOGAR':
    jogar()

if Opcoes(opcao).name == 'PONTUACAO':
    print('nao implementado')

if Opcoes(opcao).name == 'SAIR':
    quit()
