# Peça uma nota de 0 a 10 e imprima “Aprovado”, “Recuperação” ou “Reprovado” com base em regras que você definir.

"""
Pseudocodigo
Solicite ao usuário as notas das diciplinas
Matematica
Portugues
Ciencias
Historia
Geografia
...

Realize a verificação
Se ... <7
    Reprovado
Se ... >= 7
    Aprovado

"""

matematica = float(input("Digite a nota de Matemática: "))
if matematica <7:
    stat_matematica = 'Reprovado'
else:
    stat_matematica = 'Aprovado'

portugues = float(input("Digite a nota de Portugues: "))
if portugues <7:
    stat_portugues = 'Reprovado'
else:
    stat_portugues = 'Aprovado'

ciencias = float(input("Digite a nota de Ciencias: "))
if ciencias <7:
    stat_ciencias = 'Reprovado'
else:
    stat_ciencias = 'Aprovado'

print(f"Sua situação final foi: \n=========== \nMatemática: {stat_matematica} \nPortugues: {stat_portugues} \nCiencia: {stat_ciencias}")