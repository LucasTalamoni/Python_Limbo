# Importando a biblioteca NumPy para manipulação de arrays e operações matemáticas
import numpy as np

# Função sigmoide (função de ativação)
def sigmoid(x):
    # A função sigmoide transforma a entrada em um valor entre 0 e 1
    return 1 / (1 + np.exp(-x))

# Derivada da função sigmoide, necessária para o algoritmo de retropropagação
def sigmoid_derivative(x):
    # A derivada da sigmoide é usada para ajustar os pesos durante o treinamento
    return x * (1 - x)

# Definindo a classe do neurônio
class Neuronio:
    def __init__(self, n_entradas):
        # Inicializando os pesos aleatórios para as entradas
        # A quantidade de pesos será igual ao número de entradas (n_entradas)
        self.pesos = np.random.rand(n_entradas)
        
        # Inicializando o bias aleatório
        self.bias = np.random.rand(1)

    def feedforward(self, entradas):
        # Calculando a soma ponderada das entradas (produto escalar) + o bias
        soma = np.dot(entradas, self.pesos) + self.bias
        
        # Passando a soma pela função de ativação (sigmoide) para obter a saída
        return sigmoid(soma)

    def treinar(self, entradas, saídas, taxa_aprendizado=0.1, epochs=10000):
        # O treinamento é feito por múltiplas iterações (épocas)
        for _ in range(epochs):
            # Para cada exemplo de entrada e saída esperada
            for entrada, saida_esperada in zip(entradas, saídas):
                # Calculando a saída do neurônio com a entrada atual
                saida = self.feedforward(entrada)
                
                # Calculando o erro (diferença entre a saída esperada e a saída calculada)
                erro = saida_esperada - saida
                
                # Calculando o gradiente da função de ativação (derivada da sigmoide)
                gradiente = sigmoid_derivative(saida)
                
                # O ajuste é o erro multiplicado pelo gradiente
                ajuste = erro * gradiente
                
                # Atualizando os pesos com base no erro e no gradiente
                self.pesos += taxa_aprendizado * ajuste * entrada
                
                # Atualizando o bias (ajuste similar ao dos pesos)
                self.bias += taxa_aprendizado * ajuste

# Definindo os dados de entrada e as saídas desejadas (problema de XOR)
entradas = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
saidas = np.array([[0], [1], [1], [0]])

# Criando uma instância do neurônio com 2 entradas (porque temos 2 valores de entrada em cada vetor)
neurônio = Neuronio(n_entradas=2)

# Treinando o neurônio com os dados de entrada e saída
neurônio.treinar(entradas, saidas)

# Após o treinamento, vamos testar o neurônio em todas as entradas
for entrada in entradas:
    # Exibindo o resultado da previsão do neurônio para cada entrada
    print(f"Entrada: {entrada} -> Saída: {neurônio.feedforward(entrada)}")
