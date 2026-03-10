#### Exercício 5
# Crie uma função chamada dsa_calcula_imc que aceite dois argumentos: peso (em kg) e altura (em metros). 
# A função deve calcular o Índice de Massa Corporal (IMC) usando a fórmula IMC=peso/altura^2 e retornar o valor do IMC.

def dsa_calc_imc(peso, altura):
    imc = peso / (altura**2)
    return imc

while True:
    try:
        peso = float(input("Digite seu peso: "))
        break
    except:
        print("Digite somente números!!")

while True:
    try:
        altura = float(input("Digite sua altura: "))
        break
    except:
        print("Digite somente numeros!!")

imc = dsa_calc_imc(peso, altura) # é importante guardar o return da função em uma variavel

print(f"Seu IMC foi de: {imc:.2f}")

print(f"Seu IMC foi de: {dsa_calc_imc}") #Isso irá retornar o endereço da função na memória