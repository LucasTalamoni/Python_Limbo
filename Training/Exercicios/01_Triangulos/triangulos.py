# Exercício 1
# Escreva uma função que receba os valores de três lados de um triângulo e o 
# classifique como "Equilátero" (todos os lados iguais), 
# "Isósceles" (dois lados iguais) ou 
# "Escaleno" (todos os lados diferentes).

def verif_triang(x, y, z):

    if(x<=0) or(y<=0) or(z<=0):
         print("Não é possivel formar um triangulo com lado medindo ZERO!!")

    elif (x+y<=z) or (y+z<=x) or (x+z<=y):
        print("Não é possivel formar um triangulo com estas medidas!!") 

    else:
            if x == y == z:
                print("Triangulo Equilatero")
            elif(x == y and x!=z) or (x==z and x!=y) or (z==y and z!=x):
                print("Triangulo Isoceles")
            else:
                print("Triangulo Escaleno")

x = int(input("Digite um lado do triangulo: "))
y = int(input("Digite outro lado: "))
z = int(input("Digite o ultimo lado: "))

verif_triang(x, y, z)