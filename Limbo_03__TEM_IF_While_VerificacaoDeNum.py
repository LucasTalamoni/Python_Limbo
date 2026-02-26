# Escreva um programa que peça ao usuário para digitar seu nome e depois imprima uma saudação com o nome fornecido.

import os # Importa o sistema operacional do user

# Função criada para limpar a tela do user
def limpar_tela(): # Função para limpar a tela
    
    if os.name == 'nt': # Limpa a tela no Windows
        _ = os.system('cls')
    
    else: 
        _ = os.system('clear') # Limpa a tela em outros sistemas operacionais

# Limpa a tela no inicio do programa
limpar_tela()

# Pega o nome do usuário
nome = input ('Digite seu nome: ')

# Começa a interagir com o usuário
print(f'\nOlá {nome}, meu nome é Skynet, a I.A. que irá interagir com você!')
print('\nVamos brincar com matemática. \nDigite dois números para ser realizado uma opreção')

# Solicita ao user um number valido e não permite digitar um valor que não seja um número
while True:
    try:
        num_01 = float (input('\nPrimeiro Número: ')) # já faz a conversão para o tipo FLOAT
        num_02 = float (input('Segundo Número: '))#já faz a conversão para o tipo FLOAT
        break # Sai do loop se a conversão for bem-sucedida
    except ValueError:
        print(f'{nome}, você não digitou um número valido!!')

# Atribui o valor zero ao total
total = 0

# Solicita o tipo de operação ao user
print('\nCerto, agora selecione o tipo de operação que deseja realizar:\nEscolha: \nPara somar digite: + \nPara subtrair, digite: -\nPara divisão, digite: /\nPara multiplicação, digite: * \nPara sair aperte 0')
operacao = input(f'{nome}, Qual é a sua escolha: ')

# condição que atribui o loop
while operacao != '0':
    # Condition que verifica qual operation o user selecionou
    if operacao == '+' or operacao == '-' or operacao == '/' or operacao == '*':

        if operacao == '+':
            total = num_01 + num_02
            print(f'{nome}, a soma dos números {num_01} e {num_02} resultaram em {total}')

        elif operacao == '-':
            total = num_01 - num_02
            print(f'{nome}, a subtração dos números {num_01} e {num_02} resultaram em {total}')

        elif operacao == '/':
            total = num_01 / num_02
            print(f'{nome}, a divisão dos números {num_01} e {num_02} resultaram em {total}')

        elif operacao == '*':
            total = num_01 * num_02
            print(f'{nome}, a multiplicação dos números {num_01} e {num_02} resultaram em {total}')

        input('Pressione enter para continuar') # Pausa a execução do progama, antes de limpar a tela
        # Limpa a tela antes de fazer as solicitações novamente
        limpar_tela()

        # Verifica se o user quer sair ou continuar a usar o programa
        continuar = input(f'{nome}, pressione enter para continuar ou 0 para sair: ')
        if continuar == '0':
            print(f'Obrigado por brincar de matemática comigo {nome}, estarei aqui sempre que quiser jogar novamente.')
            input('Press enter to continue...')
            limpar_tela()
            exit()
        else:
            continuar = None
        #Faz a solicitação novamente para não ficar em um loop infinito
        while True:
            try:
                num_01 = float(input('\nPrimeiro Número: '))
                num_02 = float(input('Segundo Número: '))
                break # break para sair do loop se a conversão for bem sucedida
            except ValueError:
                print(f'\n{nome}, You não digitou um number valido!!')

        # Faz a escolha da operação novamente
        operacao = input(f'{nome}, Digite a operação que deseja fazer agora ou digite 0 para sair: ')
            
    else:
        # Caso o user não selecione uma operation valida
        print(f'{nome}, Você não digitou uma operação válida, por favor esolha apenas uma das opções fornecidas.')
        # é preciso fazer a solicitação da operação novamente para o loop voltar a funcionar
        operacao = input('Digite a operação correta desta vez, please: ')

# Fim do loop
print(f'Obrigado por brincar de matemática comigo {nome}, estarei aqui sempre que quiser jogar novamente.')