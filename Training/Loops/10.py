# Implemente um jogo de adivinhação simples: o programa escolhe um número fixo (ex.: 7) e o usuário tenta adivinhar até acertar, com mensagens “maior” ou “menor”.

"""
Pseudocódigo
Gerar um número aleatorio com módulo random
Pedir um palpitate ao usuário
Realizar a verificação do palpite
Se acertar, exibir mensagem de acerto
Se palpite for maior, dar dica menor
se palpite menor, da dica maior
"""

import random

# Gerar numero secreto
num_secreto = random.randint(1, 10)

print('Tente adivinhar o número secreto!')

while True:
    try:
        palpite = int(input("Digite o seu palpite: "))
    except ValueError:
        print("Digite apenas números!")
        continue # volta para o inicio do do while

    if palpite == num_secreto:
        print(f"Voce acertou o numero secreto, {palpite}")
        break
    elif palpite < num_secreto:
        print("O numero secreto é maior, tente novamente")
    else:
        print("O numero secreto é menor, tente novamente")