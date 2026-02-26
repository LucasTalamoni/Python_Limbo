""" 
Exercício: Análise de Notas de Alunos. Crie um programa que:
- Receba a quantidade de alunos e, para cada aluno, solicite as notas de suas 3 provas.
- Armazene as notas de cada aluno em uma lista.
- Calcule a média das notas de cada aluno e armazene as médias em uma nova lista.
- Exiba a lista das médias de todos os alunos.
- Exiba a quantidade de alunos que tiveram média maior ou igual a 7 (nota de aprovação).
- Exiba a maior e a menor média das notas.
"""

# Função para calcular a média das notas de um aluno
def calcular_media(notas):
    # Calcula a média somando todas as notas e dividindo pelo número de notas
    return sum(notas) / len(notas)

# Função principal
def main():
    # Solicitar o número de alunos
    num_alunos = int(input("Quantos alunos você deseja registrar? "))

    # Listas para armazenar as notas e médias
    medias = []

    # Loop para registrar as notas de cada aluno
    for i in range(1, num_alunos + 1):
        print(f"\nInforme as notas do aluno {i}:")
        notas = []  # Lista para armazenar as 3 notas do aluno
        for j in range(1, 4):
            nota = float(input(f"Nota {j}: "))  # Solicita cada uma das 3 notas
            notas.append(nota)  # Adiciona a nota à lista de notas
        
        # Calcular a média do aluno utilizando a função calcular_media
        media = calcular_media(notas)
        medias.append(media)  # Adiciona a média calculada à lista de médias

    # Exibir as médias dos alunos
    print("\nMédias dos alunos:")
    for i, media in enumerate(medias, 1):
        print(f"Aluno {i}: {media:.2f}")  # Exibe a média formatada com 2 casas decimais

    # Quantidade de alunos com média >= 7
    alunos_aprovados = sum(1 for media in medias if media >= 7)
    print(f"\nQuantidade de alunos com média >= 7: {alunos_aprovados}")

    # Maior e menor média
    maior_media = max(medias)
    menor_media = min(medias)
    print(f"Maior média: {maior_media:.2f}")
    print(f"Menor média: {menor_media:.2f}")

# Aqui começa a parte importante do código:

# A linha a seguir verifica se o script está sendo executado diretamente
# ou se está sendo importado como módulo em outro script.

if __name__ == "__main__":  # Se o script for executado diretamente, __name__ será "__main__"
    main()  # Chama a função principal para rodar o programa
