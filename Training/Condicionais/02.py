# Peça um número inteiro e diga se é positivo, negativo ou zero.

"""
Pseudocodigo

Solicitar ao usuário um numero
Realizar a verificação
Se numero >0
    Positivo
Se numero == 0
    Zero
Se numero <0
    Negativo
Se não
    numero invalido
"""

numero = float(input("Digite um numero inteiro: "))

if numero > 0:
    print("Numero positovo")
elif numero == 0:
    print("Numero zero")
elif numero < 0:
    print("Numero negativo")
else:
    print("numero invalido")