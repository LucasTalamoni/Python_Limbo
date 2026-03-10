## Exercício 8
#Crie uma função que receba uma lista de strings (potenciais e-mails) e um parâmetro opcional dominio_desejado (com valor padrão "gmail.com"). 
# A função deve retornar uma nova lista, usando list comprehension, contendo apenas os e-mails que terminam com o domínio desejado.

def verfica_email(emails_cadastrados, dominio_desejado = "@gmail.com"):
    resultado = [emails for emails in emails_cadastrados if emails.endswith(dominio_desejado)] # 'endswith()' é mais seguro e elegante, pois garante que o domínio esteja exatamente no final da string
    return resultado

emails_cadastrados = [
    "contato@gmail.com", 
    "admin@outlook.com", 
    "suporte@gmail.com", 
    "vendas@yahoo.com.br"
]

print(f"Filtrando dominio padrão: '@gmail.com' - {verfica_email(emails_cadastrados)}") # Se não passar o segundo argumento, por padrão (Definino na função), será @gmail.com

print(f"Filtrando dominio '@outlook.com' - {verfica_email(emails_cadastrados, "@outlook.com")}") # Aqui, estou passando o segundo argumento