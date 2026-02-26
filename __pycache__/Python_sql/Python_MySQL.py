# importa a biblioteca que permite a comunicação com o MySQL. 
# Esta biblioteca fornece funções e classes para gerenciar a conexão com o banco de dados e executar consultas.
import mysql.connector

# A função mysql.connector.connect() é utilizada para se conectar ao banco de dados, passando os parâmetros como o endereço do servidor (host), o nome de usuário (user), a senha (password) e o banco de dados específico (database).
conexao = mysql.connector.connect(
    host='localhost',        # Endereço do servidor do banco de dados (pode ser um IP ou 'localhost')
    user='root',             # Usuário do banco de dados
    password='senha',       # Senha do banco de dados
    database='minha_base'   # Nome do banco de dados com o qual estamos interagindo
)

# Verificando se a conexão foi estabelecida com sucesso
if conexao.is_connected():
    print("Conexão estabelecida com sucesso!")

# Criando um cursor para executar comandos SQL
# Ele serve como uma "ponte" entre o código Python e o banco de dados, permitindo enviar comandos SQL para o banco e receber os resultados.
cursor = conexao.cursor()

# Definindo uma consulta SQL. Neste caso, queremos buscar todos os dados da tabela 'clientes'
consulta_sql = "SELECT * FROM clientes"

# Executando a consulta SQL
cursor.execute(consulta_sql)

# Recuperando todos os resultados da consulta
# O método fetchall() retorna uma lista de tuplas, onde cada tupla é uma linha da tabela
resultados = cursor.fetchall()

# Iterando pelos resultados e exibindo-os
for linha in resultados:
    print(linha)  # Cada linha é uma tupla contendo os dados das colunas

# Realizando um comando de inserção de dados
# Supondo que você queira inserir um novo cliente na tabela 'clientes'
insercao_sql = """
INSERT INTO clientes (nome, idade, cidade) 
VALUES (%s, %s, %s)
"""
# Definindo os valores a serem inseridos
valores = ('João Silva', 30, 'São Paulo')

# Executando o comando de inserção
cursor.execute(insercao_sql, valores)

# Efetivando (commit) a transação para garantir que os dados sejam realmente salvos
conexao.commit()

print(f'Dados inseridos: {cursor.rowcount} linha(s) afetada(s)')

# Fechando o cursor e a conexão com o banco de dados para liberar recursos e evitar vazamento de memória
cursor.close()
conexao.close()

# Informando que a conexão foi fechada
print("Conexão encerrada.")
