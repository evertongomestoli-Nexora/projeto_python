import seaborn as sns
import logging
import pandas as pd
import matplotlib.pyplot as plt

# Exemplo de DataFrame fictício para teste
df = pd.DataFrame({
    "Driver": ["Hamilton", "Verstappen", "Leclerc"],
    "LapTime": [72.5, 71.8, 73.2],
    "TopSpeed": [320, 315, 310]
})

def main():
    # Gráfico 1: comparação de voltas rápidas
    sns.set(style="darkgrid")
    plot1 = sns.barplot(x="Driver", y="LapTime", data=df)
    plot1.set_title("Comparação de Voltas Rápidas")
    plt.show()
    logging.info("Gráfico de voltas gerado com seaborn.")

    # Gráfico 2: comparação de velocidades máximas
    plot2 = sns.barplot(x="Driver", y="TopSpeed", data=df, palette="Blues_d")
    plot2.set_title("Comparação de Velocidades Máximas")
    plt.show()
    logging.info("Gráfico de velocidades gerado com seaborn.")

    # Mensagem de teste
    print("Novo gráfico gerado!")

if __name__ == "__main__":
    main()
