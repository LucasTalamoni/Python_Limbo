## Exercício 6
# Você tem uma lista de dicionários, onde cada dicionário representa uma pessoa com nome e idade. 
# Use a função sorted() com uma expressão lambda como chave (key) para ordenar a lista de pessoas 
# da mais nova para a mais velha.

pessoas = [
    {"nome": "Ana", "idade": 30},   # Índice 0
    {"nome": "João", "idade": 20},  # Índice 1
    {"nome": "Beto", "idade": 25},   # Índice 2
    {"nome": "Carlos", "idade": 25},  # Índice 3
    {"nome": "Bruna", "idade": 19}  # Índice 4
]

pessoas_ordenadas = sorted(pessoas, key = lambda pessoa: pessoa["idade"])
# O que está acontecendo aqui: 
# - "pessoas_ordenadas" será a nova lista, pois o sorted não altera a lista original
# - sorted(pessoas... -> "sorted" é a função de ordenação. "pessoas" é o que deve ser ordenado
# - "key" define o critério de ordenação.É ele quem define o critério de ordenação, quando é necessário
#### Como pessoas é uma lista de dicionários, o Python não sabe se deve comparar os dicionários pelo nome, pela idade ou por qualquer outra chave. 
#### O key serve para dizer: "Python, não tente comparar o dicionário inteiro; use apenas o valor que eu vou te mostrar agora"
# "lambda pessoa: pessoa["idade"]": É uma função anônima
#### "Lambda": Palavra-chave que avisa ao Python: "Vem uma função rápida aí"
#### "pessoa": o "apelido" que damos para cada item da lista enquanto o Python está trabalhando. Imagine que o Python pega um dicionário por vez da lista e o chama de pessoa
#### ":": Separa o apelido do que a função deve retornar
#### "pessoa["idade"]": É o que a função entrega para o "sorted()""

print("Ordenando por idade (Novo -> Velho)")
print("=="*50)
for i in pessoas_ordenadas:
    print(f"Nome:{i["nome"]} - Idade:{i["idade"]}")