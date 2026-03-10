#### Exercício 2
# Escreva uma função que recebe um número inteiro e exibe a tabuada 
# de multiplicação desse número, do 1 ao 10.

def tabuada(x):
    for i in range(1,11):
        valor = i * x
        print(f"{i} x {x} = {valor}")

x = int(input("Digite um número para calcular sua tabuada: "))

tabuada(x)