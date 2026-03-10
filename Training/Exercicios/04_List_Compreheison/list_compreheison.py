## Exercício 4
# Dada uma lista de números, crie uma nova lista usando list comprehension que 
# contenha o quadrado de cada número par da lista original.

numeros = [2, 5, 78, 90, 44, 67, 65, 34, 354, 65, 23, 21, 436]
numeros_quadrado = [x ** 2 for x in numeros if x %2 == 0]

#for num, quadrado in zip(numeros, numeros_quadrado):
#    print(f"O numero {num}, tem seu quadrado: {quadrado}")

print("="*80)
print(f"Lista: {numeros}")
print(f"Lista ao Quadrado: {numeros_quadrado}")