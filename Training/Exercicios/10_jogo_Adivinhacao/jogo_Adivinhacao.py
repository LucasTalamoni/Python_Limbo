# Exercício 10
# Crie um jogo onde o computador escolhe um número secreto entre 1 e 20. 
# O jogador tem 5 tentativas para adivinhar. A cada tentativa, o programa informa se o palpite foi muito alto ou muito baixo. 
# Se o jogador acertar, o loop deve ser interrompido com uma mensagem de vitória.

import random

numero_aleatorio = random.randrange(1, 20)
contador = 0

print("Vamos brincar de adivinhação. Voce terá 5 tentativas")
print("Você deve escolher um número entre 1 e 20. Se acertar, vc ganha!!")
print("-----" * 8)

while contador < 5:
    try:
        chute = int(input("Digite um número: "))

        if chute < 1 or chute > 20:
            print("Digite apenas números entre 1 e 20 !!!!")
            contador += 1
            continue

        if chute == numero_aleatorio:
            print("Parabens, voce acertou o número")
            break
        elif chute < numero_aleatorio:
            print("O seu palpite foi menor!")
        else:
            print("O seu palpite foi maior!!")
    except ValueError:
        print("Digite apenas números!!")
    
    contador += 1

if contador == 5:
    print(f"Jogo encerrado. Acabaram suas tentativas. O número aleatório era: {numero_aleatorio}")