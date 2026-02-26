import os  # Importa o módulo `os` para realizar operações no sistema operacional, como limpar a tela.
import random  # Importa o módulo `random` para gerar números aleatórios.

# Lista de palavras possiveis
palavras_possiveis = [
    'chave', 'python', 'computador', 'programacao', 'inteligencia',
    'algoritmo', 'tecnologia', 'software', 'hardware', 'internet',
    'rede', 'dados', 'codigo', 'sistema', 'aplicativo',
    'desenvolvimento', 'inteligente', 'analisador', 'criptografia',
    'conexao', 'teclado', 'monitor', 'debug', 'variavel',
    'ferramenta', 'interface', 'usuario', 'programador', 'inovacao',
    'computacao', 'artificial', 'robotica', 'machinelearning', 'redesneurais'
]


# Definição da palavra secreta que o jogador deve adivinhar.
palavra_secreta = random.choice(palavras_possiveis) # random.choice é usado para selecionar aleatoriamente uma palavra da lista palavras_possoveis

# Variável que armazenará as letras que o jogador já digitou.
letras_digitadas = ''

# Variável que armazenará as letras que o jogador acertou.
letras_acertadas = ''

# Contador para rastrear o número de tentativas do jogador.
tentativas = 0

# Loop infinito para manter o jogo em execução.
while True:
    # Solicita que o jogador digite uma letra.
    letra_digitada = input('Digite uma letra: ')
    tentativas += 1  # Incrementa o contador de tentativas a cada entrada do jogador.

    # Verifica se o jogador digitou mais de uma letra.
    if len(letra_digitada) > 1:
        print('Digite apenas uma letra')  # Exibe uma mensagem de erro.
        continue  # Reinicia o loop, pedindo novamente uma letra.

    # Verifica se a letra digitada está na palavra secreta.
    if letra_digitada in palavra_secreta:
        letras_acertadas += letra_digitada  # Adiciona a letra à lista de letras acertadas.

    # Variável que armazenará a palavra formada com base nas letras acertadas.
    palavra_formada = ''

    # Loop que percorre cada letra da palavra secreta.
    for letra_secreta in palavra_secreta:
        # Verifica se a letra já foi acertada pelo jogador.
        if letra_secreta in letras_acertadas:
            palavra_formada += letra_secreta  # Adiciona a letra acertada à palavra formada.
        else:
            palavra_formada += '*'  # Adiciona um asterisco para representar as letras ainda não descobertas.

    # Armazena todas as letras digitadas pelo jogador.
    letras_digitadas += letra_digitada + ' - '

    # Limpa a tela para manter o terminal organizado.
    os.system('cls')  # Comando para limpar a tela no Windows.

    # Exibe as letras já tentadas pelo jogador.
    print('Letras tentadas:', letras_digitadas.rstrip(' - ')) # O .restrip() remove o caracter que estiver entre os parentes, somente na exibição

    # Exibe a palavra formada com base nas letras acertadas até o momento.
    print('Palavra:', palavra_formada)

    # Verifica se o jogador acertou a palavra secreta.
    if palavra_formada == palavra_secreta:
        print('Parabéns, você ganhou!!')  # Exibe uma mensagem de vitória.
        print(f'Foram necessárias {tentativas} tentativas para você concluir o jogo.')  # Mostra o número de tentativas realizadas.
        input('Pressione enter para continuar...')  # Aguarda o jogador pressionar Enter para continuar.
        os.system('cls')  # Limpa a tela novamente.

        # Reseta as variáveis para permitir que o jogo recomece.
        letras_digitadas = ''
        letras_acertadas = ''
        tentativas = 0
        palavra_secreta = random.choice(palavras_possiveis)
