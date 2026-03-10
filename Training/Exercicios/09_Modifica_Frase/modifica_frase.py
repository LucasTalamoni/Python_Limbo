## Exercício 9
# Dada uma lista de frases, use a função map() em conjunto com uma expressão lambda para criar uma nova lista onde 
# cada frase é convertida para letras maiúsculas e tem a palavra "PYTHON" anexada ao final.

frases = ["estou aprendendo", "gosto de programar em", "a melhor linguagem é"]

frase_modificada = list(map(lambda f: f.upper() + " PYTHON", frases))
# O "map" recebe dois argumentos principais: map(função, iterável)
## - Função: O "que" deve ser feito (pode ser uma função comum def ou uma lambda).
## - Iterável: Em "quem" deve ser feito (uma lista, tupla, dicionário, etc).
## - Diferente de um loop for que executa tudo na hora, o map() não cria uma lista nova imediatamente. Ele cria um objeto map. É preciso converter esse objeto para um lista, dicionario, tupla, etc

# "LAMBDA"
## - O que é o f? O f é apenas o nome de uma variável (argumento).
## - Quando o map percorre a sua lista de frases, ele pega uma frase por vez e a joga dentro desse f.
## - A sintaxe do lambda é sempre: lambda entrada(variavel) : acao_de_saida(O que fazer com a variavel)
# Comparação com uma função normal
# Função normal
##  def transforma(f):
##     return f.upper()
## -----------------------
## O lambda equivalente
##  lambda f: f.upper()

print(f"Frases: {frases}")
print("=============" * 7)
print(f"Novas frases: {frase_modificada}")