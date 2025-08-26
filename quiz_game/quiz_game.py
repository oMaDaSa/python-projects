from enum import Enum

class Opcoes(Enum):
    JOGAR = 1
    PONTUACAO = 2
    SAIR = 3

class Pergunta():
    def __init__(self, pergunta, rA, rB, rC, res):
        self.pergunta = pergunta
        self.rA = rA
        self.rB = rB
        self.rC = rC
        self.res = res
    
    def __str__(self):
        return f'\n{self.pergunta}\nA - {self.rA}\nB - {self.rB}\nC - {self.rC}'


class Jogador():
    def __init__(self, nome='?', pontuacao=0):
        self.nome = nome
        self.pontuacao = pontuacao
    
    def adicionar_pontos(self, pontos):
        self.pontuacao += pontos

    def __str__(self):
        return f'Jogador: {self.nome} | Pontuacao: {self.pontuacao}'
    
def resposta_input():
    opcao = input("escolha sua opção: ")
    while(opcao.upper() not in ['A','B','C']):
        print("Opção inválida, escolha uma resposta entre [A, B e C]")
        opcao = (input("escolha sua opção: "))
    return opcao
    
def imprimir_pergunta(pergunta, rA, rB, rC, res):
    print(pergunta)
    print(f'A - {rA}')
    print(f'B - {rB}')
    print(f'C - {rC}')
    return res

def jogar():
    pergunta1 = Pergunta('Qual desses animais possui um esqueleto externo, chamado exoesqueleto?', 'Golfinho', 'Caranguejo', 'Lula', 'B')
    pergunta2 = Pergunta('O que o peixe-boi (manatim) tem em comum com vacas e elefantes?', 'São todos mamíferos herbívoros', 'Todos respiram por brânquias', 'Todos têm nadadeiras adaptadas para natação', 'A')
    pergunta3 = Pergunta('Qual desses animais utiliza uma concha em espiral para proteção?', 'Polvo', 'Nautilus', 'Estrela-do-mar', 'B')
    pergunta4 = Pergunta('Qual desses animais consegue produzir luz própria (bioluminescência)?', 'Cavalo-marinho', 'Lula-vampiro-do-inferno', 'Pinguim', 'B')


    lista_de_perguntas = [pergunta1, pergunta2, pergunta3, pergunta4]
    pontuacao = 0
    for pergunta in lista_de_perguntas:
        print(pergunta)
        opcao_escolhida = resposta_input()

        if pergunta.res.upper() == opcao_escolhida.upper(): 
            pontuacao += 1
            print("Parabéns, você acertou")
        else:
            print(f"A resposta correta era a letra {pergunta.res}")
        
    print(f'\nVocê acertou {pontuacao} perguntas no total')
    nome = input('Digite seu nome para salvar a pontuação: ')
    jogador = Jogador(nome, pontuacao)
    with open('pontuacoes.txt', 'a') as f:
        f.write(str(jogador))
    f.close()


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
    with open("pontuacoes.txt", "r") as f:
        for i in f:
            print(i + '\n')

if Opcoes(opcao).name == 'SAIR':
    quit()
