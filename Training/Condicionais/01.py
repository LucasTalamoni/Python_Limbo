# Peça a idade do usuário e diga se ele é menor de idade, adulto ou idoso (defina faixas, por exemplo: <18, 18–59, >=60).

"""
Pseudocódigo

Solicitar ao usuário sua idade
Realizar verificação
Se idade <18
    Imprimir: Você é menor de idade
Se idade >18 e <= 59
    Imprimir: Adulto
Se idade >59
    Imprimir: Idoso

"""

idade = int(input("Digite sua idade: "))

if 0 <= idade < 18:
    print("Vc é menor de idade")

elif 18 <= idade <= 59:
    print("Vc é ADULTO")

elif idade >59:
    print("Vc é idoso")

else:
    print("Idade incorreta")