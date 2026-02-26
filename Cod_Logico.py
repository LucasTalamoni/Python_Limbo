# As linguagens lógicas se baseiam em princípios da lógica formal, onde a resolução de problemas é feita através da aplicação de regras lógicas
# O paradigma lógico é fortemente associado a técnicas de indução (generalizar a partir de exemplos) e dedução (inferir conclusões a partir de premissas). É assim que as I.A.'s são treinadas

# Definição de relações familiares
familia = {
    'pai': ['João', 'Carlos'],  # Nomes de filhos (não especifica os pais)
    'mãe': ['Maria', 'Ana'],     # Nomes de filhas (não especifica as mães)
    'irmão': ['Carlos', 'Pedro'], # Nomes de irmãos (Carlos é irmão de Pedro)
    'irmã': ['Ana', 'Luísa']     # Nomes de irmãs (Ana é irmã de Luísa)
}


# Função que verifica se uma pessoa é pai de outra
def eh_pai(pai, filho):
    # Retorna True se o filho estiver na lista de filhos para o pai fornecido, caso contrário, retorna False
    return filho in familia.get('pai', [])

# Função que verifica se uma pessoa é mãe de outra
def eh_mae(mae, filho):
    # Retorna True se o filho estiver na lista de filhos para a mãe fornecida, caso contrário, retorna False
    return filho in familia.get('mãe', [])

# Função que verifica se uma pessoa é irmão de outra
def eh_irmao(irmao, filho):
    # Retorna True se o filho estiver na lista de irmãos para o irmão fornecido, caso contrário, retorna False
    return filho in familia.get('irmão', [])

# Função que verifica se uma pessoa é irmã de outra
def eh_irma(irma, filha):
    # Retorna True se a filha estiver na lista de irmãs para a irmã fornecida, caso contrário, retorna False
    return filha in familia.get('irmã', [])

# Função para verificar a relação entre duas pessoas
def verificar_relacao(nome1, nome2):
    # Verifica se nome1 é pai de nome2
    if eh_pai(nome1, nome2):
        return f"{nome1} é pai de {nome2}."  # Retorna a relação encontrada
    # Verifica se nome1 é mãe de nome2
    elif eh_mae(nome1, nome2):
        return f"{nome1} é mãe de {nome2}."  # Retorna a relação encontrada
    # Verifica se nome1 é irmão de nome2
    elif eh_irmao(nome1, nome2):
        return f"{nome1} é irmão de {nome2}."  # Retorna a relação encontrada
    # Verifica se nome1 é irmã de nome2
    elif eh_irma(nome1, nome2):
        return f"{nome1} é irmã de {nome2}."  # Retorna a relação encontrada
    else:
        return f"Relação desconhecida entre {nome1} e {nome2}."  # Retorna que a relação não foi encontrada

# Testando as relações
print(verificar_relacao('João', 'Carlos'))  # Verifica e imprime a relação entre João e Carlos
print(verificar_relacao('Maria', 'Ana'))    # Verifica e imprime a relação entre Maria e Ana
print(verificar_relacao('Carlos', 'Pedro'))  # Verifica e imprime a relação entre Carlos e Pedro
print(verificar_relacao('Ana', 'Luísa'))     # Verifica e imprime a relação entre Ana e Luísa
