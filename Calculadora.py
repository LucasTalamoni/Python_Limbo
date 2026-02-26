from math import *

def digitar_valores():
    while True:
        try:
            num_1 = float(input('Digite um número: '))
            break
        except ValueError:
            print('Digite apenas números.')

    operacao = input('Digite uma operação (+, -, *, /): ')
    while operacao not in ['/', '*', '-', '+']:
        operacao = input('Digite uma operação válida: ')

    while True:
        try:
            num_2 = float(input('Digite outro número: '))
            break
        except ValueError:
            print('Digite apenas números: ')

    return num_1, operacao, num_2

def soma(num_1, num_2):
    return num_1 + num_2

def subtracao(num_1, num_2):
    return num_1 - num_2

def mult(num_1, num_2):
    return num_1 * num_2

def div(num_1, num_2):
    return num_1 / num_2

# Programa principal
opcao = input('O que deseja fazer? \n1 - Calcular \n2 - Sair \nDigite: ')
while opcao not in ['1', '2']:
    opcao = input('Digite uma opção válida: ')

if opcao == '2':
    exit()

elif opcao == '1':
    num_1, operacao, num_2 = digitar_valores()

    if operacao == '+':
        resultado = soma(num_1, num_2)
    elif operacao == '-':
        resultado = subtracao(num_1, num_2)
    elif operacao == '*':
        resultado = mult(num_1, num_2)
    elif operacao == '/':
        while True:
            try:
                if num_2 == 0:
                    num_2 = float(input('Digite um número diferente de 0: '))
                else:
                    break
            except ValueError:
                print('Digite apenas números: ')
        resultado = div(num_1, num_2)
    else:
        print('Não foi possível realizar a operação.')
        exit()

    print(f'O resultado da sua operação foi: {resultado}')
