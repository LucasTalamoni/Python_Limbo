nome = ['Ana','Carlos','Pedro','Antonio'] # Isso é uma LISTA (Varios valores distintos dentro de uma única variavel)
valor = input ('Digite o indice a exibir: ')
valor = int(valor) # Converte a variavel valor que é do tipo string(str) para o tipo int
print(type(valor)) # Exibe o tipo da variavel
print(nome[valor]) # Exibe o conteudo do indice entre []
print(f'O total de nomes é: {len(nome)}') # len Soma o total de conteudo da variavel