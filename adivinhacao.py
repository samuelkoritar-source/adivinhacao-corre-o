import random

def jogar():
    print("=================================")
    print(" Bem-vindo ao Jogo de Adivinhação! ")
    print("=================================")
    
    # 1) Menu de opções de dificuldade
    print("Escolha o nível de dificuldade:")
    print("1 - Fácil (0 a 10 | 5 tentativas)")
    print("2 - Médio (0 a 50 | 4 tentativas)")
    print("3 - Difícil (0 a 100 | 3 tentativas)")
    
    while True:
        try:
            opcao = int(input("Digite o número da dificuldade (1, 2 ou 3): "))
            if opcao in [1, 2, 3]:
                break
            else:
                print("Opção inválida. Tente novamente.")
        except ValueError:
            print("Por favor, digite um número inteiro.")

    if opcao == 1:
        sorteio_max = 10
        tentativas_max = 5
    elif opcao == 2:
        sorteio_max = 50
        tentativas_max = 4
    else:
        sorteio_max = 100
        tentativas_max = 3

    tentativas = 1
    errou = True
    numero = random.randint(0, sorteio_max)

    while (tentativas <= tentativas_max):
        print("\nTentativa:", tentativas, "de", tentativas_max)
        chute = int(input(f"Digite o seu chute (0 a {sorteio_max}): "))
        
        if chute == numero:
            print("Parabéns, você é o bonzão mesmo!")
            errou = False
            break
        else:
            print("Errou :c")
            
            # 2) Dica sobre o número sorteado
            if chute > numero:
                print("Dica: O número sorteado é MENOR que o seu chute.")
            else:
                print("Dica: O número sorteado é MAIOR que o seu chute.")
                
        tentativas = tentativas + 1
        
    if errou:
        print("\nO número sorteado era:", numero)
        
    print("### FIM DO JOGO ###")

if (__name__ == "__main__"):
    jogar()