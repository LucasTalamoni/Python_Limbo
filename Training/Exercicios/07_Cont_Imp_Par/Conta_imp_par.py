## Exercício 7
# Crie uma função que receba uma lista de números inteiros e retorne um dicionário contendo a 
# contagem de quantos números são pares e quantos são ímpares.

def verfic_paridade(lista:list):
    #Funciona bem para listas pequenas, porém, se for lista grande, pode ocupar muita memória
    #numeros = {"Par": 0, "Impar": 0}
    #verifica_par = len([x for x in lista if x %2 == 0])
    #verfica_impar = len([x for x in lista if x %2 != 0])
    #numeros["Par"] = verifica_par
    #numeros["Impar"] = verfica_impar

    # Somamos 1 para cada item que atende a condição. OBS: Fazer percorrar a mesma lista duas vezes é forçar o processamento
    pares = sum(1 for x in lista if x % 2 == 0)
    impares = sum(1 for x in lista if x % 2 != 0)

    numeros = {"Par": pares, "Impar": impares}
    return(numeros)

lista_numeros = [1,3,5,7,9,11]

resultado = verfic_paridade(lista_numeros)
#print(type(resultado))
print(f"Quantidade de números 'Par': {resultado["Par"]} \nQuantidade de números 'Impares': {resultado["Impar"]}")