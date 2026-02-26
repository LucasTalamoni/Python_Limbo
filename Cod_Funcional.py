# Na programação funcional, os dados geralmente são imutáveis
# Na programação funcional, as funções idealmente não devem ter efeitos colaterais; elas devem operar apenas nos dados que recebem como entrada e retornar novos dados
# Efeito colateral é quando uma operação não apenas calcula um valor, mas também modifica alguma parte do estado do programa ou interage com o mundo externo
# A programação funcional geralmente usa recursão em vez de loops

import os

# Função para limpar a tela do usuário
def limpar_tela():
    if os.name == 'nt':  # Limpa a tela no Windows
        os.system('cls')
    else:  # Limpa a tela em outros sistemas operacionais
        os.system('clear')

# Função para obter um número válido do usuário
def obter_numero(mensagem):
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            limpar_tela()
            print("Você não digitou um número válido! Tente novamente.")

# Função para obter um operador válido do usuário
def obter_operador():
    operadores_validos = ['+', '-', '*', '/']
    while True:
        operador = input("Escolha a operação (+, -, *, /) ou '0' para sair: ")
        if operador in operadores_validos or operador == '0':
            return operador
        else:
            limpar_tela()
            print("Operador inválido! Escolha entre +, -, *, /.")

# Função para realizar o cálculo
def calcular(num1, num2, operador):
    if operador == '+':
        return num1 + num2
    elif operador == '-':
        return num1 - num2
    elif operador == '*':
        return num1 * num2
    elif operador == '/':
        if num2 != 0:
            return num1 / num2
        else:
            raise ValueError("Divisão por zero não é permitida!")

# Função principal da calculadora
def calculadora():
    while True:
        limpar_tela()
        num1 = obter_numero("Digite o primeiro número: ")
        num2 = obter_numero("Digite o segundo número: ")
        operador = obter_operador()

        if operador == '0':
            print("Calculadora encerrada. Até a próxima!")
            break

        try:
            resultado = calcular(num1, num2, operador)
            print(f"O resultado de {num1} {operador} {num2} é: {resultado}")
        except ValueError as e:
            print(e)

        continuar = input("Deseja realizar outra operação? (s/n): ").lower() #lower() converte todos os caracteres de uma string em letras minúsculas 
        if continuar == 'n':
            print("Encerrando a calculadora. Até mais!")
            break

# Chamar a função para iniciar a calculadora
calculadora()
