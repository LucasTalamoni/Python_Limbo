# Peça um número n e calcule a soma de 1 até n (1+2+...+n) usando um loop.

"""
Pseudocódigo

Solicitar um número N
Somar 1 + 2 até chegar em N
"""

num = int(input("Digite um numero: "))
i = 1
soma = 0
while i <= num:
    soma = soma + i
    print(f"Numero atual {i}, Soma = {soma}")
    i = i + 1

print("=====================")
soma = 0
i = 1
for i in range(1, num +1):
    soma += i
    print(f"Numero atual {i}, Soma = {soma}")