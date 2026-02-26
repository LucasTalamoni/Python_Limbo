# Peça um número e imprima a tabuada dele (de 1 a 10).

"""
Pseudocódigo

Solicite um número
Realize a multiplicação:
    num x 1
    num x 2
    ...
    num x 10
Imprima todos os resultados
"""

while True:
    try:
        num = int(input("Digite um numero para ver sua tabuada: "))
        break
    except ValueError:
        print("Digite apenas números inteiros!!")

for i in range(1,11):
    mult = i * num
    print(f'{i} x {num} = {mult}')