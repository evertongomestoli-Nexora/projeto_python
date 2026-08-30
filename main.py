import matplotlib.pyplot as plt

# [Edição 1] - Importação da biblioteca matplotlib para gerar gráficos
# Essa alteração foi feita para permitir visualização dos dados de velocidade.

# Dados de exemplo: velocidades por volta
voltas = [1, 2, 3, 4, 5]
velocidades = [120, 130, 125, 140, 135]

# [Edição 2] - Criação da função mostrar_grafico
# Essa função encapsula a lógica de plotagem, facilitando manutenção e reutilização.
def mostrar_grafico():
    plt.plot(voltas, velocidades, marker='o', color='blue', linestyle='--')
    plt.title("Gráfico de Velocidades da Corrida")
    plt.xlabel("Voltas")
    plt.ylabel("Velocidade (km/h)")
    plt.grid(True)
    plt.show()

# [Edição 3] - Bloco principal do programa
# Aqui garantimos que o gráfico só será exibido quando o arquivo for executado diretamente.
if __name__ == "__main__":
    print("Executando análise de velocidades...")
    mostrar_grafico()
