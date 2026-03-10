## Exercício 3
# Você recebeu um dicionário com os nomes dos alunos e suas respectivas notas. 
# Escreva uma função que calcula a média da turma e retorna uma lista com os nomes 
# dos alunos que tiveram nota acima da média.

def calcular_media(nome_nao_importa:dict): # O nome dentro do parametro não importa. O que importa, é difinir o tipo de dado que a função deve receber
    lista_alunos = []
    quantidade_aluno = 0
    soma_nota = 0

    for aluno, nota in alunos.items():
        soma_nota = soma_nota + nota
        quantidade_aluno = quantidade_aluno + 1

    media = soma_nota/quantidade_aluno

    for aluno, nota in alunos.items():
        if nota > media:
            lista_alunos.append(aluno)

    print(f"Media da turma: {media}")
    print(f"Alunos acima da media: {lista_alunos}")

alunos = {"Joao": 7.7, "Ana": 6, "Carlos": 10, "Pedro": 8, "Rebeca": 7.9}

calcular_media(alunos)