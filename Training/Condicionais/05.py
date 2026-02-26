# Peça dois números e uma operação (+, -, *, /) e faça uma mini calculadora usando if/elif.

"""
Pseudocódigo
Criar funções de cálculos
Criar funções para solicitar entradas
Realizar verificação
    Se sinal == +
        soma
    Se sinal == -
        subtração
    Se sinal == /
        divisão
    Se sinal == *
        multiplicação
Exibir o resultado
"""

## Definição das funções de cálculos ##

def soma(num_01, num_02):
    return num_01 + num_02

def sub(num_01, num_02):
    return num_01 - num_02

def div(num_01, num_02):
    return num_01 / num_02

def mult(num_01, num_02):
    return num_01 * num_02

## Fim das funções de cálculos ##

## Função para coleta de informações ##
def dig_valores():
    while True:
            try:
                num_01 = float(input("Digite um numero: "))
                break
            except ValueError:
                print("Digite apenas números")

    while True:
            try:
                num_02 = float(input("Digite outro numero: "))
                break
            except ValueError:
                print("Digite apenas números")

    operador = input("Digite o operador: '+', '-', '*', '/' \nEscolha: ")
    while operador not in ['+', '-', '*', '/']:
        operador = input("Digite apenas operadores listados: ")

    return  num_01, num_02, operador

## Fim da função de coleta de informações

# Inicio do programa

opcao = input("Digite o que deseja realizar: \n1 - Calcular \n2 - Sair: ")
while opcao not in ['1', '2']:
    opcao = input('Digite apenas uma das opcoes: \n1 - Calcular \n2 - Sair: ')

if opcao == '2':
    exit()
elif opcao == '1':
    num_01, num_02, operador = dig_valores()
    if operador == '+':
        resultado = soma(num_01, num_02)
    elif operador == '-':
        resultado = sub(num_01, num_02)
    elif operador == '*':
        resultado = mult(num_01, num_02)
    elif operador == '/':
        while True:
            try:
                if num_02 == 0:
                    num_02 = float(input('Digite um numero diferente de ZERO: '))
                else:
                    break
            except ValueError:
                print('Digite apenas números!!')
        resultado = div(num_01, num_02)
    else:
        print('Nao foi possível realizar a operação!! \nErro_001')
    print(f'O resultado da operacao foi: {num_01} {operador} {num_02} = {resultado}')