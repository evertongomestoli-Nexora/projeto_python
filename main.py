import matplotlib.pyplot as plt

# Dados de exemplo: velocidades por volta
voltas = [1, 2, 3, 4, 5]
velocidades = [120, 130, 125, 140, 135]

def mostrar_grafico():
    plt.plot(voltas, velocidades, marker='o', color='blue', linestyle='--')
    plt.title("Gráfico de Velocidades da Corrida")
    plt.xlabel("Voltas")
    plt.ylabel("Velocidade (km/h)")
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    print("Executando análise de velocidades...")
    mostrar_grafico()
