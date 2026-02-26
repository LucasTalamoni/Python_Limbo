"""
---

Principais comandos para trabalhar com listas
append = Adiciona um item ao final da lista
insert = Adiciona um item em uma posição especifica da lista
extend = Adiciona uma lista em outra
remove = Remove um item da lista (se ele existir)
pop = remove o ultimo item da lista
pop(indice) = Remove um item da lista pelo indice
clear = Limpa a lista
sort = Ordena a lista (crescente)
sort(reverse=True) = Ordena a lista (decrescente)
reverse = Inverte a ordem da lista
len(lista) = Mostra o tamanho da lista
max(lista) = Mostra o maior valor da lista
min(lista) = Mostra o menor valor da lista
sum(lista) = Soma todos os itens da lista

---
"""

def limpa_tela():
    from os import system, name
    if name == 'nt':
        _ = system('cls')
    else:
        _ = system('clear')

print('Vamos interagir com uma lista!')
opcao = input('Escolha uma opção: \n 1 - Adicionar \n 2 - Remover \n 3 - Limpar \n 4 - Ordenar \n 5 - Inverter \n 6 - Contar lista  \n 7 - Procurar elemento \n 8 - Sair \n Digite: ')

lista = ['0','1', '4', '2', '5', '3']

while opcao not in ['1', '2', '3', '4', '5', '6', '7', '8']:
    opcao = input('Digite uma opção válida: ')

limpa_tela()

# Saindo do programa
if opcao == '8':
    limpa_tela()
    print('Saindo...')
    from time import sleep
    sleep(1)
    exit()

# Adicionando elementos
elif opcao == '1': 
    opcao = input('Escolha uma opção: \n 1 - Adicionar um elemento \n 2 - Adicionar um elemento em uma posção especifica \n 3 - Adicionar varios elementos \n Digite: ')
    while opcao not in ['1', '2', '3']:
        opcao = input('Digite uma opção válida: ')
        limpa_tela()
    

    if opcao == '1': # append
        elemento = input('Digite o elemento que deseja adicionar: ')
        try:
            lista.append(elemento)
            print(f'Elemento {elemento} adicionado com sucesso.')
            print(f'Lista atual: {lista}')
        except:
            print('ERROR_003: append')

    elif opcao == '2': # insert
        try:
            posicao = int(input('Em qual posição deseja adicionar o elemento: '))
            elemento = input('Digite o que deseja adicionar na lista: ')
            lista.insert(posicao, elemento)
            print(f'Elemento adicionado com sucesso.')
            print(f'Lista atual: {lista}')
        except:
            print('ERROR_004: insert \nDigite apenas números para a posição')

    elif opcao == '3': # extend
        
        try: 
            valores = input('Digite os elementos que deseja adicionar seprados por ",": ')
            lista_extend = valores.split(',') # Quebra a string em uma lista com base na virgula (",")
            lista_extend = [item.strip() for item in lista_extend] # Remove os espaços extras
            lista.extend(lista_extend)
            print('Elementos adicionados com sucesso!')
            print(f'Lista atual: {lista}')
        except:
            print('ERROR_005: extend')

    else:
        print('ERROR_002: Opção inválida.')


# Removendo elementos
elif opcao == '2':
    opcao = input('Escolha uma opção: \n1 - Remover ultimo item da lista \n2 - Remover um item especifico \nDigite: ')
    while opcao not in ('1', '2'):
        opcao = input('Digite uma opção válida: ')

    if opcao == '1': # pop
        try:
            if lista: # Verifica se a lista não está vaiza
                removido = lista.pop()
                print(f'Item removido: {removido}')
                print(f'Lista atual: {lista}')
            else:
                print('Lista vazia.')

        except:
            print('ERROR_007: pop \nPosicão não existente')

    elif opcao == '2': # pop + indice
        try:
            posicao = int(input('Digite a posição que deseja remover: '))
            if lista: # Verifica se a lista não está vaiza
                removido = lista.pop(posicao)
                print(f'Item {removido} foi removido com sucesso.')
                print(f'Lista atual: {lista}')
        except:
            print('ERROR_008: pop_index \nPosição não existente')

    else:
        print('ERROR_006: Opção inválida!')

# Limpar a lista
elif opcao == '3': # clear
    try:
        limpar_lista = input('Tem certeza que deseja remover todos os itens da lista? \n1 - SIM \n2 - Não \nEscolha: ')
        while limpar_lista not in ('1', '2'):
            limpar_lista = input('Digite apenas 1 ou 2: ')
        if limpar_lista == '1':
            lista.clear()
            print(f'Lista limpa com sucesso. \nLista atual: {lista}')
        elif limpar_lista == '2':
            limpa_tela()
            print('Saindo...')
            from time import sleep
            sleep(1)
            exit()
        else:
            print('ERROR_010: bloco de verificação elif')
    except Exception as e:
        print('ERROR_009: clear', e)


# Ordenar a lista
elif opcao == '4': 
    opcao = input('Escolha uma opção: \n1 - Ordenar por ordem Crescente \n2 - Ordenar por ordem decrescente \nDigite: ')
    while opcao not in ('1', '2'):
        print('Digite apeas 1 ou 2: ')
    try:
        if opcao == '1':
            lista_cresc = sorted(lista) # sorted cria uma nova lista
            print(f'Lista Original: {lista}')
            print(f'Lista ordenada por ordem Crescente: {lista_cresc}')
            
        elif opcao == '2':
            lista_decr = sorted(lista, reverse=True) # sorted cria uma nova lista
            print(f'Lista original: {lista}')
            print(f'Lista ordenada por ordem Decrescente: {lista_decr}')

        else:
                print('ERROR_011: Opção invalida')
    except:
        print('ERROR_012: sort')

# Inverte a lista
elif opcao == '5': 
    lista_invertida = lista[::-1] # realizando um 'slicing', para criar uma nova lista
    print(f'Lista original: {lista}')
    print(f'Lista invertida: {lista_invertida}')

# Contar a lista
elif opcao == '6': # irei utilizar o len, max, min e sum
    opcao = input('Escolha uma opção: \n1 - Contar a quantidade de elementos \n2 - Somar todos os valores \n3 - Ver o menor valor \n4 - Ver o menor valor \nDigite: ')
    while opcao not in('1','2','3','4'):
        input('Escolha apenas uma das opções: ')
    
    try: 
        if opcao == '1':
            print(f'A lista possui {len(lista)} elementos')
        elif opcao == '2':
            try:
                print(f'A soma de todos os elementos é: {sum(lista)}')
            except:
                print('Sua lista possui elementos que não são números.')
        elif opcao == '3':
            print(f'O menor valor da lista é: {min(lista)}')
        elif opcao == '4':
            print(f'O maior valor da lista é: {max(lista)}')
        else:
            print('ERROR_013: contar')
    except:
        print('ERROR_014: Bloco_contar')

# Procurar um elemento
elif opcao == '7':
    find = input('Digite o elemento que deseja procurar: ')
    if find in lista:
        print(f'O elemento {find} foi encontrado na lista {lista.count(find)} vezes.')
        print(f'Sua primeira aparição foi na posição {lista.index(find)}')

else:
    print('ERROR_001: Opção inválida.')